"""Tree lint: the sidebar can never diverge from the file tree.

Rules enforced over the Jekyll source tree (default: docs/):
  1. Content pages (non-index.md): `parent:` must equal the title of
     their own folder's index.md landing page.
  2. Landing pages (index.md): `parent:` must equal the title of the
     PARENT folder's landing page — that is how the tree nests.
     (A top-level shelf landing has no `parent:`.)
  3. Every folder containing content pages must have an index.md
     landing page.
Pages without a `parent:` (the site home, root shelves) are exempt
from rules 1-2.

Usage: python3 tree_lint.py [source-dir]
"""
import re, sys, pathlib

src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "docs")
FM = re.compile(r"^---\n(.*?)\n---", re.S)
KEY = re.compile(r'^(title|parent):\s*"?(.*?)"?\s*$', re.M)

def fm(text):
    m = FM.match(text)
    if not m:
        return {}
    return {k: v for k, v in KEY.findall(m.group(1))}

mds = [p for p in src.rglob("*.md") if ".jekyll-cache" not in p.parts]
info = {p: fm(p.read_text(encoding="utf-8")) for p in mds}

errors = []
for p, meta in info.items():
    parent = meta.get("parent")
    if not parent:
        continue  # exempt: home page, root shelf landings
    rel = p.relative_to(src)
    if p.name == "index.md":
        # landing: parent refers to the enclosing folder's landing
        enclosing = p.parent.parent / "index.md"
        title = info.get(enclosing, {}).get("title")
        where = str(enclosing.relative_to(src))
        if title is None:
            errors.append(f"{rel}: parent '{parent}' but enclosing landing {where} is missing")
        elif title != parent:
            errors.append(f"{rel}: parent '{parent}' != enclosing landing title '{title}'")
    else:
        landing = p.parent / "index.md"
        title = info.get(landing, {}).get("title")
        where = str(landing.relative_to(src))
        if title is None:
            errors.append(f"{rel}: parent '{parent}' but {where} is missing")
        elif title != parent:
            errors.append(f"{rel}: parent '{parent}' != folder landing title '{title}'")

folders = {p.parent for p in mds}
for d in sorted(folders):
    kids = [x for x in mds if x.parent == d and x.name != "index.md"]
    if kids and not (d / "index.md").exists():
        errors.append(f"{d.relative_to(src)}/: content pages but no index.md landing")

if errors:
    print("TREE LINT FAILED:")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print(f"tree lint OK ({len(mds)} markdown pages)")
