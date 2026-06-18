#!/usr/bin/env python3
"""Lint a plan file for the sections that most reduce wrong turns.

Checks that a plan contains the high-leverage sections and that they are not
left as empty placeholders. Designed to be fast feedback before you hand the
plan to an AI agent.

Usage:
    python scripts/lint_plan.py plan.md
    python scripts/lint_plan.py plan.md --strict   # warnings become errors

Exit codes: 0 = ok, 1 = errors found, 2 = bad usage / file missing.
Standard library only; no third-party dependencies.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# Required headings: (canonical name, regex matched against heading text).
REQUIRED = [
    ("Goal", r"^goal\b"),
    ("Non-goals", r"^non[- ]goals?\b"),
    ("Acceptance criteria", r"^acceptance criteria\b"),
    ("Verification", r"^verification\b"),
]

# Recommended headings (warn, don't fail, unless --strict).
RECOMMENDED = [
    ("Context", r"^context\b"),
    ("Agent instructions", r"^agent instructions\b"),
]

# Placeholder tokens that indicate an unfilled template.
PLACEHOLDER_RE = re.compile(r"<[^>\n]+>")
HEADING_RE = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$")


def split_sections(lines: list[str]) -> list[tuple[str, list[str]]]:
    """Split markdown into (heading_text, body_lines), ignoring fenced code."""
    sections: list[tuple[str, list[str]]] = []
    current_heading = ""
    body: list[str] = []
    in_fence = False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            body.append(line)
            continue
        match = HEADING_RE.match(line) if not in_fence else None
        if match:
            sections.append((current_heading, body))
            current_heading = match.group(1).strip()
            body = []
        else:
            body.append(line)
    sections.append((current_heading, body))
    return sections


def heading_present(sections, pattern: str) -> tuple[bool, list[str]]:
    rx = re.compile(pattern, re.IGNORECASE)
    for heading, body in sections:
        if rx.search(heading.lower()):
            return True, body
    return False, []


def body_is_empty(body: list[str]) -> bool:
    """True if the section has no real content (blank or only placeholders)."""
    for line in body:
        text = line.strip()
        if not text or text.startswith("```"):
            continue
        # Strip list/checkbox/table markers and placeholders.
        text = re.sub(r"^[-*+>]\s*", "", text)
        text = re.sub(r"^\[[ xX]\]\s*", "", text)
        text = PLACEHOLDER_RE.sub("", text)
        text = text.replace("|", "").replace("-", "").strip()
        if text:
            return False
    return True


def section_placeholders(body: list[str]) -> list[str]:
    """Return any unfilled <placeholder> tokens left inside a section."""
    found = {m.group(0) for line in body for m in PLACEHOLDER_RE.finditer(line)}
    return sorted(found)


def lint(path: Path, strict: bool) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    sections = split_sections(lines)

    for name, pattern in REQUIRED:
        present, body = heading_present(sections, pattern)
        if not present:
            errors.append(f"missing required section: '{name}'")
            continue
        if body_is_empty(body):
            errors.append(f"section '{name}' is empty or only placeholders")
            continue
        leftover = section_placeholders(body)
        if leftover:
            preview = ", ".join(leftover[:4]) + (" ..." if len(leftover) > 4 else "")
            errors.append(f"section '{name}' still has unfilled placeholders: {preview}")

    # Verification must contain a runnable, non-placeholder command block.
    present, body = heading_present(sections, r"^verification\b")
    if present:
        if "```" not in "\n".join(body):
            errors.append("'Verification' has no fenced command block (add a runnable check)")
        else:
            fenced = "\n".join(
                l for l in body if not l.strip().startswith("```"))
            if PLACEHOLDER_RE.sub("", fenced).strip() == "" or PLACEHOLDER_RE.search(fenced):
                errors.append("'Verification' command is empty or a placeholder")

    for name, pattern in RECOMMENDED:
        present, body = heading_present(sections, pattern)
        if not present:
            warnings.append(f"recommended section missing: '{name}'")
        elif body_is_empty(body):
            warnings.append(f"recommended section '{name}' is empty or only placeholders")

    # Flag any remaining unfilled <placeholders> across the whole document.
    leftover = sorted({m.group(0) for m in PLACEHOLDER_RE.finditer("\n".join(lines))})
    if leftover:
        warnings.append(
            "unfilled placeholders remain: " + ", ".join(leftover[:8])
            + (" ..." if len(leftover) > 8 else "")
        )

    if strict:
        errors.extend(warnings)
        warnings = []
    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lint a plan file.")
    parser.add_argument("plan", help="Path to the plan markdown file.")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat warnings as errors.",
    )
    args = parser.parse_args(argv if argv is not None else sys.argv[1:])

    path = Path(args.plan)
    if not path.is_file():
        print(f"error: file not found: {path}", file=sys.stderr)
        return 2

    errors, warnings = lint(path, args.strict)

    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}")

    if errors:
        print(f"\n{path}: FAILED ({len(errors)} error(s), {len(warnings)} warning(s))")
        return 1
    print(f"\n{path}: OK ({len(warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
