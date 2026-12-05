#!/usr/bin/env python3
"""北海工作室 site checks. Run before pushing: python3 scripts/check.py
In CI the workflow also passes --base <sha> so a changed shared script must get a new ?v= number.
Each check replaces a rule that used to be written in README; if a check fails, fix the site, not the check."""
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHARED = ["aa.js", "view.js", "nav.js", "wheel.js", "wtblink.js"]
NO_CARDS = {"404.html"}  # pages with no card images: aa.js not required
errors = []


def err(msg):
    errors.append(msg)


def html_pages(root=ROOT):
    out = []
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if not x.startswith(".") and x not in ("aa", "cards", "img", "shots", "scripts")]
        for f in files:
            if f.endswith(".html"):
                out.append(os.path.relpath(os.path.join(d, f), root))
    return sorted(out)


def read(rel, root=ROOT):
    with open(os.path.join(root, rel), encoding="utf-8") as fh:
        return fh.read()


def script_versions(text):
    """{script name: version or None} for shared scripts loaded by a page."""
    found = {}
    for m in re.finditer(r'<script[^>]*\ssrc="([^"]+)"', text):
        src = m.group(1)
        name = src.split("?")[0].rsplit("/", 1)[-1]
        if name in SHARED:
            v = re.search(r"\?v=(\d+)", src)
            found[name] = v.group(1) if v else None
    return found


pages = html_pages()
versions = {}  # script -> {version: [pages]}

# 1. Shared scripts always carry ?v=, and every page uses the same number (else some pages serve a stale cached copy).
for p in pages:
    text = read(p)
    for name, v in script_versions(text).items():
        if v is None:
            err(f"{p}: loads {name} without ?v=N")
        versions.setdefault(name, {}).setdefault(v, []).append(p)
    # 2. Every page with card images loads aa.js.
    if p not in NO_CARDS and re.search(r'<img[^>]+src="[^"]*cards/', text) and "aa.js" not in script_versions(text):
        err(f"{p}: shows card images but does not load aa.js")
    # 3. Pages whose cards carry effect text (.desc) load view.js, so phones can fold the text.
    if 'class="desc"' in text and "view.js" not in script_versions(text):
        err(f'{p}: has card effect text (class="desc") but does not load view.js')
    # 4. Local files a page points to exist (images, scripts, internal links).
    base = os.path.dirname(p)
    for m in re.finditer(r'(?:src|href)="([^"#?]+)', text):
        ref = m.group(1)
        if re.match(r"^(https?:|mailto:|data:|//|javascript:)", ref) or ref.startswith("/") or re.search(r"[\s'+$]", ref):
            continue
        target = os.path.normpath(os.path.join(ROOT, base, ref))
        if ref.endswith("/"):
            target = os.path.join(target, "index.html")
        if not os.path.exists(target):
            err(f"{p}: missing local file {ref}")

for name, by_v in versions.items():
    clean = {v: ps for v, ps in by_v.items() if v is not None}
    if len(clean) > 1:
        detail = "; ".join(f"v={v} on {len(ps)} page(s), e.g. {ps[0]}" for v, ps in sorted(clean.items()))
        err(f"{name}: pages disagree on the version number ({detail})")

# 5. The AA list in aa.js and the files in aa/ match, both ways.
aa_src = read("aa.js")
m = re.search(r'var AA = "([^"]*)"', aa_src)
listed = set(m.group(1).split()) if m else set()
files = {f[:-4] for f in os.listdir(os.path.join(ROOT, "aa")) if f.endswith(".jpg")}
for x in sorted(listed - files):
    err(f"aa.js lists {x} but aa/{x}.jpg does not exist")
for x in sorted(files - listed):
    err(f"aa/{x}.jpg exists but is not in the aa.js list, so it is never shown")

# 6. Every ITEMS entry on the home page has a section and a real date, and its links resolve.
home = read("index.html")
items = re.search(r"const ITEMS = \[(.*?)\n\];", home, re.S)
linked = set()
if not items:
    err("index.html: ITEMS array not found")
else:
    for entry in re.findall(r'\{sec:".*?(?=\n  \{sec:|\Z)', items.group(1), re.S):
        code = re.search(r'code:"([^"]*)"', entry)
        label = code.group(1) if code else entry[:40]
        if not re.search(r'date:"\d{4}-\d{2}-\d{2}"', entry):
            err(f"ITEMS {label}: missing date YYYY-MM-DD")
        for url in re.findall(r'url:"([^"]+)"', entry):
            if url.startswith("http"):
                continue
            linked.add(os.path.normpath(url))
            if not os.path.exists(os.path.join(ROOT, url)):
                err(f"ITEMS {label}: link {url} does not exist")

# 7. Every page is reachable: linked from ITEMS on the home page, and listed in the README table.
readme = read("README.md")
for p in pages:
    if p.count(os.sep) < 1 or p in ("404.html", "index.html"):
        continue
    folder = os.path.dirname(p) + "/"
    if os.path.normpath(p) not in linked and not p.startswith("about/"):
        err(f"{p}: not linked from ITEMS on the home page")
    if folder not in readme:
        err(f"{p}: not in the README page table")

# 8. With --base, a shared script that changed must get a new ?v= number (else browsers keep the old copy).
if "--base" in sys.argv:
    base = sys.argv[sys.argv.index("--base") + 1]
    changed = subprocess.run(["git", "diff", "--name-only", base, "HEAD"], cwd=ROOT,
                             capture_output=True, text=True).stdout.split()
    for name in SHARED:
        if name not in changed or name not in versions:
            continue
        old = subprocess.run(["git", "show", f"{base}:index.html"], cwd=ROOT, capture_output=True, text=True).stdout
        old_pages = [x for x in pages if subprocess.run(["git", "cat-file", "-e", f"{base}:{x}"], cwd=ROOT).returncode == 0]
        old_v = set()
        for x in old_pages:
            t = subprocess.run(["git", "show", f"{base}:{x}"], cwd=ROOT, capture_output=True, text=True).stdout
            v = script_versions(t).get(name)
            if v:
                old_v.add(v)
        new_v = {v for v in versions[name] if v}
        if new_v & old_v:
            err(f"{name} changed but its ?v= number did not (still {sorted(new_v & old_v)})")

if errors:
    print(f"{len(errors)} problem(s):")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print(f"OK: {len(pages)} pages checked")
