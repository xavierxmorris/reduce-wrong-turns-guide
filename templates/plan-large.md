# Plan: <title>

## Goal
<1–2 sentences: the user-visible outcome.>

## Non-goals
- <What this does NOT cover. Prevents scope creep.>

## Context
- Files to read first: `path/a.ts`, `path/b.ts`
- Pattern to follow: `path/example.ts`
- Do NOT touch: `path/legacy/`

## Architecture / approach
<Chosen approach + rationale. Note alternatives rejected and why.>

## Interfaces & contracts
- API contracts: <endpoints, request/response shapes>
- Data model / schema changes: <migrations, backward compatibility>
- Event/message formats: <if any>
- Feature flags: <names, default state>

## Acceptance criteria
- [ ] Given <context>, when <action>, then <outcome>

## Task breakdown
- [ ] Task 1: <specific action> — verify: <check>
- [ ] Task 2: <specific action> — verify: <check>

## Test strategy
- Unit: <required? what?>
- Integration: <required? what?>
- E2E / manual: <required? what?>
- Out of scope for testing: <what not to test>

## Verification
```bash
<exact command that returns pass/fail, e.g. npm test>
```

## Rollout / rollback
- Rollout: <staged? flagged? %?>
- Rollback: <how to revert safely>
- Migration: <forward + backward>

## Open questions
| Question | Blocking? | Who resolves |
|---|---|---|
| | | |

## Decision log
| Decision | Rationale | Owner | Date |
|---|---|---|---|
| | | | |

## Approvals (only where there's real risk)
| Role | Name | Status | Date |
|---|---|---|---|
| Tech Lead | | ☐ | |
| Security (if applicable) | | ☐ | |

## Agent instructions
- Work only on the current task. No opportunistic refactors.
- Don't change public APIs, schemas, or shared interfaces unless this plan asks for it.
- State the files you'll change and your approach before editing.
- Run the verification command(s) and show the output. Stop and ask if context is missing.
- If reality contradicts this plan, stop and update the plan / log a decision.
