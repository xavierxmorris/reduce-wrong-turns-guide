# Scripts

Helper scripts for the reduce-wrong-turns workflow. **Standard library only** — no
`pip install` required (Python 3.8+).

| Script | Purpose |
|---|---|
| `new_plan.py` | Scaffold a tiered plan (`small` / `medium` / `large`) from `../templates`. |
| `lint_plan.py` | Check a plan has the high-leverage sections, filled in, before you hand it to an agent. |
| `md_to_html.py` | Render any Markdown file to a clean, self-contained HTML document. |

## Examples

```bash
# Scaffold
python scripts/new_plan.py --tier medium --title "Add Google OAuth" --out plan.md

# Lint (exit 1 on errors; --strict makes warnings fail too)
python scripts/lint_plan.py plan.md
python scripts/lint_plan.py plan.md --strict

# Render to HTML (defaults to plan.html next to the input)
python scripts/md_to_html.py plan.md --out plan.html
```

## Suggested pre-commit / CI use

Fail a pull request if a committed plan is incomplete:

```bash
python scripts/lint_plan.py docs/specs/my-feature.md --strict
```

All three scripts return standard exit codes (`0` ok, `1` problems found, `2` usage error),
so they compose cleanly in CI.
