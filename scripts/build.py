#!/usr/bin/env python3
"""
Build the site: docs/**/*.md -> src/**/index.html
Usage: uv run python scripts/build.py

Pages are plain Markdown, plus three things this site needs:

  A claim with a source.[^1]          the note is set beside the paragraph
  [^1]: [Paper](https://example.com)

  ## Project name
  ^ 2025 to now                       a line starting with ^ goes in the margin
  ^ !figure thumbs/truebench          a picture of the project, with a caption
                                      after the name if it needs one

  !figure truebench-categories        docs/figures/truebench-categories.html, then
  What the figure shows.[^2]          its caption, which can have a source too
"""

import re
import shutil
import sys
import xml.etree.ElementTree as etree
from html import unescape
from pathlib import Path

import frontmatter
from jinja2 import Environment, FileSystemLoader
from markdown import Markdown
from markdown.extensions import Extension
from markdown.inlinepatterns import InlineProcessor
from markdown.preprocessors import Preprocessor
from markdown.treeprocessors import Treeprocessor

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
FIGURES = DOCS / "figures"
OUT = ROOT / "src"
SITE_URL = "https://jiwonix.github.io/"
NOT_FOUND = Path("404")  # docs/404.md

HEADINGS = {"h1", "h2", "h3"}
REF = re.compile(r"\[\^([\w-]+)\]")
FIGURE = re.compile(r"!figure ([\w/-]+)\s*(.*)", re.S)


# ── Notes in the margin ──────────────────────────────────

class NoteDefinitions(Preprocessor):
    """Take `[^id]: text` lines out of the page and keep them for later."""

    def run(self, lines):
        self.md.notes, self.md.note_order, kept = {}, [], []
        for line in lines:
            m = re.match(r"\[\^([\w-]+)\]:\s+(.+)", line)
            if m:
                self.md.notes[m[1]] = m[2]
            else:
                kept.append(line)
        return kept


class NoteReference(InlineProcessor):
    def handleMatch(self, m, data):
        number = str(self.md.note_order.index(m[1]) + 1)
        sup = etree.Element("sup")
        link = etree.SubElement(sup, "a", {"href": f"#note-{number}", "aria-label": f"Note {number}"})
        link.text = number
        return sup, m.start(0), m.end(0)


class Lines(Treeprocessor):
    """Group the page into lines: text on the left, its notes on the right."""

    def drawing(self, name):
        """The HTML of one figure, kept out of Markdown's way until the end."""
        path = FIGURES / f"{name}.html"
        if not path.is_file():
            sys.exit(f"There is no figure at {path.relative_to(ROOT)}")
        return self.md.htmlStash.store(path.read_text(encoding="utf-8").strip())

    def figure(self, name, caption):
        figure = etree.Element("figure")
        if caption:
            etree.SubElement(figure, "figcaption").text = caption
        etree.SubElement(figure, "div", {"class": "drawing"}).text = self.drawing(name)
        return figure

    def thumb(self, name, caption):
        figure = etree.Element("figure", {"class": "thumb"})
        etree.SubElement(figure, "div", {"class": "plate"}).text = self.drawing(name)
        if caption:
            etree.SubElement(figure, "figcaption").text = caption
        return figure

    def run(self, root):
        blocks = list(root)
        for block in blocks:
            root.remove(block)

        text = notes = None
        joined = False
        previous = None
        for block in blocks:
            if block.tag == "p" and (block.text or "").startswith("^ "):
                for part in re.split(r"\n?\^ ", block.text)[1:]:
                    if m := FIGURE.fullmatch(part):
                        thumbs = line.find("div[@class='thumbs']")
                        if thumbs is None:
                            thumbs = etree.Element("div", {"class": "thumbs"})
                            line.insert(1, thumbs)  # read before the notes, as on screen
                        thumbs.append(self.thumb(m[1], m[2]))
                    else:
                        etree.SubElement(notes, "p").text = part
                continue
            if block.tag == "p" and (m := FIGURE.fullmatch(block.text or "")):
                block = self.figure(m[1], m[2])

            if not joined or block.tag in HEADINGS:
                kind = {"h2": " part", "h3": " item"}.get(block.tag, "")
                if previous == "h1" and block.tag not in HEADINGS:
                    kind = " first"
                line = etree.SubElement(root, "div", {"class": "line" + kind})
                text = etree.SubElement(line, "div")
                notes = etree.SubElement(line, "div", {"class": "notes"})
            text.append(block)
            # A section heading shares its line with the paragraph below it,
            # and on the timeline with its whole section.
            joined = block.tag in {"h2", "h3"} or (self.md.timeline and block.tag != "h1")
            previous = block.tag

            for name in REF.findall("".join(block.itertext())):
                if name not in self.md.notes:
                    sys.exit(f"Note [^{name}] has no text")
                if name in self.md.note_order:
                    continue
                self.md.note_order.append(name)
                number = str(len(self.md.note_order))
                note = etree.SubElement(notes, "p", {"id": f"note-{number}"})
                label = etree.SubElement(note, "b")
                label.text = number
                label.tail = " " + self.md.notes[name]

        for name in self.md.notes:
            if name not in self.md.note_order:
                sys.exit(f"Note [^{name}] is never used")


