# Tiered plan templates

Use the **smallest tier that fits**. Imposing a heavy template on a typo fix wastes everyone's time and trains the team to ignore the process. Scale up only as scope, risk, and the number of people involved grow.

| Tier | Use when | Sections |
|---|---|---|
| **Small** | One file or a narrow change; you could describe the diff in a sentence. | Goal · Non‑goals · Context · Acceptance criteria · Verification |
| **Medium** | A feature spanning a few files; one developer + agent over a day or two. | Small + Architecture notes · Task breakdown · Test strategy · Open questions |
| **Large** | Cross‑team, risky, or multi‑week work; integration or migration. | Medium + Interface/data contracts · Rollout/rollback · Decision log · Approvals |

The raw files live in [`../templates/`](../templates) and are what `scripts/new_plan.py` copies from.

---

## Small

````markdown
# Plan: <title>

## Goal
<1–2 sentences: the user-visible outcome.>

## Non-goals
- <What this does NOT cover. Prevents scope creep.>

## Context
- Files to read first: `path/a.ts`, `path/b.ts`
- Pattern to follow: `path/example.ts`
- Do NOT touch: `path/legacy/`

## Acceptance criteria
- [ ] Given <context>, when <action>, then <outcome>

## Verification
```bash
<exact command that returns pass/fail, e.g. npm test>
```

## Agent instructions
- Work only on this task. No opportunistic refactors.
- State the files you'll change and your approach before editing.
- Run the verification command and show the output. Stop and ask if context is missing.
````

---

## Medium

Everything in **Small**, plus:

```markdown
## Architecture / approach
<Chosen approach + rationale. Note alternatives rejected and why.>

## Task breakdown
<Each task small and independently verifiable.>
- [ ] Task 1: <specific action> — verify: <check>
- [ ] Task 2: <specific action> — verify: <check>

## Test strategy
- Unit: <required? what?>
- Integration: <required? what?>
- E2E / manual: <required? what?>
- Out of scope for testing: <what not to test>

## Open questions
| Question | Blocking? | Who resolves |
|---|---|---|
| | | |
```

---

## Large

Everything in **Medium**, plus:

```markdown
## Interfaces & contracts
- API contracts: <endpoints, request/response shapes>
- Data model / schema changes: <migrations, backward compatibility>
- Event/message formats: <if any>
- Feature flags: <names, default state>

## Rollout / rollback
- Rollout: <staged? flagged? %?>
- Rollback: <how to revert safely>
- Migration: <forward + backward>

## Decision log
| Decision | Rationale | Owner | Date |
|---|---|---|---|
| | | | |

## Approvals (only where there's real risk)
| Role | Name | Status | Date |
|---|---|---|---|
| Tech Lead | | ☐ | |
| Security (if applicable) | | ☐ | |
```

---

## Why these sections (sourced)

- **Non‑goals / out‑of‑scope** — without them the agent fills blanks with assumptions and gold‑plates. ([Claude Code Best Practices](https://code.claude.com/docs/en/best-practices), 2025)
- **Files to read + pattern to follow** — agents are pattern‑completers; naming the example file is one of the highest‑leverage additions.
- **Acceptance criteria + verification command** — gives the agent a pass/fail signal so it self‑checks instead of stopping at "looks done." ([Claude Code Best Practices](https://code.claude.com/docs/en/best-practices), 2025)
- **Small, independently verifiable tasks** — each can be implemented and tested in isolation. ([Spec Kit](https://github.com/github/spec-kit), 2025)
- **Open questions / decision log** — for bigger teams, ambiguity *between people* is the main iteration driver; surfacing and recording decisions stops re‑litigation.
- **Interfaces & contracts** — wrong turns happen at integration boundaries more than inside isolated code.
- **Rollout/rollback** — risky changes need a safe path back.
- **Approvals** — keep them only where there's real risk; a sign‑off table that gates nothing just adds ceremony.
