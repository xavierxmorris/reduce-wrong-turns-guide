# Agent execution contract

A short, reusable block that tells the AI coding agent exactly how to behave. Paste it into your plan (the **Small** template includes a trimmed version) or into your repo's instruction file so it applies to every run.

It exists because the most common wrong turns aren't bad code — they're the agent doing *more* or *other* than you asked: refactoring unrelated files, changing a public API, inventing a new pattern, or declaring success without running anything.

---

## The contract

```markdown
## Agent execution contract

**Scope**
- Work only on the current task. Do not opportunistically refactor unrelated code.
- Do not change public APIs, schemas, or shared interfaces unless the task explicitly asks for it.
- Do not introduce a new library, framework, or architectural pattern without flagging it first.

**Before editing**
- State which files you intend to change and your intended approach.
- If required context is missing or ambiguous, stop and ask — do not guess.
- Prefer the existing patterns in the files referenced by the plan.

**While editing**
- Make the smallest change that satisfies the acceptance criteria.
- Use repo-relative paths. Keep changes reviewable.

**After editing**
- Run the verification command(s) from the plan and show the actual output.
- Do not mark the task complete unless verification passes, or the failures are documented.
- If implementation reveals that the plan is wrong, stop and update the plan / record a decision — do not silently diverge.

**Out of bounds**
- Do not touch paths the plan lists as read-only or do-not-touch.
- Do not make security, auth, or compliance decisions on your own — surface them for human review.
```

---

## Why each rule (sourced)

| Rule | Reason | Source |
|---|---|---|
| No opportunistic refactors / API changes | Large blast radius; teammates and the agent reproduce the change across the codebase. | [Martin Fowler](https://martinfowler.com/articles/exploring-gen-ai/08-how-to-tackle-unreliability.html), 2024 |
| State files + approach before editing | Surfaces a wrong plan *before* code is written, when it's cheap to fix. | [Claude Code Best Practices](https://code.claude.com/docs/en/best-practices), 2025 |
| Stop and ask if context is missing | Prevents the model from guessing at unstated requirements. | [GitHub Blog](https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/), 2025 |
| Run checks and show evidence | Closes the verification loop so "looks done" isn't the only signal. | [Claude Code Best Practices](https://code.claude.com/docs/en/best-practices), 2025 |
| Update the plan if reality conflicts | The spec is the source of truth but not infallible; humans stay in the loop. | [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents), Dec 2024 |
| No solo security/compliance calls | High‑stakes domains need a verified, authoritative source. | [Martin Fowler](https://martinfowler.com/articles/exploring-gen-ai/08-how-to-tackle-unreliability.html), 2024 |