class MarginNotes(Extension):
    def extendMarkdown(self, md):
        md.preprocessors.register(NoteDefinitions(md), "note-definitions", 15)
        md.inlinePatterns.register(NoteReference(REF.pattern, md), "note-reference", 175)
        md.treeprocessors.register(Lines(md), "lines", 30)  # before links and bold are parsed


# ── Pages ────────────────────────────────────────────────

# Left at the old address of a page that has `moved_from: projects/old-name`
MOVED = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>{title}</title>
  <meta name="robots" content="noindex">
  <meta http-equiv="refresh" content="0; url={link}">
  <link rel="canonical" href="{url}">
</head>
<body><p>This page is now <a href="{link}">{title}</a>.</p></body>
</html>
"""


def output_path(source: Path) -> Path:
    """docs/projects/truebench.md -> projects/truebench/index.html"""
    page = source.relative_to(DOCS).with_suffix("")
    if page == NOT_FOUND:
        return Path("404.html")  # GitHub Pages shows this file at every address that has no page
    return (page.parent if page.name == "index" else page) / "index.html"


def fix_links(html: str, source: Path, root: str) -> str:
    """Point links between .md files, and links to assets, at the built site."""

    def fix(m):
        attribute, target = m[1], m[2]
        if re.match(r"[a-z]+:|#|/", target):
            return m[0]
        target, _, anchor = target.partition("#")
        # Figures are shared between folders, so their pictures are named from docs/.
        start = DOCS if target.startswith("assets/") else source.parent
        path = (start / unescape(target)).resolve()
        if not path.is_file():
            sys.exit(f"{source.relative_to(ROOT)} links to {target}, which does not exist")
        page = output_path(path) if path.suffix == ".md" else path.relative_to(DOCS)
        return f'{attribute}="{root}{page.as_posix()}{"#" + anchor if anchor else ""}"'

    return re.sub(r'\b(href|src)="([^"]+)"', fix, html)


def typography(html: str) -> str:
    """Real apostrophes and quotation marks, outside tags and code."""
    parts = re.split(r"(<(?:code|script|pre)\b.*?</(?:code|script|pre)>|<[^>]+>)", html, flags=re.S)
    for i in range(0, len(parts), 2):
        text = parts[i].replace("&quot;", '"')
        text = re.sub(r"(?<=\w)'|'(?=\d\ds)", "\u2019", text)
        text = re.sub(r'(^|[\s(])"', "\\1\u201c", text)
        text = text.replace("e-commerce", "e-\u2060commerce")  # never break the line after "e-"
        parts[i] = text.replace('"', "\u201d")
    return "".join(parts)


def build():
    md = Markdown(extensions=["tables", "attr_list", "sane_lists", "md_in_html", MarginNotes()], output_format="html")
    template = Environment(loader=FileSystemLoader(ROOT / "scripts/templates"), autoescape=False).get_template("base.html.jinja")

    # Build every page first, so a mistake stops here and leaves the site alone.
    pages = {}
    for source in sorted(DOCS.rglob("*.md")):
        page = frontmatter.load(source)
        out = output_path(source)
        missing = out.name == "404.html"
        # The 404 page can turn up at any depth, so its links start from the top of the site.
        root = "/" if missing else "../" * (len(out.parts) - 1)
        md.reset()
        md.timeline = page.get("layout") == "timeline"
        content = typography(fix_links(md.convert(page.content), source, root))
        pages[out] = template.render(
            content=content,
            root=root,
            section="404" if missing else out.parts[0] if len(out.parts) > 1 else "",
            title=page["title"],
            description=page["description"],
            layout=page.get("layout", ""),
            url=SITE_URL + out.as_posix().removesuffix("index.html"),
        )
        if old := page.get("moved_from"):
            link = "../" * len(Path(old).parts) + out.as_posix()
            url = SITE_URL + out.as_posix().removesuffix("index.html")
            pages[Path(old) / "index.html"] = MOVED.format(title=page["title"], link=link, url=url)

    for old in OUT.rglob("*.html"):
        if old.relative_to(OUT) not in pages:
            old.unlink()
            if not any(old.parent.iterdir()):
                old.parent.rmdir()
    for out, html in pages.items():
        (OUT / out).parent.mkdir(parents=True, exist_ok=True)
        (OUT / out).write_text(html, encoding="utf-8")
    shutil.rmtree(OUT / "assets", ignore_errors=True)
    shutil.copytree(DOCS / "assets", OUT / "assets")
    print(f"Built {len(pages)} pages in {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    build()
