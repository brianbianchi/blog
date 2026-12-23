# Understanding ~/.ssh

SSH (Secure Shell) is the standard way to log in to and work on a remote machine. It is encrypted, authenticated, and runs over TCP port 22 by default. It is most often used to get a shell on a server, but it also handles port forwarding, file transfers, and tunneling through firewalls.

## How Authentication Works

With password authentication, the user enters a password and the server checks it against its records. It works, but it is the weaker of the two common methods.

Public key authentication uses a **key pair** instead, made up of a private key that stays on the local machine and a public key that is distributed to servers. Once the public key is placed in a server's `~/.ssh/authorized_keys`, the connection proceeds as follows:

1. The client offers its public key, and the server checks that the key is listed in `authorized_keys`.
2. The client signs data unique to the current session with its private key.
3. The server verifies the signature with the public key.
4. If the signature is valid, the server grants access.

The private key never leaves the local machine, which is the main reason public key authentication is more secure than a password. Even a compromised or impersonated server receives nothing it could reuse to log in elsewhere.

## Generating Keys

```bash
ssh-keygen -t ed25519 -C "your@email.com"
```

| Flag | What it does                            |
| ---- | --------------------------------------- |
| `-t` | Key type                                |
| `-C` | Comment (shows up in `authorized_keys`) |
| `-f` | Output filename                         |
| `-b` | Key size (RSA only)                     |

Ed25519 is the recommended default. It produces smaller keys and is faster than RSA, with comparable security. 4096-bit RSA is mainly useful for older systems that do not support Ed25519.

By default, keys are stored in `~/.ssh/`:

| File              | What it is                                      |
| ----------------- | ----------------------------------------------- |
| `id_ed25519`      | Private key. Never share this.                  |
| `id_ed25519.pub`  | Public key. Safe to share.                      |
| `authorized_keys` | Public keys allowed to log in (server-side)     |
| `known_hosts`     | Fingerprints of servers previously connected to |
| `config`          | Per-host connection settings                    |

To copy a key to a server:

```bash
ssh-copy-id user@host                      # copies ~/.ssh/id_*.pub
ssh-copy-id -i ~/.ssh/key.pub user@host    # specific key
```

Alternatively, the public key can be appended manually to `~/.ssh/authorized_keys` on the server.

## The Config File

`~/.ssh/config` saves connection details under a short alias, so the same flags do not need to be repeated on every connection.

```
Host myserver
    HostName 203.0.113.42
    User deploy
    Port 2222
    IdentityFile ~/.ssh/id_ed25519

Host bastion
    HostName bastion.example.com
    User admin

Host internal
    HostName 10.0.1.5
    User ubuntu
    ProxyJump bastion
```

With this configuration, `ssh myserver` is enough to connect, and `ssh internal` hops through the bastion automatically.

| Directive               | What it does                                       |
| ----------------------- | -------------------------------------------------- |
| `HostName`              | Actual address or IP                               |
| `User`                  | Login username                                     |
| `Port`                  | Port (default 22)                                  |
| `IdentityFile`          | Which private key to use                           |
| `ProxyJump`             | Hop through another host first                     |
| `ForwardAgent`          | Forward the local SSH agent through the connection |
| `ServerAliveInterval`   | Keepalive ping interval in seconds                 |
| `StrictHostKeyChecking` | Whether to reject unknown hosts                    |

A `Host *` block at the end of the file sets defaults for every host. SSH uses the first value it finds for each setting, so more specific entries belong above it.

## SSH Agent

The agent holds decrypted private keys in memory so a passphrase does not need to be entered on every connection.

```bash
eval "$(ssh-agent -s)"        # start the agent
ssh-add ~/.ssh/id_ed25519     # add a key
ssh-add -l                    # list loaded keys
ssh-add -d ~/.ssh/id_ed25519  # remove a key
```

On macOS, ssh-agent can store passphrases in the Keychain. Adding the following to the config file keeps keys available across reboots:

```
Host *
    AddKeysToAgent yes
    UseKeychain yes
```

**Agent forwarding** (`ForwardAgent yes`, or the `-A` flag) allows a remote host to use the local agent to make further SSH connections, such as pulling from a Git server. This convenience carries a risk. Anyone with root access on the remote host can use the forwarded agent while the connection is open. To reach hosts behind a bastion, `ProxyJump` is safer, because the bastion never gets access to the agent.

## Common Commands

```bash
# Basic connection
ssh user@host
ssh -p 2222 user@host              # custom port

# Run a command without opening a shell
ssh user@host "df -h"

# Copy files
scp file.txt user@host:~/          # local to remote
scp user@host:~/file.txt .         # remote to local
scp -r dir/ user@host:~/           # recursive

# rsync (better for large/incremental transfers)
rsync -avz dir/ user@host:~/dir/
```

## Port Forwarding

SSH can carry arbitrary TCP traffic through its encrypted tunnel.

**Local forwarding** makes a remote service accessible as though it were running locally:

```bash
ssh -L 8080:localhost:3000 user@host
# http://localhost:8080 now hits the remote's port 3000
```

**Remote forwarding** does the reverse, exposing a local service on the remote server:

```bash
ssh -R 9090:localhost:3000 user@host
# remote's port 9090 now hits the local port 3000
```

**Dynamic forwarding** turns the connection into a SOCKS5 proxy:

```bash
ssh -D 1080 user@host
# route traffic through the proxy at localhost:1080
```

| Flag              | Type    | Direction                |
| ----------------- | ------- | ------------------------ |
| `-L local:remote` | Local   | Local machine to remote  |
| `-R remote:local` | Remote  | Remote machine to local  |
| `-D port`         | Dynamic | SOCKS5 proxy             |
| `-N`              | None    | No command, just forward |
| `-f`              | None    | Background the process   |

## Hardening the Server

The default `sshd` configuration is fine for initial setup, but a server exposed to the internet should be tightened. The relevant settings live in `/etc/ssh/sshd_config`:

```
PermitRootLogin no
PasswordAuthentication no
PubkeyAuthentication yes
AuthorizedKeysFile .ssh/authorized_keys
AllowUsers deploy ubuntu
Port 2222
MaxAuthTries 3
```

After making changes, restart the service with `sudo systemctl restart sshd`.

**fail2ban** adds another layer. It bans an IP address after a set number of failed login attempts, which limits automated brute-force attacks.

## Checking and Trusting Hosts

The first connection to a new host prompts for confirmation of its fingerprint:

```
The authenticity of host '203.0.113.42' can't be established.
ED25519 key fingerprint is SHA256:abc123...
Are you sure you want to continue connecting?
```

Confirming adds the fingerprint to `~/.ssh/known_hosts`. If that fingerprint changes on a later connection, SSH refuses to connect and shows a prominent warning, because the change usually means either the server was reinstalled or someone is intercepting the connection. A fingerprint can be checked or cleared directly:

```bash
ssh-keyscan host 2>/dev/null | ssh-keygen -lf -   # get host fingerprint
ssh-keygen -R host                                 # remove old entry from known_hosts
```
