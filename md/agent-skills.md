# Building a Feature with Agent Skills

An agent can build a feature in the time it takes to make a cup of coffee, which raises an uncomfortable question about what the engineer is there for. Four popular skill libraries each give a different answer:

- [**Matt Pocock's skills**](https://github.com/mattpocock/skills) get decisions out of the engineer's head before any code is written, and learn from each session afterward.
- [**Superpowers**](https://github.com/obra/superpowers), by Jesse Vincent, is a full development methodology. It plans in small tasks, builds with subagents, tests first, and proves the work is done.
- [**Impeccable**](https://github.com/pbakaus/impeccable), by Paul Bakaus, gives the agent a design vocabulary and a detector for the generic look of AI-built interfaces.
- [**pstack**](https://github.com/cursor/plugins/tree/main/pstack), by Lauren Tan, pushes the agent to write less code and prove that it works. One entry skill, `poteto-mode`, matches each task to a playbook and calls the other skills as needed.

No library is best at every stage. This post builds one feature with all four, using each where it is strongest. The feature is hypothetical and the outputs are illustrative, but the skills, rule names, and quotes come from the libraries themselves.

| Stage           | Library                          | Skills                                                                           |
| --------------- | -------------------------------- | -------------------------------------------------------------------------------- |
| Decide          | Matt Pocock, Impeccable          | `grilling`, `grill-with-docs`, `to-spec`, `init`, `shape`                        |
| Plan            | Superpowers                      | `writing-plans`, `using-git-worktrees`                                           |
| Build           | Superpowers                      | `subagent-driven-development`, `test-driven-development`                         |
| Polish the UI   | Impeccable                       | detector, `critique`, `audit`, `harden`, `polish`                                |
| Review and ship | Superpowers, pstack, Matt Pocock | `verification-before-completion`, `requesting-code-review`, `blast-radius`, `pr` |
| Learn           | Matt Pocock, pstack              | `retro`, `correct`                                                               |

## The feature

Imagine a coffee subscription app and a one-sentence prompt, *let users pause their subscription.* Ten minutes later there is a Pause button, the tests pass, and the feature works.

Then a customer pauses on the 29th and still receives a bag of coffee on the 1st, because it had already been roasted and packed. Someone had to decide what happens to that bag, and the agent made that decision. It also decided when billing stops, how long a pause can last, and what the reminder email says. The pause screen it built has a purple gradient, a card nested inside a card, and an icon tile above every heading, because that is what agents produce when nobody tells them otherwise.

A one-sentence prompt leaves every gap open, and the agent fills each one with a guess. Each stage below closes a different kind of gap.

## Decide: ask instead of guess

Matt Pocock's answer to the silent guess is to reverse the conversation. Before any code exists, the agent interviews the engineer. The [`grilling`](https://github.com/mattpocock/skills/blob/main/skills/productivity/grilling/SKILL.md) skill maps the feature as a **design tree** and asks about every decision whose prerequisites are settled (the **frontier**) in one numbered round, with a recommended answer for each:

```
❓ Q1 - Billing: Should billing stop at the end of the current
period rather than immediately?
➡️ Yes. The customer has already paid for this month.

❓ Q2 - Packed bag: If the next bag is already packed when the
customer pauses, should it still ship, with the pause starting
after it?
➡️ Yes. Cancelling a roasted bag wastes coffee.
```

Each question is worded so that "yes" accepts the recommendation. The engineer answers the whole round in one line and overrides only where the agent's guess falls short:

```
Q1 yes. Q2 yes, and email the customer that one last bag is coming.
```

Facts are the agent's job. If an answer is in the code, a subagent looks it up instead of asking. Decisions are the engineer's, and the interview ends only when the frontier is empty.

The [`grill-with-docs`](https://github.com/mattpocock/skills/blob/main/skills/engineering/grill-with-docs/SKILL.md) variant runs the same interview and writes documentation as it goes, including a glossary kept in the repository. When the engineer mentions that customers can skip a month, the agent asks whether *skip* means the same thing as *pause*, and records the answer.

```md
## Pause
No deliveries and no charges until the resume date.
Avoid: hold, freeze, suspend.

## Skip
One delivery is missed. Billing continues as normal.
```

Once the tree is settled, [`to-spec`](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-spec/SKILL.md) writes up the problem, the solution, and a numbered list of user stories, such as "As a customer who pauses after my bag is packed, I still receive that bag, and my pause starts after it."

Impeccable starts here too. Its [`init`](https://impeccable.style/docs) command runs once per project. It reads the code, asks only what it cannot infer about who the product is for, and writes a `PRODUCT.md` that every later design command reads. `shape` then plans the pause screen's UX before any markup exists.

## Plan: write the decisions down

Superpowers turns the approved spec into a plan with [`writing-plans`](https://github.com/obra/superpowers/blob/main/skills/writing-plans/SKILL.md). Its README says the plan should be clear enough for "an enthusiastic junior engineer with poor taste, no judgement, no project context, and an aversion to testing to follow." The skill assumes that engineer can write the code. What they cannot know is what was decided, so each task names the files, the exact interface, the rule from the spec, and the test that proves it:

```md
### Task 3: Ship the packed bag before the pause starts

Files: src/billing/pause.ts, src/billing/pause.test.ts
Interface: startPause(subscription, resumeOn): Pause
Rule: if a delivery is already packed, the pause starts the day after it ships.

- [ ] Write a failing test: pausing after the pack date still
      schedules exactly one delivery.
- [ ] Run `npm test -- pause` and confirm it fails.
- [ ] Implement the rule in `startPause()`.
- [ ] Run the tests and confirm they pass.
- [ ] Commit.
```

[`using-git-worktrees`](https://github.com/obra/superpowers/blob/main/skills/using-git-worktrees/SKILL.md) then creates an isolated workspace on a new branch and confirms the existing tests pass before any changes are made.

## Build: one task, one fresh agent

[`subagent-driven-development`](https://github.com/obra/superpowers/blob/main/skills/subagent-driven-development/SKILL.md) dispatches a fresh subagent for each task, so every task starts with a clean context. After each task, a reviewer checks the work for compliance with the spec and for code quality. The Superpowers README says it is not uncommon for an agent to work autonomously for a couple of hours this way without deviating from the plan.

Every task runs under [`test-driven-development`](https://github.com/obra/superpowers/blob/main/skills/test-driven-development/SKILL.md), whose iron law is **no production code without a failing test first.** The skill is stricter than most TDD advice. Code written before its test is deleted, not adapted.

For Task 3, the subagent writes the packed-bag test and runs it before touching `startPause()`.

```
FAIL  src/billing/pause.test.ts
  ✕ pausing after the pack date still schedules exactly one delivery
    Expected deliveries: 1
    Received deliveries: 0
```

Only then does it change the code, and the same test passes.

The spec-compliance review earns its place a few tasks later. A subagent implements resume and its tests pass, but they only check that the subscription's status returns to active. The reviewer compares the work against the user story ("As a customer who resumes, my next bag ships on my usual schedule"), finds that no delivery is ever rescheduled, and sends the task back.

## Polish the UI: catch the tells

The pause screen now works, and it still looks like every other agent-built page. Impeccable's README lists the usual tells, including Inter for everything, purple-to-blue gradients, cards nested in cards, gray text on colored backgrounds, and a rounded-square icon tile above every heading.

The most valuable piece is deterministic. Impeccable's detector runs more than 60 rules that flag these tells, plus problems like cramped padding and skipped heading levels, with no model involved. The installer offers a design hook that scans every UI file the agent edits and hands back the findings before the agent calls the work done. On the first draft of the pause screen, it flags all three tells from the opening.

```
src/pause/PauseScreen.tsx
  12:3  ai-color-palette  Purple-to-blue gradient background
  18:5  nested-cards      Card nested inside a card
  24:7  icon-tile-stack   Icon tile stacked above heading
```

The same detector runs in CI.

```bash
npx impeccable detect --sarif src/ > impeccable.sarif
```

The detector catches patterns. Judgement calls go to named commands, each with one job. Narrow targets work best, because a single section reviewed closely beats a whole page at a glance.

```
/impeccable critique the pause screen
/impeccable audit the pause confirmation
/impeccable harden the pause screen
/impeccable polish settings
```

- `critique` scores the design against usability heuristics and ranks what to fix first.
- `audit` checks accessibility, performance, theming, and responsiveness, ranked P0 to P3.
- `harden` covers error states and edge cases, such as a past resume date or a very long plan name.
- `polish` is the final pass before shipping.

## Review and ship: look past the diff

Before declaring the feature finished, the agent runs Superpowers' [`verification-before-completion`](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md), whose iron law is **no completion claims without fresh verification evidence.** The agent must run the tests and show the output, not report that they should pass.

The agent that wrote the code is the worst one to review it. [`requesting-code-review`](https://github.com/obra/superpowers/blob/main/skills/requesting-code-review/SKILL.md) therefore dispatches a separate reviewer subagent, which sees the branch and the requirements but never the session's history. Reading the whole branch, it finds a bug no single task could show. A customer who pauses and resumes within the same billing period is charged twice, because resuming starts a new billing period instead of continuing the current one.

pstack's README puts its philosophy in one line, "if you want to go fast, go deep first." Its [`blast-radius`](https://github.com/cursor/plugins/blob/main/pstack/skills/blast-radius/SKILL.md) skill goes deep by looking past the branch entirely. Listing callers is not the job, its instructions say, because "the job is the breakage grep won't show you," such as a database column read by code three hops away. Here it finds the nightly invoice job, which queries `subscriptions` directly and has never heard of `paused_until`. Every paused customer would have been charged on the next run. The skill also refuses to hand back a convincing writeup on its own. It finds the one or two facts the change's safety depends on and proves them with a script that runs the real code, or marks them unproven.

For the pull request, Matt Pocock's [`pr`](https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/SKILL.md) skill adds a section worth borrowing whatever else is in use.

```md
## Merge Danger

**Door:** One-way once anyone pauses. The migration only adds a
nullable `paused_until` column, but rolling back the code would let
the invoice job charge every paused customer. Resume them first.

**Blast Radius:** Billing
```

Adding a nullable column is easy to reverse, so "two-way door" is the tempting answer. The data customers write after the merge is what makes it one-way, and the section forces someone to notice.

## Learn: fix the environment

Agents do not complain. They push through problems until the feature works, and the struggle stays buried in the transcript. Matt Pocock's [`retro`](https://github.com/mattpocock/skills/blob/main/skills/engineering/retro/SKILL.md) surfaces it. Before the session is cleared, the agent reads back through it and suggests changes to the environment rather than the code, such as navigation, checks, and coding standards.

In this session, the agent spent ten minutes searching for the billing code, so the retro suggests a pointer to it in the agent instructions. It also called the payment provider directly twice, which the codebase never does. That mistake is mechanical, so the retro proposes a lint rule rather than a sentence of advice. The retro only proposes. Nothing changes until the engineer picks a candidate, because deciding what deserves a permanent check takes judgement.

pstack's [`correct`](https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md) goes further for mistakes the engineer has already confirmed. It assumes every contributor is an agent that "copies the nearest example, and takes the shortest path that compiles," and makes each repeated mistake impossible rather than documented. It tries architecture first, then types, then a lint rule whose error names the fix, then a test, and writes agent instructions last, because "nothing fails when an agent skips them." For the payment-provider calls, that means going one step past the retro's lint rule. `correct` hides the provider's client behind the billing module, so the wrong import no longer compiles and there is no rule to maintain. Each new check must fail on a real past mistake.

## Costs and trade-offs

**Pick one skill per job.** Using several libraries in one stage is fine, as the review stage shows. Running two skills that do the same job is not. Several stages above have a rival in another library:

- Superpowers' [`brainstorming`](https://github.com/obra/superpowers/blob/main/skills/brainstorming/SKILL.md) covers the same ground as `grilling`, but conversationally rather than systematically.
- Pocock's [`to-tickets`](https://github.com/mattpocock/skills/blob/main/skills/engineering/to-tickets/SKILL.md) cuts larger vertical slices than `writing-plans`, each sized to one fresh context window. Small tasks suit subagents in one session, and larger tickets suit an issue tracker.
- Pocock's [`code-review`](https://github.com/mattpocock/skills/blob/main/skills/engineering/code-review/SKILL.md) runs two parallel reviews, one against the spec and one against coding standards, and overlaps with `requesting-code-review`.

The libraries also trigger differently. Superpowers skills trigger automatically, because a bootstrap skill tells the agent that if there is even a 1% chance a skill applies, it must invoke it. Pocock's main chain (`grill-with-docs`, `to-spec`, `to-tickets`, `retro`) runs only when its name is typed. pstack sits in between, with `poteto-mode` calling skills as its playbooks need them. As a result, Superpowers' `brainstorming` may start before anyone types `grill-with-docs`. The fix is one line in `CLAUDE.md` or `AGENTS.md`, such as "Use grill-with-docs instead of brainstorming." Superpowers gives the user's instructions precedence over its own skills, so the line wins.

**Structure can outlive its usefulness.** Process written for weaker models can box in stronger ones, such as a plan split into many small tasks for a change a current model could make in one pass. Task and ticket sizes are rules of thumb for today's models, not constants. Pocock removed his merge-conflict skill once it stopped earning its place, noting that "the agent works through a merge or rebase conflict without a dedicated skill." That habit applies to any library.

**The human's time is not free.** The ten-minute feature becomes an afternoon. The agent does most of the extra work, and the engineer's share sits at the two ends, answering a few rounds of questions before any code exists and choosing which findings to act on afterward. A full plan for a one-line fix costs more than it saves. The process earns its keep on features like the pause button, where the expensive mistakes are decisions nobody noticed they were making.

**Is this waterfall?** Not quite. Once the work ships, nobody maintains the spec again. By then its decisions live in the code, the tests, and the glossary. Waterfall front-loads a document that must stay correct for months. This front-loads a conversation that only needs to stay correct for an afternoon.

## What the engineer is for

Across all four libraries, the agent writes nearly every line. What remains for the engineer are the decisions only they can make, such as what happens to the packed bag, whether *skip* means *pause*, whether the merge is a one-way door, which of the critique's findings matter, and which of the retro's suggestions to keep. The skills exist to make sure those decisions get asked rather than silently guessed.
