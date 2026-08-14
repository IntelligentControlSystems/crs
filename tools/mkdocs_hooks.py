"""MkDocs build hooks for the CRS documentation.

The pages were exported from a GitLab wiki and carry three habits that MkDocs
does not understand on its own. All three are repaired here at build time, so
the Markdown sources stay readable (and still render on GitLab/GitHub) instead
of being rewritten in place.

1. Math delimiters. GitLab writes inline math as ``$`x`$`` and display math as
   a ```` ```math ```` fence; pymdownx.arithmatex expects ``$...$`` / ``$$...$$``.

2. Collapsible sections. ``<details><summary>`` blocks written by hand contain
   Markdown, which is passed through verbatim unless the tag opts in with
   ``markdown="1"`` (needs the md_in_html extension).

3. Links and images inside raw HTML. MkDocs rewrites relative paths in Markdown
   links to match the built URL layout, but leaves raw HTML untouched — so
   ``<img src="../img/cars/buggy.png">`` on a page served at
   ``/crs-for-cars/Car-Manual/`` points one directory too high. The same applies
   to wiki-era link text with spaces (``./PID controller``), which named a wiki
   page rather than a file. `fix_links` re-points anything that does not already
   resolve, and reports whatever is left over as genuinely dead.
"""
import logging
import posixpath
import re
import urllib.parse

log = logging.getLogger("mkdocs.hooks.crs")

# --- 1. math -----------------------------------------------------------------

MATH_INLINE = re.compile(r"\$`(.+?)`\$", re.DOTALL)
# GitLab authors write the sentence punctuation (or a hard-break backslash)
# straight after the closing delimiter. A $$ block cannot carry it and would
# stop being recognised as a delimiter, so it is dropped.
MATH_DANGLING = re.compile(r"^([ \t]*\$\$)[ \t]*(?:\\|[.,;:])[ \t]*$", re.MULTILINE)
MATH_BLOCK = re.compile(r"^[ \t]*```math[ \t]*\n(.*?)^[ \t]*```[ \t]*$", re.DOTALL | re.MULTILINE)

# --- 2. collapsible sections -------------------------------------------------

DETAILS = re.compile(r"<details(?![^>]*\bmarkdown=)([^>]*)>", re.IGNORECASE)
SUMMARY = re.compile(r"(<summary(?![^>]*\bmarkdown=)[^>]*>)", re.IGNORECASE)

# --- 3. links and images in raw HTML ----------------------------------------

FENCE = re.compile(r"^\s*(```|~~~)")
MATH_DELIM = re.compile(r"^\s*\$\$\s*$")
# GitLab ends a line with a backslash to force a line break; Python-Markdown
# wants two trailing spaces and otherwise prints the backslash. Only applied
# outside code fences, where a trailing backslash is a shell continuation.
HARD_BREAK = re.compile(r"(?<!\\)\\$")
LIST_ITEM = re.compile(r"^(\s*)(?:[-*+]|\d{1,9}[.)])\s+\S")
# GitLab accepts ```code``` as an inline span; Python-Markdown only knows `code`.
INLINE_FENCE = re.compile(r"(?<!`)```([^`\n]+)```(?!`)")
TABLE_ROW = re.compile(r"^\s*\|")
TABLE_RULE = re.compile(r"^\s*\|?[\s:|-]*-[\s:|-]*\|?\s*$")

# --- 4. links and images in raw HTML ----------------------------------------

ATTR = re.compile(r"""\b(src|href)=(["'])(.*?)\2""", re.IGNORECASE)
ANCHOR = re.compile(r"""<a\b[^>]*?href=(["'])(.*?)\1[^>]*>(.*?)</a>""", re.IGNORECASE | re.DOTALL)
SKIP = ("http://", "https://", "mailto:", "tel:", "data:", "//", "#")

# Some wiki pages linked to pages that never made it into the export (per-car
# parameter pages, `wip/dead-link` placeholders, the internal ETH network page).
# True renders those as plain text instead of links that 404; set False to keep
# them clickable — on_post_build lists them either way.
UNWRAP_DEAD_LINKS = True

