#!/usr/bin/env python3
"""Convert docs/SUMMARY.md (former GitLab wiki sidebar) into a MkDocs nav: block.

Rules:
  '##### Heading'            -> nav section
  '##### [Heading](page.md)' -> nav section whose first child is that page (Material
                                renders it as the section's index page)
  '- [Text](page.md)'        -> nav entry, nesting preserved by indentation
  '- Text' with children     -> nav section
  '- Text' without children  -> dropped (nothing to link to), reported on stderr
"""
import os
import re
import sys

SUMMARY = sys.argv[1] if len(sys.argv) > 1 else "docs/SUMMARY.md"
DOCS_DIR = os.path.dirname(os.path.abspath(SUMMARY))

HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*$")
ITEM = re.compile(r"^(\s*)(?:[-*+]|\d+\.)\s+(.*?)\s*$")
LINK = re.compile(r"^\[(.+?)\]\((.+?)\)\s*$")

missing, dropped = [], []


def parse_label(text):
    """-> (title, path|None). Strips trailing bold markers like **WIP**."""
    m = LINK.match(text)
    if m:
        return m.group(1).strip(), m.group(2).strip()
    return re.sub(r"\*\*(.*?)\*\*", r"\1", text).strip(), None


def yaml_str(s):
    return '"%s"' % s.replace('\\', '\\\\').replace('"', '\\"')


def emit(node, indent, out):
    pad = "  " * indent
    title, path, children = node["title"], node["path"], node["children"]
    if children:
        out.append("%s- %s:" % (pad, yaml_str(title)))
        if path:  # section index page
            out.append('%s  - %s' % (pad, path))
        for c in children:
            emit(c, indent + 1, out)
    elif path:
        out.append("%s- %s: %s" % (pad, yaml_str(title), path))
    else:
        dropped.append(title)


def main():
    with open(SUMMARY, encoding="utf-8") as fh:
        lines = fh.read().splitlines()

    roots, stack, section = [], [], None
    for raw in lines:
        if not raw.strip() or raw.strip() == "---":
            continue

        h = HEADING.match(raw)
        if h and not ITEM.match(raw):
            title, path = parse_label(h.group(1))
            if title.lower() == "documentation index":  # the file's own H1
                continue
            section = {"title": title, "path": path, "children": []}
            roots.append(section)
            stack = []
            continue

        it = ITEM.match(raw)
        if not it:
            continue
        depth = len(it.group(1)) // 2
        title, path = parse_label(it.group(2))
        if path and not path.startswith(("http://", "https://", "#")):
            if not os.path.exists(os.path.join(DOCS_DIR, path)):
                missing.append(path)
                continue
        node = {"title": title, "path": path, "children": []}

        del stack[depth:]
        if stack:
            stack[-1]["children"].append(node)
        elif section:
            section["children"].append(node)
        else:
            roots.append(node)
        stack.append(node)

    out = ["nav:", "  - Home: README.md"]
    for r in roots:
        if r["title"].lower() == "home" and not r["children"]:
            continue
        emit(r, 1, out)

    print("\n".join(out))
    if missing:
        sys.stderr.write("missing targets (%d): %s\n" % (len(missing), ", ".join(sorted(set(missing)))))
    if dropped:
        sys.stderr.write("dropped (no link, no children): %s\n" % ", ".join(dropped))


main()
