#!/usr/bin/env python3
"""Make a relative-path copy of a built site (for artifact preview hosting). Usage: preview.py <site>"""
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
site = sys.argv[1]
src = ROOT / "dist" / site
dst = ROOT / "preview" / site
if dst.exists():
    shutil.rmtree(dst)
shutil.copytree(src, dst)
for f in dst.rglob("*.html"):
    depth = len(f.relative_to(dst).parts) - 1
    prefix = "../" * depth if depth else "./"
    txt = f.read_text(encoding="utf-8")

    def fix(m):
        attr, url = m.group(1), m.group(2)
        if url.startswith("//") or url.startswith("/ar/") and False:
            return m.group(0)
        path = url[1:]
        if path == "" or path.endswith("/"):
            path += "index.html"
        return f'{attr}="{prefix}{path}'

    txt = re.sub(r'(href|src)="(/[^"]*)', fix, txt)
    # add search meta
    txt = txt.replace("</title>", f'</title>\n<meta name="claude:search" content="Preview of the {site}.com guide website built for Octonics Innovations: bilingual English and Arabic buyer guides with navigation, articles, FAQ and contact pages.">', 1)
    f.write_text(txt, encoding="utf-8")
files = sorted(p for p in dst.rglob("*") if p.is_file())
print(len(files), "files")
