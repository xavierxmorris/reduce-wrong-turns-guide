# Instruction files: the shared context that prevents cold starts

A committed instruction file is the single highest‑leverage way to keep every teammate **and** every agent run aligned. Without one, every session starts cold: the agent re‑explores the codebase, wastes turns, and may adopt a different pattern each time.

The catch: **different tools read different files.** A `CLAUDE.md` does nothing for a teammate using Copilot. Map your team's tools to the right files, and verify each one is actually loaded.

---

## Tool matrix

| Tool | Shared instruction file | Scope | Notes |
|---|---|---|---|
| **GitHub Copilot** | `.github/copilot-instructions.md` | Repo‑wide | Also supports `.github/instructions/NAME.instructions.md` with `applyTo:` globs for path‑specific rules, and `AGENTS.md`. Keep it ≤ ~2 pages, not task‑specific. ([GitHub Docs](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions), 2025) |
| **Claude Code** | `CLAUDE.md` | Repo root (checked into git) | Cascades: managed policy → user (`~/.claude/CLAUDE.md`) → project (`./CLAUDE.md` or `./.claude/CLAUDE.md`) → local (`./CLAUDE.local.md`, gitignored). Keep under ~200 lines. ([Claude memory](https://code.claude.com/docs/en/memory), 2025) |
| **Cursor** | `.cursor/rules/*.mdc` (Project Rules) | Project, with per‑rule scoping | Newer projects use `.mdc` rule files under `.cursor/rules/`; the legacy single‑file `.cursorrules` at the repo root still works but is deprecated. |
| **OpenAI Codex / Codex CLI** | `AGENTS.md` | Repo / per‑directory | The emerging cross‑tool convention; many agents now read `AGENTS.md`. |

If your team uses more than one tool, either maintain the equivalent files or keep one canonical file (often `AGENTS.md`) and have the others reference/duplicate it.

---

## What to include vs. exclude

| ✅ Include | ❌ Exclude |
|---|---|
| Build / test / lint / run commands the agent can't guess | Anything the agent can infer by reading code |
| Code style that **differs from defaults** | Standard language conventions |
| Architecture decisions specific to this project | File‑by‑file codebase descriptions |
| Branch naming & PR etiquette | Detailed API docs (link instead) |
| Known gotchas / non‑obvious behaviour | Long explanations or tutorials |
| "Trust these instructions; only search if incomplete or wrong" | Information that changes frequently |

**Each line should pass the test:** *would removing this cause the agent to make a mistake?* If not, cut it. Bloated instruction files can cause the agent to ignore your actual instructions. ([Claude Code Best Practices](https://code.claude.com/docs/en/best-practices), 2025)

---

## The context smoke test

A file you committed is worthless if the agent isn't reading it. Before relying on it, ask the agent:

> "Before writing any code, summarise the constraints and conventions from this repo's instruction file."

- **Good summary** → it's loaded; proceed.
- **Wrong or empty** → wrong path, wrong tool convention, or the feature is off. Fix that first.

---

## Treat it like code

- **Commit it to git** so the team contributes; keep personal overrides in the gitignored/local variant.
- **Review it like code** when something goes wrong, and **prune regularly**. If the agent keeps doing something you have a rule against, the file is probably too long and the rule is getting lost.
- **Org‑wide policy** can be enforced one level up (managed‑policy `CLAUDE.md`, or a generated `copilot-instructions.md`) for security and compliance standards across all developers.

---

## A minimal starting template

```markdown
# <Project> — agent instructions

## Commands
- Build: `<cmd>`
- Test: `<cmd>`
- Lint: `<cmd>`
- Run locally: `<cmd>`

## Conventions (only what differs from defaults)
- <style/convention>
- Branch names: `<pattern>`; PRs: `<etiquette>`

## Architecture notes
- <key decisions, entry points>

## Gotchas
- <non-obvious behaviour the agent would get wrong>

Trust these instructions. Only search the codebase if the information here is incomplete or appears incorrect.
```
