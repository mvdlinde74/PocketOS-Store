"""Generate a read-only, offline Chronicles reader from a complete Git snapshot."""
import argparse
import base64
import hashlib
from dataclasses import dataclass
import html
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
JOURNAL = re.compile(rb"apps/([a-z0-9][a-z0-9-]{1,62}[a-z0-9])/JOURNAL\.md")
NOTICE = "> Fictional office story — not a test or release report."
HEADING = re.compile(r"(?m)^# ([^\r\n]+)\r?$")
MAX_BYTES = 32768
SPARK = (ROOT / "SPARK.txt").read_text(encoding="ascii")
CROWN_BLOCK = "```\n" + SPARK + "```\n\n"
FOUNDER_MESSAGE = (ROOT / "FOUNDER_MESSAGE.txt").read_text(encoding="utf-8")
FOUNDER_BLOCK = "---\n\n" + FOUNDER_MESSAGE + "\n---\n\n"
SPARK_HEADER = CROWN_BLOCK + FOUNDER_BLOCK



@dataclass(frozen=True)
class Chapter:
    app_id: str
    ordinal: int
    title: str
    body: str
    commit: str

    @property
    def filename(self):
        return f"{self.app_id}-{self.ordinal}.html"


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def parse_journal(raw, require_crown=False):
    if not 0 < len(raw) <= MAX_BYTES:
        raise ValueError("Missing or oversized journal")
    text = raw.decode("utf-8")
    headings = list(HEADING.finditer(text))
    if not headings:
        raise ValueError("Journal requires a level-one chapter title")
    starts = []
    for heading in headings:
        # Legacy historical chapters may have only a crown or no header.
        header_start = heading.start() - len(SPARK_HEADER)
        has_header = header_start >= 0 and text[header_start:heading.start()] == SPARK_HEADER
        if require_crown and not has_header:
            raise ValueError("Each chapter must begin with the exact SPARK.txt crown and FOUNDER_MESSAGE.txt message")
        crown_start = heading.start() - len(CROWN_BLOCK)
        has_crown = crown_start >= 0 and text[crown_start:heading.start()] == CROWN_BLOCK
        starts.append(header_start if has_header else crown_start if has_crown else heading.start())
    if starts[0] != 0:
        raise ValueError("Journal must begin with the Spark header and chapter title (legacy titles are readable)")
    result = []
    for i, heading in enumerate(headings):
        title = heading.group(1).strip()
        end = starts[i + 1] if i + 1 < len(headings) else len(text)
        prose = text[heading.end():end].strip()
        if i == 0:
            lines = prose.splitlines()
            if not lines or lines[0].strip() != NOTICE:
                raise ValueError("Journal requires fiction notice")
            prose = "\n".join(lines[1:]).strip()
        if not title or not prose:
            raise ValueError("Each chapter needs a title and story")
        result.append((title, prose))
    return result


def entries(root, commit, *paths):
    records = git(root, "ls-tree", "-r", "-z", commit, "--", *paths).split(b"\0")
    result = {}
    for record in filter(None, records):
        metadata, path = record.split(b"\t", 1)
        mode, kind, oid = metadata.split()
        if JOURNAL.fullmatch(path):
            if mode not in (b"100644", b"100755") or kind != b"blob":
                raise ValueError("Journal must be a regular Git blob")
            result[path] = oid.decode("ascii")
    return result


