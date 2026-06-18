#!/usr/bin/env python3
"""Render a Markdown file to a clean, self-contained HTML document.

Usage:
    python scripts/md_to_html.py plan.md
    python scripts/md_to_html.py plan.md --out plan.html
    python scripts/md_to_html.py plan.md --title "My Plan"

Produces a single HTML file with inline CSS and no external dependencies, so it
opens correctly straight from disk. Standard library only.

Supported Markdown: headings, paragraphs, bold/italic, inline code, links,
fenced code blocks, ordered/unordered lists, task checkboxes, tables,
blockquotes, and horizontal rules.
"""
from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

CODE_TOKEN = "\x00C{}\x00"

CSS = """
:root {
  --bg: #ffffff; --fg: #1f2328; --muted: #59636e; --accent: #0969da;
  --border: #d1d9e0; --code-bg: #f6f8fa; --quote-border: #d0d7de;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #0d1117; --fg: #e6edf3; --muted: #9198a1; --accent: #4493f8;
    --border: #30363d; --code-bg: #161b22; --quote-border: #30363d;
  }
}
* { box-sizing: border-box; }
body {
  margin: 0; background: var(--bg); color: var(--fg);
  font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans",
    Helvetica, Arial, sans-serif;
  font-size: 16px; line-height: 1.65;
}
main { max-width: 820px; margin: 0 auto; padding: 56px 24px 96px; }
h1, h2, h3, h4, h5, h6 { line-height: 1.25; margin: 1.8em 0 .6em; font-weight: 600; }
h1 { font-size: 2rem; margin-top: 0; padding-bottom: .3em; border-bottom: 1px solid var(--border); }
h2 { font-size: 1.5rem; padding-bottom: .3em; border-bottom: 1px solid var(--border); }
h3 { font-size: 1.25rem; }
h4 { font-size: 1rem; }
p { margin: 0 0 1em; }
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
ul, ol { margin: 0 0 1em; padding-left: 1.6em; }
li { margin: .25em 0; }
li.task { list-style: none; margin-left: -1.3em; }
li.task input { margin-right: .5em; }
code {
  font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace;
  font-size: .88em; background: var(--code-bg);
  padding: .2em .4em; border-radius: 6px;
}
pre {
  background: var(--code-bg); border: 1px solid var(--border);
  border-radius: 8px; padding: 14px 16px; overflow: auto; margin: 0 0 1em;
}
pre code { background: none; padding: 0; font-size: .85em; }
blockquote {
  margin: 0 0 1em; padding: .2em 1em; color: var(--muted);
  border-left: 4px solid var(--quote-border);
}
hr { border: none; border-top: 1px solid var(--border); margin: 2em 0; }
table { border-collapse: collapse; width: 100%; margin: 0 0 1em; display: block; overflow: auto; }
th, td { border: 1px solid var(--border); padding: 7px 13px; text-align: left; }
th { background: var(--code-bg); font-weight: 600; }
tr:nth-child(even) td { background: color-mix(in srgb, var(--code-bg) 45%, transparent); }
""".strip()


def is_safe_url(url: str) -> bool:
    """Allow http(s), mailto, fragments, and schemeless relative links only."""
    u = url.strip()
    if u.startswith(("http://", "https://", "mailto:", "#", "/", "./", "../")):
        return True
    # Reject anything that declares an explicit (unlisted) scheme, e.g. javascript:.
    if re.match(r"^[A-Za-z][A-Za-z0-9+.\-]*:", u):
        return False
    return True  # schemeless relative path


def _emph(text: str) -> str:
    """Escape text and apply bold/italic only (no code, no links)."""
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\w)_(.+?)_(?!\w)", r"<em>\1</em>", text)
    text = re.sub(r"(?<![\*\w])\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", text)
    return text


def render_inline(text: str) -> str:
    """Convert inline Markdown to HTML.

    Order matters: inline code is protected first (so brackets/asterisks inside
    code are inert), then links are parsed (URLs escaped exactly once and checked
    against a scheme allowlist; unsafe links degrade to plain text), then the
    remaining text is escaped and emphasised.
    """
    codes: list[str] = []

    def stash_code(match: re.Match) -> str:
        codes.append("<code>" + html.escape(match.group(1)) + "</code>")
        return CODE_TOKEN.format(len(codes) - 1)

    text = re.sub(r"`([^`]+)`", stash_code, text)

    out: list[str] = []
    pos = 0
    for match in re.finditer(r"\[([^\]]+)\]\(([^)\s]+)\)", text):
        out.append(_emph(text[pos:match.start()]))
        label = _emph(match.group(1))
        url = match.group(2).strip()
        if is_safe_url(url):
            out.append(f'<a href="{html.escape(url, quote=True)}">{label}</a>')
        else:
            out.append(label)
        pos = match.end()
    out.append(_emph(text[pos:]))
    result = "".join(out)

    for i, code in enumerate(codes):
        result = result.replace(CODE_TOKEN.format(i), code)
    return result


