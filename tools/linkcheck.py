"""Link checker for a built _site tree.

Validates every href/src in every generated page:
  - baseurl-absolute targets -> must exist under the build tree
  - relative targets         -> resolved against the page's URL dir
  - anchors, mailto:, external http(s) -> skipped

Usage: python3 linkcheck.py [build-dir]   (default: _site_check)
Exit 1 if any target is missing.
"""
import re, sys, pathlib

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "_site_check")
BASE = "/docs"
missing, liquid_leak = [], []
pages = 0

def url_to_fs(urlpath):
    p = urlpath[len(BASE):] if urlpath.startswith(BASE) else urlpath
    if p.endswith("/"):
        p += "index.html"
    return root / p.lstrip("/")

for html in root.rglob("*.html"):
    pages += 1
    rel = html.relative_to(root).as_posix()
    text = html.read_text(encoding="utf-8")
    if "{{" in text and "relative_url" in text:
        for ln in re.findall(r"[^\n<>]{0,80}relative_url[^\n<>]{0,80}", text)[:2]:
            liquid_leak.append((rel, ln.strip()))
    page_dir = "/" + rel.rsplit("/", 1)[0] + "/"
    for m in re.finditer(r'(?:href|src)="([^"]+)"', text):
        raw = m.group(1)
        if raw.startswith(("#", "mailto:", "tel:", "data:")) or re.match(r"https?://", raw):
            continue
        if raw.startswith("/"):
            target, label = url_to_fs(raw), raw
        else:
            parts = (page_dir + raw).split("/")
            stack = []
            for seg in parts:
                if seg == "..":
                    if stack: stack.pop()
                elif seg not in (".", ""):
                    stack.append(seg)
            resolved = "/".join(stack)
            if resolved.endswith("/"):
                resolved += "index.html"
            target, label = root / resolved, f"{raw}  (rel from {rel})"
        if not target.exists():
            missing.append(f"{label}   <- {rel}")

print(f"{pages} html pages generated")
print(f"MISSING targets: {len(missing)}")
for m in sorted(set(missing)):
    print("  ", m)
print(f"unprocessed liquid: {len(liquid_leak)}")
for f, ln in liquid_leak[:5]:
    print(f"  {f}: {ln}")
sys.exit(1 if missing else 0)
