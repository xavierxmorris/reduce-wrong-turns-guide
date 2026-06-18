#!/usr/bin/env python3
"""Scaffold a tiered plan from the templates in ../templates.

Usage:
    python scripts/new_plan.py --tier medium --title "Add Google OAuth" --out plan.md

Tiers: small | medium | large. Use the smallest tier that fits the work.
Standard library only; no third-party dependencies.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

TIERS = ("small", "medium", "large")


def repo_root() -> Path:
    """Return the repo root (parent of the scripts/ directory)."""
    return Path(__file__).resolve().parent.parent


def template_path(tier: str) -> Path:
    return repo_root() / "templates" / f"plan-{tier}.md"


def build_plan(tier: str, title: str) -> str:
    src = template_path(tier)
    if not src.is_file():
        raise FileNotFoundError(f"Template not found: {src}")
    text = src.read_text(encoding="utf-8")
    return text.replace("<title>", title)


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Scaffold a tiered plan (small | medium | large)."
    )
    parser.add_argument(
        "--tier",
        choices=TIERS,
        default="small",
        help="Plan tier. Use the smallest that fits (default: small).",
    )
    parser.add_argument(
        "--title",
        default="<title>",
        help="Plan title; substituted into the template.",
    )
    parser.add_argument(
        "--out",
        default="-",
        help="Output file path, or '-' for stdout (default: stdout).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite the output file if it already exists.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv if argv is not None else sys.argv[1:])
    try:
        plan = build_plan(args.tier, args.title)
    except FileNotFoundError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.out == "-":
        sys.stdout.write(plan)
        return 0

    out = Path(args.out)
    if out.exists() and not args.force:
        print(
            f"error: {out} already exists (use --force to overwrite)",
            file=sys.stderr,
        )
        return 1
    out.write_text(plan, encoding="utf-8")
    print(f"Wrote {args.tier} plan to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