def is_table_separator(line: str) -> bool:
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    return bool(cells) and all(re.fullmatch(r":?-{1,}:?", c) for c in cells)


def split_row(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def convert(md: str) -> str:
    md = md.replace("\x00", "")  # guard the placeholder sentinel
    lines = md.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    out: list[str] = []
    i = 0
    n = len(lines)
    para: list[str] = []

    def flush_para() -> None:
        if para:
            out.append("<p>" + render_inline(" ".join(para).strip()) + "</p>")
            para.clear()

    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Fenced code block (handles variable-length ``` / ~~~ fences).
        fence = re.match(r"^(`{3,}|~{3,})", stripped)
        if fence:
            flush_para()
            marker = fence.group(1)
            close_re = re.compile(r"^" + marker[0] + "{" + str(len(marker)) + r",}\s*$")
            i += 1
            buf: list[str] = []
            while i < n and not close_re.match(lines[i].strip()):
                buf.append(lines[i])
                i += 1
            i += 1  # skip closing fence
            out.append("<pre><code>" + html.escape("\n".join(buf)) + "</code></pre>")
            continue

        # Blank line.
        if not stripped:
            flush_para()
            i += 1
            continue

        # Heading.
        heading = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)
        if heading:
            flush_para()
            level = len(heading.group(1))
            out.append(f"<h{level}>{render_inline(heading.group(2))}</h{level}>")
            i += 1
            continue

        # Horizontal rule.
        if re.fullmatch(r"(\*\s*){3,}|(-\s*){3,}|(_\s*){3,}", stripped):
            flush_para()
            out.append("<hr>")
            i += 1
            continue

        # Table (header row followed by separator).
        if "|" in line and i + 1 < n and is_table_separator(lines[i + 1]):
            flush_para()
            headers = split_row(line)
            ncols = len(headers)
            out.append("<table>\n<thead><tr>"
                       + "".join(f"<th>{render_inline(h)}</th>" for h in headers)
                       + "</tr></thead>\n<tbody>")
            i += 2
            while i < n and "|" in lines[i] and lines[i].strip():
                cells = split_row(lines[i])
                if len(cells) < ncols:
                    cells += [""] * (ncols - len(cells))
                elif len(cells) > ncols:
                    cells = cells[:ncols]
                out.append("<tr>" + "".join(
                    f"<td>{render_inline(c)}</td>" for c in cells) + "</tr>")
                i += 1
            out.append("</tbody>\n</table>")
            continue

        # Blockquote.
        if stripped.startswith(">"):
            flush_para()
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            out.append("<blockquote>" + render_inline(" ".join(buf).strip())
                       + "</blockquote>")
            continue

        # Lists (unordered or ordered).
        if re.match(r"^\s*([-*+]|\d+\.)\s+", line):
            flush_para()
            ordered = bool(re.match(r"^\s*\d+\.\s+", line))
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>")
            while i < n and re.match(r"^\s*([-*+]|\d+\.)\s+", lines[i]):
                item = re.sub(r"^\s*([-*+]|\d+\.)\s+", "", lines[i])
                task = re.match(r"^\[([ xX])\]\s+(.*)$", item)
                if task:
                    checked = " checked" if task.group(1).lower() == "x" else ""
                    out.append(
                        f'<li class="task"><input type="checkbox" disabled{checked}> '
                        + render_inline(task.group(2)) + "</li>")
                else:
                    out.append("<li>" + render_inline(item) + "</li>")
                i += 1
            out.append(f"</{tag}>")
            continue

        # Default: paragraph text.
        para.append(stripped)
        i += 1

    flush_para()
    return "\n".join(out)


def build_document(body_html: str, title: str) -> str:
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{html.escape(title)}</title>\n"
        f"<style>\n{CSS}\n</style>\n</head>\n<body>\n<main>\n"
        f"{body_html}\n</main>\n</body>\n</html>\n"
    )


def derive_title(md: str, fallback: str) -> str:
    for line in md.splitlines():
        m = re.match(r"^#\s+(.*)", line.strip())
        if m:
            return re.sub(r"[*`_]", "", m.group(1)).strip()
    return fallback


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Render a Markdown file to clean, self-contained HTML.")
    parser.add_argument("input", help="Path to the Markdown file.")
    parser.add_argument("--out", help="Output HTML path (default: alongside input).")
    parser.add_argument("--title", help="Document <title> (default: first H1 or filename).")
    args = parser.parse_args(argv if argv is not None else sys.argv[1:])

    src = Path(args.input)
    if not src.is_file():
        print(f"error: file not found: {src}", file=sys.stderr)
        return 2

    md = src.read_text(encoding="utf-8")
    title = args.title or derive_title(md, src.stem)
    document = build_document(convert(md), title)

    out = Path(args.out) if args.out else src.with_suffix(".html")
    out.write_text(document, encoding="utf-8")
    print(f"Wrote {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
