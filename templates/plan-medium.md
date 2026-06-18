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

## Open questions
| Question | Blocking? | Who resolves |
|---|---|---|
| | | |

## Agent instructions
- Work only on this task. No opportunistic refactors.
- Don't change public APIs unless this plan asks for it.
- State the files you'll change and your approach before editing.
- Run the verification command and show the output. Stop and ask if context is missing.