_dead = []


def _display(body):
    r"""Wrap a display body in an environment when it uses \\ row breaks.

    GitLab renders math with KaTeX, which breaks rows on \\ anywhere. MathJax
    only does so inside an environment, and otherwise runs every row together
    on one overflowing line."""
    body = body.strip()
    body = re.sub(r"\\\\\s*$", "", body).rstrip()
    if "\\\\" in body and "\\begin{" not in body:
        body = "\\begin{gathered}\n%s\n\\end{gathered}" % body
    return "$$\n%s\n$$" % body


def _math_inline(match):
    raw = match.group(1)
    # GitLab also allows the inline form around an equation set off on its own
    # lines; that reads as display math, not a formula inside a sentence.
    return _display(raw) if "\n" in raw else "$%s$" % raw.strip()


def _normalize_list_indent(markdown):
    """GitLab (CommonMark) lets a list item's follow-on blocks line up with the
    item text — three spaces under ``3. ``. Python-Markdown wants a multiple of
    four, and otherwise ends the list and dumps the rest as a paragraph, which
    is what broke the numbered install/calibration guides. Round continuation
    indents up to the next multiple of four, shifting fenced blocks as a unit so
    their contents keep the same offset from the opening fence."""
    out, in_list, fenced, delta = [], False, False, 0
    for line in markdown.split("\n"):
        if fenced:
            out.append(" " * delta + line if line.strip() else line)
            if FENCE.match(line):
                fenced, delta = False, 0
            continue
        if not line.strip():
            out.append(line)
            continue

        indent = len(line) - len(line.lstrip())
        if LIST_ITEM.match(line):
            in_list = True
        elif indent == 0:
            in_list = False
        target = -(-indent // 4) * 4 if in_list and indent else indent

        delta = target - indent
        out.append(" " * delta + line if delta > 0 else line)
        if FENCE.match(line):
            fenced = True
        else:
            delta = 0
    return "\n".join(out)


def _space_blocks(markdown):
    """GitLab starts a table, list, code fence or $$ display-math block
    straight after a paragraph line; Python-Markdown needs a blank line first,
    or the block renders as literal text (tables, fences, math) or gets
    swallowed into the paragraph (lists). Blank lines are inserted only where
    the following block is no more indented than the paragraph above it, so
    genuine list continuations and indented code blocks are left alone."""
    lines = markdown.split("\n")
    out, fenced, in_math, in_list = [], False, False, False
    for i, line in enumerate(lines):
        prev = out[-1] if out else ""
        item = LIST_ITEM.match(line)
        indent = len(line) - len(line.lstrip())
        prev_indent = len(prev) - len(prev.lstrip())
        # A block indented further than the paragraph above it is a list-item
        # continuation and already renders correctly; leave those untouched.
        detached = prev.strip() and indent <= prev_indent

        if not fenced and MATH_DELIM.match(line):
            # $$ has to open and close a block of its own for arithmatex to
            # see it, so both delimiters need a blank line against prose.
            if not in_math and detached:
                out.append("")
            in_math = not in_math
            out.append(line)
            continue
        if in_math:
            out.append(line)
            continue
        if prev.strip() and MATH_DELIM.match(prev) and line.strip():
            out.append("")  # prose butted against the closing $$
            prev = ""

        if FENCE.match(line):
            if not fenced and detached:
                out.append("")
            fenced = not fenced
        elif fenced:
            pass
        elif INLINE_FENCE.search(line):
            line = INLINE_FENCE.sub(r"`\1`", line)
        elif (
            TABLE_ROW.match(line)
            and i + 1 < len(lines)
            and TABLE_RULE.match(lines[i + 1])
            and prev.strip()
            and not TABLE_ROW.match(prev)
        ):
            out.append("")
        elif item and prev.strip() and (FENCE.match(prev) or (detached and not in_list)):
            # a new item after a code block also needs the blank line
            out.append("")

        if not fenced:
            line = HARD_BREAK.sub("  ", line)
            if item:
                in_list = True
            elif line.strip() and (indent == 0 or not prev.strip()):
                in_list = False  # a new block starts here, list (if any) ended
        out.append(line)
    return "\n".join(out)


def on_page_markdown(markdown, page, config, files, **kwargs):
    markdown = MATH_BLOCK.sub(lambda m: _display(m.group(1)), markdown)
    markdown = MATH_INLINE.sub(_math_inline, markdown)
    markdown = MATH_DANGLING.sub(r"\1", markdown)
    markdown = DETAILS.sub(r'<details markdown="1"\1>', markdown)
    markdown = SUMMARY.sub(r'\1', markdown)
    markdown = _normalize_list_indent(markdown)
    markdown = _space_blocks(markdown)
    return markdown


# Wiki page titles that the export renamed to something a slug rule cannot guess.
ALIASES = {
    "wheel encoder sensor model": "Wheel-Encoders.md",
}


def _candidates(ref):
    """Plausible source paths for a wiki-era reference."""
    ref = urllib.parse.unquote(ref).split("#")[0].split("?")[0]
    if not ref:
        return []
    alias = ALIASES.get(ref.lstrip("./").lower())
    out = [alias] if alias else []
    out.append(ref)
    if not ref.endswith(".md"):
        out.append(ref + ".md")
        # wiki page titles used spaces where the exported file uses dashes
        out.append(ref.replace(" ", "-") + ".md")
    out.append(ref.replace(" ", "-"))
    return out


def on_page_content(html, page, config, files, **kwargs):
    known = {urllib.parse.unquote(f.url).rstrip("/") for f in files}
    by_src = {f.src_uri: f for f in files}
    page_dir = posixpath.dirname(page.file.src_uri)
    page_url = page.url or "."

    def repair(match):
        attr, quote, ref = match.groups()
        if not ref or ref.startswith(SKIP):
            return match.group(0)

        # Already correct relative to where this page is served?
        target = posixpath.normpath(posixpath.join(page_url, urllib.parse.unquote(ref)))
        if target.split("#")[0].rstrip("/") in known:
            return match.group(0)

        if ref.startswith("/"):
            # Site-absolute: either it names a real page or it is a leftover
            # wiki path (e.g. /internal/...) that cannot be repaired.
            if urllib.parse.unquote(ref).split("#")[0].strip("/") not in known:
                _dead.append((page.file.src_uri, ref))
                dead_here.add(ref)
            return match.group(0)

        for cand in _candidates(ref):
            src = posixpath.normpath(posixpath.join(page_dir, cand))
            hit = by_src.get(src)
            if hit is None:
                continue
            fixed = posixpath.relpath(hit.url, page_url)
            if hit.url.endswith("/"):
                fixed += "/"
            frag = ref.split("#", 1)
            if len(frag) == 2:
                fixed += "#" + frag[1]
            log.info("%s: %s=%r -> %r", page.file.src_uri, attr, ref, fixed)
            return "%s=%s%s%s" % (attr, quote, urllib.parse.quote(fixed, safe="/#.-_~"), quote)

        _dead.append((page.file.src_uri, ref))
        dead_here.add(ref)
        return match.group(0)

    dead_here = set()
    html = ATTR.sub(repair, html)

    if UNWRAP_DEAD_LINKS and dead_here:
        def unwrap(match):
            if match.group(2) not in dead_here:
                return match.group(0)
            return '<span class="dead-link" title="This page was never part of the wiki export">%s</span>' % match.group(3)

        html = ANCHOR.sub(unwrap, html)
    return html


def on_post_build(config, **kwargs):
    if not _dead:
        return
    log.warning(
        "%d reference(s) could not be resolved to a page or asset (dead in the "
        "exported wiki):\n%s",
        len(_dead),
        "\n".join("    %-52s %s" % (src, ref) for src, ref in sorted(set(_dead))),
    )
    _dead.clear()
