#!/usr/bin/env python3
"""Download free full texts listed in SOURCES.md into papers/.

For each row of the refs table:
  - arXiv column filled -> https://arxiv.org/pdf/<id>
  - else PDF column filled -> that URL
  - else skipped (no free full text known)
Existing files are not re-downloaded unless --force is given.

Usage: python3 scripts/fetch_papers.py [--force] [KEY ...]
"""
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ROOT / "SOURCES.md"
OUT = ROOT / "papers"
UA = {"User-Agent": "qm-notes-fetcher/0.1"}
ARXIV_DELAY = 3  # arXiv asks automated clients to wait between requests


def parse_refs():
    text = SOURCES.read_text(encoding="utf-8")
    block = text.split("<!-- refs:start -->")[1].split("<!-- refs:end -->")[0]
    rows = [l for l in block.strip().splitlines() if l.startswith("|")]
    header = [c.strip() for c in rows[0].strip("|").split("|")]
    refs = []
    for line in rows[2:]:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        refs.append(dict(zip(header, cells)))
    return refs


def download(url, dest):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    if not data.startswith(b"%PDF"):
        raise ValueError("response is not a PDF")
    dest.write_bytes(data)
    return len(data)


def main(argv):
    force = "--force" in argv
    only = {a for a in argv if not a.startswith("--")}
    OUT.mkdir(exist_ok=True)
    ok, skipped, failed = [], [], []
    for ref in parse_refs():
        key = ref["Key"]
        if only and key not in only:
            continue
        arxiv, pdf = ref.get("arXiv", ""), ref.get("PDF", "")
        url = f"https://arxiv.org/pdf/{arxiv}" if arxiv else pdf
        if not url:
            skipped.append(key)
            continue
        dest = OUT / f"{key}.pdf"
        if dest.exists() and not force:
            print(f"= {key}: already exists")
            ok.append(key)
            continue
        try:
            n = download(url, dest)
            print(f"+ {key}: {n // 1024} KB  <- {url}")
            ok.append(key)
        except Exception as e:
            print(f"! {key}: {e}  <- {url}")
            failed.append(key)
        if arxiv:
            time.sleep(ARXIV_DELAY)
    print(f"\nDownloaded/present: {len(ok)}  No free text: {len(skipped)}  Failed: {len(failed)}")
    if skipped:
        print("No free full text (DOI only):", ", ".join(skipped))
    if failed:
        print("FAILED:", ", ".join(failed))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
