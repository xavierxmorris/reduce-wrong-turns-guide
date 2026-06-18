# Reduce wrong turns with AI coding agents

A field guide for teams executing a plan **with** an AI coding agent. The goal is narrow and practical: fewer wrong turns, fewer wasted iterations.

Every claim here is sourced. Where the raw research and an independent review disagreed, the review's correction is the one written down.

---

## The core principle

Wrong turns and extra AI iterations come from **ambiguity and missing context**. The fix that every authoritative source converged on:

> **Clarify ambiguity before planning → plan before coding → break work into small, independently verifiable tasks → give the agent a runnable check.**

GitHub Spec Kit, Anthropic's Claude Code guidance, and GitHub's own docs all say this in different words. Spec‑driven development inverts the usual model: the spec/plan is the source of truth, and code is the generated output. ([Spec Kit](https://github.com/github/spec-kit), 2025; [Claude Code Best Practices](https://code.claude.com/docs/en/best-practices), 2025)

A vague prompt like "add photo sharing" forces the model to guess at thousands of unstated requirements. It makes reasonable assumptions and some are wrong — and you often won't discover which until deep into implementation. ([GitHub Blog](https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/), 2025)

---

## What reduces wrong turns most (highest leverage first)

### 1. A shared instruction file in the repo
Commit a context file so every teammate **and** every agent run starts with the same ground truth. The file depends on the tool — see [instruction-files.md](instruction-files.md) for the matrix.

- Keep it short (≤ ~2 pages / ~200 lines). **Bloated instruction files can cause the agent to ignore your actual instructions** — each line should pass the test: *"would removing this cause a mistake?"* ([Claude Code Best Practices](https://code.claude.com/docs/en/best-practices), 2025)
- Include: build/test/lint/run commands, code style that *differs from defaults*, architecture decisions, branch/PR etiquette, known gotchas.
- Exclude: anything the agent can infer by reading code, standard language conventions, long tutorials, file‑by‑file descriptions.
- Don't assume it loaded — run a **context smoke test** (below).

### 2. Explicit non‑goals
State what is **out of scope**. Without non‑goals, the agent gold‑plates or wanders into adjacent work. This is one of the cheapest, highest‑impact lines in any plan.

### 3. Point to example files to copy
"Follow `src/api/payments.ts` for error handling" and "match the test style in `tests/foo.test.ts`" outperform any abstract description. Agents are pattern‑completers; give them the pattern. ([Claude Code Best Practices](https://code.claude.com/docs/en/best-practices), 2025)

### 4. A runnable verification check
Give the agent something that returns pass/fail — a test suite, a build exit code, a linter, a `curl`, a screenshot comparison. *"Without a check it can run, 'looks done' is the only signal available, and you become the verification loop."* Ask the agent to **show the evidence** (the command and its output), not just assert success. ([Claude Code Best Practices](https://code.claude.com/docs/en/best-practices), 2025)

### 5. An agent execution contract
Tell the agent exactly how to behave: work only on the current task, no opportunistic refactors, don't change public APIs unless asked, state intended files + approach before editing, run the checks after, and stop and ask if required context is missing. See [agent-execution-contract.md](agent-execution-contract.md). This directly removes a whole class of wrong turns.

### 6. Small, independently verifiable tasks
Decompose the plan into chunks each implementable and testable in isolation — *"create a user registration endpoint that validates email format,"* not *"build authentication."* Small tasks give the agent a way to validate as it goes and keep the change reviewable. ([Spec Kit](https://github.com/github/spec-kit), 2025)

### 7. Plan‑then‑act
Separate **explore → plan → implement → commit**. Let the agent read and produce a plan *before* it edits anything; review the plan; then execute. Jumping straight to code "can produce code that solves the wrong problem." For a one‑sentence diff, skip the plan — planning has overhead too. ([Claude Code Best Practices](https://code.claude.com/docs/en/best-practices), 2025)

---

## The context smoke test

A shared instruction file only helps if the agent actually reads it. Before relying on it, ask:

> "Before writing any code, summarise the constraints and conventions from this repo's instruction file."

If the summary is wrong or empty, the file isn't being loaded (wrong path, wrong tool convention, or the feature is off). Fix that before blaming the plan.

---

## Tool portability notes

The principles are universal; the commands are not.

- **Instruction files differ by tool** — `.github/copilot-instructions.md`, `CLAUDE.md`, `.cursor/rules`. Don't assume one file covers every agent your team uses. ([GitHub Docs](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions), 2025)
- **Use repo‑relative paths** (`src/auth/session.ts`) in anything you share. Absolute paths (`C:\Users\…`, `/Users/…`) are machine‑ and OS‑specific and break across the team.
- **"Start a fresh session"** beats fighting a degraded one. If you've corrected the agent repeatedly on the same issue, open a new session with an improved prompt that summarises the prior failures. (Claude calls this `/clear`; the principle is tool‑agnostic.) Context degrades as it fills. ([Claude Code Best Practices](https://code.claude.com/docs/en/best-practices), 2025)

---

## When reality contradicts the plan

The plan is the source of truth, but it is not infallible. If implementation uncovers something that contradicts the plan, the agent (or developer) should **stop and update the plan or record a decision** — not silently diverge, and not blindly follow a now‑wrong spec. Keep humans in the loop: human review stays crucial even when automated tests pass. ([Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents), Dec 2024)

---

## Team collaboration

- **Version plans like code** — branch, review, merge. Pivots become systematic regenerations instead of chaos. ([Spec Kit](https://github.com/github/spec-kit), 2025)
- **Commit the shared instruction file to git** so the team contributes to it; keep personal overrides out of the shared file.
- **Review the instruction file like code** and prune it regularly — if the agent keeps doing something you have a rule against, the file is probably too long and the rule is getting lost.
- **Flag new patterns for human review.** A new pattern has a large blast radius: teammates pick it up and the agent reproduces it across the codebase. ([Martin Fowler](https://martinfowler.com/articles/exploring-gen-ai/08-how-to-tackle-unreliability.html), 2024)
- **Don't trust the agent for security/compliance** without verifying against an authoritative source.

---

## Keep it simple

Add process only when simpler approaches fall short. Start with a plain prompt, add a plan when the change spans multiple files or you're unsure of the approach, and reserve the full template for risky or cross‑team work. The tiered templates in [plan-template.md](plan-template.md) exist precisely so you don't over‑engineer a small change. ([Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents), Dec 2024)
