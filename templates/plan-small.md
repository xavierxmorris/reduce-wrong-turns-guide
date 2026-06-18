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
