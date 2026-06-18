# Anti-patterns

Each row is a common cause of wrong turns or extra AI iterations, why it hurts, and the fix.

| Anti-pattern | Why it causes wrong turns | Fix |
|---|---|---|
| **Vague scope** — "add auth", "improve performance" | The agent fills missing intent with assumptions, often wrong, discovered late. | Binary acceptance criteria: "Given X, when Y, then Z." |
| **No non-goals** | The agent gold‑plates or wanders into adjacent work. | Explicit "this does NOT cover X, Y, Z." |
| **No verification command** | The agent stops when it "looks done"; you become the test loop. | Include a runnable check: `npm test`, build, lint, `curl`, screenshot. |
| **Oversized tasks** | Context fills, the agent loses early constraints, changes are hard to review/roll back. | Decompose into small, independently verifiable tasks. |
| **Stale / bloated context** | Accumulated failed attempts and irrelevant history degrade responses; over‑long instruction files get ignored. | Prune; start a fresh session after repeated corrections; each instruction line must earn its place. |
| **Jumping to code with no plan** | Solves the wrong problem; expensive to unwind. | Explore → plan → implement → commit. |
| **Correcting the same error repeatedly** | The session fills with failed approaches and degrades further. | After ~2 corrections, start a fresh session with a better prompt summarising the failures. |
| **Absolute / machine-specific paths in shared plans** | Break across OSes and teammates. | Use repo‑relative paths (`src/auth/session.ts`). |
| **New patterns without team alignment** | The agent reproduces the pattern across the codebase — large blast radius. | Flag new patterns for human review; add approved ones to the instruction file. |
| **Trusting AI on security / compliance** | High‑stakes domains have a low margin of error. | Verify against an authoritative source; keep these decisions human. |
| **No shared instruction file in the repo** | Every teammate and run starts cold; redundant exploration; pattern drift. | Commit `copilot-instructions.md` / `CLAUDE.md` / `AGENTS.md`; run the context smoke test. |
| **Monolithic multi-week spec** | Too large for one context, too abstract for acceptance criteria. | Break into feature‑level plans, each with its own criteria and task list. |
| **Treating the spec as infallible** | Reality uncovered mid‑build contradicts it; the agent silently diverges or blindly follows a wrong spec. | If reality conflicts with the plan, stop and update the plan / log a decision. |

---

## Sources

- [Anthropic — Claude Code Best Practices](https://code.claude.com/docs/en/best-practices) (2025)
- [Anthropic — Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) (Dec 2024)
- [GitHub Spec Kit](https://github.com/github/spec-kit) (2025)
- [GitHub Blog — Spec‑driven development with AI](https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/) (2025)
- [GitHub Docs — Repository custom instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions) (2025)
- [Martin Fowler / ThoughtWorks — Tackling Unreliability](https://martinfowler.com/articles/exploring-gen-ai/08-how-to-tackle-unreliability.html) (2024)
