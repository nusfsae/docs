"""Tree lint: the sidebar can never diverge from the file tree.

Rules enforced over the Jekyll source tree (default: docs/):
  1. Every page whose front matter declares `parent:` must sit in a
     folder whose index.md landing page carries exactly that title.
  2. Every folder that contains content pages must have an index.md
     landing page.
Pages without a `parent:` (the site home) are exempt from rule 1.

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
    rel = p.relative_to(src)
    parent = meta.get("parent")
    if not parent:
        continue  # exempt: site home / root pages
    landing = p.parent / "index.md"
    landing_title = info.get(landing, {}).get("title")
    if landing_title is None:
        errors.append(f"{rel}: parent '{parent}' but {landing.relative_to(src)} is missing")
    elif landing_title != parent:
        errors.append(f"{rel}: parent '{parent}' != folder landing title '{landing_title}'")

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
