# Reduce Wrong Turns

A practical guide, templates, and scripts for sharing a plan with a team that builds **with an AI coding agent** (GitHub Copilot, Claude Code, Cursor, Codex) — so the team is efficient and **minimises wrong turns and extra back‑and‑forth iterations with the AI**.

> **Core idea:** Wrong turns and extra AI iterations come from **ambiguity and missing context**. Every authoritative source converges on the same fix:
>
> **Clarify ambiguity → plan before coding → break work into small, independently verifiable tasks → give the agent a runnable check.**

This repo turns that idea into something a team can actually use: tiered plan templates, an agent execution contract, an instruction‑file setup, and scripts to scaffold, lint, and render plans.

---

## Why this exists

A vague prompt forces the model to guess at thousands of unstated requirements. It makes reasonable assumptions, and some are wrong — and you often don't find out until deep into implementation. Spec‑driven development inverts this: the plan is the shared source of truth, and the agent executes against it. ([GitHub Spec Kit](https://github.com/github/spec-kit), 2025)

For a **bigger team**, the dominant cost is ambiguity *between people*, which the agent then amplifies across the codebase. A shared, reviewed plan plus a committed instruction file keeps every teammate **and** every agent run aligned.

---

## Quick start

```bash
# 1. Scaffold a plan (tiers: small | medium | large)
python scripts/new_plan.py --tier medium --title "Add Google OAuth" --out plan.md

# 2. Lint it — checks the required sections are present and non-empty
python scripts/lint_plan.py plan.md

# 3. Render a clean, self-contained HTML version to share/review
python scripts/md_to_html.py plan.md --out plan.html
```

No third‑party dependencies — the scripts use the Python standard library only (Python 3.8+).

---

## What's inside

| Path | What it is |
|---|---|
| [`docs/reduce-wrong-turns.md`](docs/reduce-wrong-turns.md) | The full guide: principles, what reduces wrong turns most, sourced. |
| [`docs/plan-template.md`](docs/plan-template.md) | **Tiered** plan templates (small / medium / large) — use the smallest one that fits. |
| [`docs/agent-execution-contract.md`](docs/agent-execution-contract.md) | Drop‑in rules that tell the agent exactly how to behave. |
| [`docs/instruction-files.md`](docs/instruction-files.md) | Tool matrix for `copilot-instructions.md` / `CLAUDE.md` / `.cursor/rules`, plus a context smoke test. |
| [`docs/anti-patterns.md`](docs/anti-patterns.md) | The things that cause wrong turns, and the fix for each. |
| [`templates/`](templates) | The raw template files the scaffolder copies from. |
| [`scripts/`](scripts) | `new_plan.py`, `lint_plan.py`, `md_to_html.py`. |

---

## The short version (TL;DR)

1. **Use a tiered plan.** Don't impose a heavy template on a typo fix. Pick small / medium / large.
2. **Always state non‑goals.** What's *out* of scope stops gold‑plating and wandering.
3. **Point to example files to copy.** "Follow `src/api/payments.ts` for error handling" is one of the biggest single wins.
4. **Include a runnable verification command.** `npm test`, a build, a lint, a `curl` — so the agent self‑checks instead of stopping at "looks done."
5. **Add an agent execution contract.** No opportunistic refactors; don't change public APIs unless asked; state files+approach before editing; stop and ask if context is missing.
6. **Commit a shared instruction file** and run a smoke test to confirm the agent actually reads it.
7. **Use repo‑relative paths**, not machine‑absolute paths, in anything you share.
8. **If reality contradicts the plan, stop and update the plan** — don't let the agent silently diverge.

---

## Sources

This guide is synthesised from current (2024–2026) authoritative sources and validated by an independent review pass:

- [GitHub Spec Kit](https://github.com/github/spec-kit) — spec‑driven development (2025)
- [Anthropic — Claude Code Best Practices](https://code.claude.com/docs/en/best-practices) (2025)
- [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) (Dec 2024)
- [GitHub Docs — Repository custom instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) (2025)
- [GitHub Blog — Spec‑driven development with AI](https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/) (2025)
- [Martin Fowler / ThoughtWorks — Tackling Unreliability](https://martinfowler.com/articles/exploring-gen-ai/08-how-to-tackle-unreliability.html) (2024)

See each doc for inline citations.

## License

[MIT](LICENSE)