def collect(root, ref):
    if git(root, "rev-parse", "--is-shallow-repository").strip() != b"false":
        raise ValueError("Complete Git history required; fetch with --unshallow")
    head = git(root, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()
    current = entries(root, head, "apps")
    if not current:
        return head, []
    history = git(root, "rev-list", "--first-parent", "--reverse", head).decode().splitlines()
    states = {}
    chapters = []
    parent = None
    for commit in history:
        if parent is None:
            changed = current.keys()
        else:
            paths = git(root, "diff", "--no-ext-diff", "--no-renames", "--name-only", "-z",
                        parent, commit, "--", "apps").split(b"\0")
            changed = set(paths) & current.keys()
        parent = commit
        if not changed:
            continue
        tree = entries(root, commit, *(p.decode() for p in sorted(changed)))
        # Within a single accepted revision simultaneous chapters are tied;
        # use app ID for a stable order, not an invented separate timeline.
        for path in sorted(changed):
            app_id = JOURNAL.fullmatch(path).group(1).decode("ascii")
            if path not in tree:
                states.pop(path, None)
                chapters = [chapter for chapter in chapters if chapter.app_id != app_id]
                continue
            raw = git(root, "cat-file", "blob", tree[path])
            parsed = parse_journal(raw)
            old_raw, old_parsed = states.get(path, (b"", []))
            if old_raw and (not raw.startswith(old_raw) or parsed[:len(old_parsed)] != old_parsed):
                raise ValueError(f"{app_id}: accepted chapter rewritten at {commit[:12]}")
            for ordinal, (title, body) in enumerate(parsed[len(old_parsed):], len(old_parsed) + 1):
                chapters.append(Chapter(app_id, ordinal, title, body, commit))
            states[path] = (raw, parsed)
    if set(states) != set(current):
        raise ValueError("Incomplete journal history")
    return head, chapters


STYLE = """
:root { color-scheme: light dark; --paper:#f8f6f0; --ink:#242a30;
  --muted:#58636d; --line:#d8dfe3; --accent:#145d99; }
@media(prefers-color-scheme:dark) { :root { --paper:#151b20; --ink:#edf1f3;
  --muted:#abbac6; --line:#34434d; --accent:#91caff; } }
* { box-sizing:border-box; }
body { margin:0; background:var(--paper); color:var(--ink);
  font:17px/1.65 system-ui,sans-serif; }
main { max-width:760px; padding:clamp(20px,5vw,56px); margin:auto; }
a { color:var(--accent); text-underline-offset:.2em; }
a:focus-visible { outline:3px solid var(--accent); outline-offset:4px; }
.spark { width:max-content; max-width:100%; overflow-x:auto; margin:1rem auto;
  font:clamp(4px,.9vw,7px)/.7 monospace; color:var(--ink); white-space:pre; }
.crown { display:block; width:104px; height:104px; object-fit:contain; margin:0 auto 1rem;
  background:#fff; border-radius:12px; }
.reader-note { color:var(--muted); font-size:.9rem; }
.preview-help { padding:1rem; border:1px solid var(--line); border-radius:12px; margin:1rem 0; }
#screen { width:100% !important; max-height:none !important; }
.founder { border-block:1px solid var(--line); margin:0 auto 2rem; padding:1rem 0; text-align:center; }
.founder p { margin:.65em 0; }
article hr { border:0; border-top:1px solid var(--line); margin:2em 0; }
header { border-bottom:1px solid var(--line); padding-bottom:1.5rem; }
h1 { font:600 clamp(2rem,6vw,3.8rem)/1.12 Georgia,serif; margin:.6em 0; overflow-wrap:anywhere; }
p,li { overflow-wrap:anywhere; }
small,.meta { color:var(--muted); font-size:.85rem; }
article { font:clamp(1.13rem,2.6vw,1.3rem)/1.8 Georgia,serif; margin:2rem 0; }
article p { margin:0 0 1.4em; white-space:pre-line; }
ol { padding-left:1.5rem; }
li { padding:1rem .25rem; border-bottom:1px solid var(--line); }
li a { font:600 1.35rem/1.4 Georgia,serif; }
nav { display:flex; flex-wrap:wrap; gap:1rem; justify-content:space-between;
  padding:1.5rem 0; border-top:1px solid var(--line); }
footer { margin-top:2rem; border-top:1px solid var(--line); padding-top:1rem; }
"""


def esc(value):
    return html.escape(str(value), quote=True)


def founder_html():
    # The canonical licensed artwork is pinned byte-for-byte; never substitute
    # a generic crown icon. The original ASCII source remains available too.
    crown = (ROOT / "vendor/pocketos-crown.svg").read_bytes()
    if hashlib.sha256(crown).hexdigest() != "3f2e0e81a4b55499dcd92508669c791821bcb7fb3def4c472318f15088b641f6":
        raise ValueError("Original PocketOS crown changed")
    uri = "data:image/svg+xml;base64," + base64.b64encode(crown).decode("ascii")
    license_text = (ROOT / "vendor/pocketos-LICENSE").read_text(encoding="utf-8")
    return (f'<!-- Original PocketOS crown license:\n{license_text}\n-->'
            f'<section class="founder" aria-label="Message from Vincent Teuben">'
            f'<img class="crown" src="{uri}" alt="Vincent Teuben’s original PocketOS crown">'
            f'{prose_html(FOUNDER_MESSAGE)}</section>'
            f'<details><summary>Original ASCII Spark</summary><pre class="spark" role="img" '
            f'aria-label="Original 58 by 58 ASCII Spark">{esc(SPARK)}</pre></details>')


def story_html(journal):
    chapters = parse_journal(journal)
    return ('<section id="story"><p class="meta">The PocketOS Chronicles · Fictional office story</p>' +
            "".join(f'<h1>{esc(title)}</h1><article>{prose_html(body)}</article>' for title, body in chapters) +
            '</section>')


def story_text(journal):
    chapters = parse_journal(journal)
    return ("The PocketOS Chronicles — Fictional office story\n\n" +
            "\n\n".join(f"{title}\n\n{body}" for title, body in chapters) +
            "\n\n---\n\n" + FOUNDER_MESSAGE)


def page(title, contents, head):
    return (
        '<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; '
        'style-src \'unsafe-inline\'; img-src data:; base-uri \'none\'; form-action \'none\'">'
        f'<title>{esc(title)} · The PocketOS Chronicles</title><style>{STYLE}</style></head>'
        f'<body><main>{contents}{founder_html()}<footer><small>Fictional office serial. Source snapshot: '
        f'{esc(head[:12])}. Canon only when built from accepted official main; '
        'branch/PR snapshots are unpublished previews.</small></footer></main></body></html>\n'
    )


def prose_html(body):
    # Escape everything first; render only a tiny, inert Markdown subset.
    paragraphs = re.split(r"\n[ \t]*\n", body.replace("\r\n", "\n"))
    result = []
    for paragraph in paragraphs:
        if not paragraph.strip():
            continue
        if paragraph.strip() == "---":
            result.append("<hr>")
            continue
        safe = esc(paragraph)
        safe = re.sub(r"\*\*([^*\n]+)\*\*", r"<strong>\1</strong>", safe)
        safe = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", safe)
        result.append(f"<p>{safe}</p>")
    return "".join(result)


def write_reader(output, head, chapters):
    output.mkdir(parents=True, exist_ok=False)
    listing = []
    index = []
    for i, chapter in enumerate(chapters, 1):
        listing.append(f'<li><a href="{esc(chapter.filename)}">{esc(chapter.title)}</a>'
                       f'<div class="meta">{esc(chapter.app_id)}</div></li>')
        index.append({"number": i, "app_id": chapter.app_id, "app_chapter": chapter.ordinal,
                      "title": chapter.title, "acceptance_commit": chapter.commit,
                      "page": chapter.filename})
        previous = (f'<a rel="prev" href="{esc(chapters[i-2].filename)}">← Previous chapter</a>'
                    if i > 1 else '<a href="index.html">Contents</a>')
        following = (f'<a rel="next" href="{esc(chapters[i].filename)}">Next chapter →</a>'
                     if i < len(chapters) else '<a href="index.html">Back to contents</a>')
        body = (f'<header><a href="index.html">The PocketOS Chronicles</a>'
                f'<p class="meta">Chapter {i} · {esc(chapter.app_id)}</p>'
                f'<h1>{esc(chapter.title)}</h1></header>'
                f'<article>{prose_html(chapter.body)}</article>'
                f'<nav aria-label="Chapter navigation">{previous}{following}</nav>')
        (output / chapter.filename).write_text(page(chapter.title, body, head), encoding="utf-8")
    contents = ('<header><h1>The PocketOS Chronicles</h1>'
                '<p>Come for the apps. Stay for the story.</p></header>')
    contents += ('<h2>Chapters</h2><ol>' + "".join(listing) + "</ol>" if listing else
                 '<p>No accepted chapters in this snapshot yet. The story is waiting to begin.</p>')
    (output / "index.html").write_text(page("Contents", contents, head), encoding="utf-8")
    (output / "index.json").write_text(json.dumps({"schema": 1, "source_commit": head,
        "reading_order": "first-parent commit order; app ID for same-commit ties",
        "chapters": index}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref", default="HEAD", help="Git commit/ref to read")
    parser.add_argument("--output", type=Path, default=Path("chronicles"))
    args = parser.parse_args()
    try:
        if args.output.exists() or args.output.is_symlink():
            raise ValueError("Output directory exists; choose a fresh path")
        head, chapters = collect(ROOT, args.ref)
        write_reader(args.output, head, chapters)
        print(f"Generated {len(chapters)} chapters at {args.output / 'index.html'}")
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Chronicles build failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
