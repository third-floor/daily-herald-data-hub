"""
Developer diary: turns content/diary/*.md into the data behind the diary page
and the "latest entries" section of the hub page.

Called by build.py on every build; can also be run on its own:

    python scripts/diary.py --content content/diary --out _site

Entry files
-----------
One Markdown file per entry in content/diary/, named YYYY-MM-DD-short-title.md.
Files starting with "_" (such as _TEMPLATE.md) are ignored. Each file starts
with a small header between two "---" lines:

    ---
    title: Moving the widgets onto hub data
    date: 2026-12-14
    tags: widgets, data pipeline
    summary: One or two sentences shown on the hub page (optional).
    ---
    The entry itself, in Markdown…

* title    required
* date     optional if the file name starts with YYYY-MM-DD
* tags     optional, comma-separated
* summary  optional; otherwise the first paragraph is used, shortened
* draft    optional; "draft: true" keeps the entry off the site

Images go in content/diary/images/ and are referenced as images/<file name>.

Output
------
<out>/data/diary.json      every entry, newest first, with its HTML
<out>/diary/images/…       copied images
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import shutil
import sys
from pathlib import Path

try:
    import markdown
except ImportError:  # the build still works; the diary is skipped with a warning
    markdown = None

DATE_IN_NAME = re.compile(r"^(\d{4}-\d{2}-\d{2})[-_ ]?(.*)$")
FRONT_MATTER = re.compile(r"^﻿?---\s*\n(.*?)\n---\s*\n?(.*)$", re.S)


def parse_front_matter(text: str) -> tuple[dict, str]:
    m = FRONT_MATTER.match(text)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        if not line.strip() or line.lstrip().startswith("#") or ":" not in line:
            continue
        key, value = line.split(":", 1)
        meta[key.strip().lower()] = value.strip().strip('"').strip("'")
    return meta, m.group(2)


def slugify(s: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s or "entry"


def plain_text(fragment: str) -> str:
    t = re.sub(r"</?(?:p|li|ul|ol|h\d|br|div|tr|td|th|pre|blockquote|table)\b[^>]*>", " ", fragment)
    t = re.sub(r"<[^>]+>", "", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def shorten(text: str, limit: int = 240) -> str:
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0].rstrip(",;:—-")
    return cut + "…"


def render(body: str) -> str:
    html_out = markdown.markdown(
        body, extensions=["extra", "sane_lists", "smarty"], output_format="html")
    # Images are written as images/<file>; the diary page lives at diary/, so
    # those paths resolve to diary/images/<file> as they are.
    # open external links in a new tab
    html_out = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener"', html_out)
    return html_out


def build_diary(content_dir="content/diary", out="_site") -> dict:
    content_dir, out = Path(content_dir), Path(out)
    entries, problems = [], []
    if markdown is None:
        print("! diary skipped: the 'markdown' package is not installed (pip install markdown)")
    elif content_dir.exists():
        for path in sorted(content_dir.glob("*.md")):
            if path.name.startswith("_"):
                continue
            try:
                meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
                if meta.get("draft", "").lower() in ("true", "yes", "1"):
                    continue
                m = DATE_IN_NAME.match(path.stem)
                date_s = meta.get("date") or (m.group(1) if m else "")
                date = dt.date.fromisoformat(date_s)
                title = meta.get("title") or (m.group(2).replace("-", " ").strip().capitalize() if m else path.stem)
                body_html = render(body)
                text = plain_text(body_html)
                first_para = re.search(r"<p>(.*?)</p>", body_html, re.S)
                summary = meta.get("summary") or shorten(plain_text(first_para.group(1)) if first_para else text)
                words = len(text.split())
                entries.append({
                    "id": f"{date.isoformat()}-{slugify(title)}",
                    "file": path.name,
                    "title": title,
                    "date": date.isoformat(),
                    "tags": [t.strip() for t in meta.get("tags", "").split(",") if t.strip()],
                    "summary": summary,
                    "words": words,
                    "minutes": max(1, round(words / 220)),
                    "html": body_html,
                })
            except Exception as err:  # one bad file never breaks the site
                problems.append(f"{path.name}: {err}")

    entries.sort(key=lambda e: (e["date"], e["file"]), reverse=True)
    seen = {}
    for e in entries:                       # make ids unique if two entries share a title and date
        n = seen.get(e["id"], 0)
        seen[e["id"]] = n + 1
        if n:
            e["id"] += f"-{n + 1}"

    data_dir = out / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    payload = {"generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
               "count": len(entries), "entries": entries}
    (data_dir / "diary.json").write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")

    images = content_dir / "images"
    if images.exists():
        dest = out / "diary" / "images"
        if dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(images, dest)

    print(f"Diary: {len(entries)} entr{'y' if len(entries) == 1 else 'ies'}"
          + (f", newest {entries[0]['date']}" if entries else ""))
    for p in problems:
        print(f"  ! skipped {p}")
    return payload


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--content", default="content/diary")
    ap.add_argument("--out", default="_site")
    a = ap.parse_args(argv)
    build_diary(a.content, a.out)


if __name__ == "__main__":
    sys.exit(main())
