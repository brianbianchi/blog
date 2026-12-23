# Building Codebases Agents Can Be Trusted With

Coding agents can now write a large share of a team's code. The bottleneck has moved from writing to reviewing code.

Trust in what agents produce does not come from better prompts or longer instruction files. It comes from an environment where verification is easier, because most mistakes are either impossible to write or caught automatically before anyone reviews the change.

## The core rule

**When you correct an agent, make the mistake impossible instead of explaining it.**

There are four ways to prevent a mistake:

| Layer | How it works | Example |
| --- | --- | --- |
| Codebase | The mistake cannot be written | Only one HTTP client exists |
| Checks | The mistake fails the build | A lint rule bans raw `fetch` |
| Verification | The mistake is caught at runtime | A test drives the checkout flow |
| Prose | The agent is asked to avoid it | A note in `AGENTS.md` |

Reach for the highest layer that works. Each correction pushed up the list is one fewer thing to catch in review. Over time, review shrinks until agents can safely merge most of their own changes.

## 1. Make the codebase a good example

Agents learn from the code around them. To an agent, every workaround and deprecated pattern looks like an accepted convention, and it will copy them. Bad patterns spread quickly when many agents work in parallel, so the codebase needs to show only the patterns you want repeated.

Three habits help.

**Wrap risky APIs in safe ones.** Some APIs take expertise to use well. Agents tend to misuse them. Suppose every feature calls `fetch` directly and handles auth, retries, and errors in its own way. An agent will pick one of those versions at random. Provide a single `apiClient` that does it correctly, and there is nothing left to get wrong.

**Let structure carry the rules.** If server code must never run in the browser, put it in `src/server/` and client code in `src/client/`, then forbid imports between them. The directory layout now explains the rule better than any document could.

**Keep one way to do each thing.** When old and new patterns coexist, agents cannot tell which one is preferred. Finish migrations and delete the old path.

## 2. Enforce rules with checks

A rule that nothing enforces will eventually be broken. Lint rules, type systems, and tests enforce rules without depending on an agent's judgment.

Here is the `fetch` rule from above as an ESLint config.

```js
// eslint.config.js
export default [
  {
    files: ["src/**/*.{ts,tsx}"],
    ignores: ["src/api/**"],
    rules: {
      "no-restricted-globals": ["error", {
        name: "fetch",
        message: "Use apiClient from src/api. It handles auth, retries, and errors.",
      }],
    },
  },
];
```

The error message matters as much as the rule. It tells the agent what to do instead, so the agent does not invent a new workaround.

Types work the same way. If user IDs and order IDs are both plain strings, an agent can pass one where the other belongs. Giving each its own type turns that mistake into a compile error.

```ts
type UserId = string & { readonly brand: "UserId" };
type OrderId = string & { readonly brand: "OrderId" };

function getOrder(id: OrderId) { /* ... */ }

getOrder(user.id); // Type error
```

### Why a check beats a comment

Agents often use comments to justify shortcuts. A typical example looks like this.

```ts
// Wait a tick so the state has updated before reading it.
setTimeout(() => save(form.value), 0);
```

The comment makes the hack look deliberate. The next agent sees it, copies both the hack and the comment, and the pattern spreads. Nobody fixes the real timing bug.

Comments also go stale, and nothing enforces them. A lint rule that bans `setTimeout` in components, with a message pointing at the proper fix, stops the pattern for good.

## 3. Verify that the code works

Checks confirm that code is well formed. They cannot confirm that it does what the user wanted. Verification closes that gap.

**Let agents run the app.** Give agents a way to start the application, use it through a browser or CLI, and capture screenshots or videos. Reviewers can then look at what the change does instead of reading every line of the diff.

**Name your features.** Keep a feature map that lists every user-facing feature and where to find it. Agents and humans then share a vocabulary, and "the panel on the left" becomes an exact location.

**Build reusable tools.** If agents verify the same flows repeatedly, write a script that drives them. Agents then reuse a tested tool instead of improvising one each time.

**Test properties, not just examples.** A property-based test checks a rule across many generated inputs.

```ts
import fc from "fast-check";

test("discounts never make the total negative", () => {
  fc.assert(
    fc.property(fc.array(fc.integer({ min: 0, max: 100 })), (discounts) => {
      expect(applyDiscounts(100, discounts)).toBeGreaterThanOrEqual(0);
    }),
  );
});
```

## 4. Write down only the judgment calls

Instruction files such as `AGENTS.md` are the weakest layer. Nothing enforces them, so they should hold only the rules a tool cannot check.

Before adding a rule to an instruction file, ask whether two experienced engineers could look at the same code and disagree about whether it follows the rule.

- **If they could not disagree**, the rule is mechanical. Make it a lint rule, a type, or a test.
- **If they could disagree**, the rule needs judgment. Write it down.

| Mechanical, so make it a check | Needs judgment, so write it down |
| --- | --- |
| Don't use moment.js | When to extract a shared component |
| Don't import server code in the client | When a change needs a refactor first |
| Always use `apiClient` | When a feature needs its own page |

Written rules fail in two ways. Agents sometimes ignore them, and they sometimes follow them too strictly, applying a rule where it no longer makes sense. Both problems shrink when each rule includes its reason.

Compare these two versions of the same rule.

> Don't create shared components.

> Prefer duplication until a third use case appears. Extract a shared component only when the call sites change for the same reason, because merging code that changes for different reasons couples unrelated features.

The first version is a ban that the agent will apply everywhere. The second explains the goal, so the agent can tell when an exception is reasonable.

## Build foundations before automation

It is tempting to jump straight to fully automated pipelines where agents find bugs, fix them, and merge the fixes. That only works on top of a solid base. If the basic coding loop produces poor code, automation will produce more of it.

Build the foundations first. With a clean codebase, strong checks, and good verification, changes tend to be correct by default, and automation becomes safe to add.

## Summary

When an agent makes a mistake, work through these questions in order.

1. Can I change the code so the mistake cannot be written?
2. Can a lint rule, type, or test catch it?
3. Can verification catch it at runtime?
4. If none of these work, can I write it down as a heuristic with a reason?

Each answer higher on the list makes the codebase a little more trustworthy for the next agent.
