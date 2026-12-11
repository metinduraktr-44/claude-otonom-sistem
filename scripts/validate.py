#!/usr/bin/env python3
"""6 katmanin hafif hali: structural + semantic + integrity (bagimsiz calisir)."""
import argparse
import glob
import os
import re
import sys

FORBIDDEN = [r"rm\s+-rf\s+/", r"curl[^\n]*\|\s*sh", r"\beval\s*\(",
             r"base64\s+-d[^\n]*\|\s*sh", r"wget[^\n]*\|\s*sh"]
issues = []

def check(path):
    if not os.path.exists(path):
        issues.append(f"[integrity] {path}: missing path (fail-closed)")
        return
    if not os.path.isfile(path):
        return
    try:
        txt = open(path, encoding="utf-8", errors="replace").read()
    except OSError as exc:
        issues.append(f"[integrity] {path}: unreadable ({exc.__class__.__name__})")
        return
    if path.endswith("README.md"):
        return
    if ("/agents/" in path or "/commands/" in path or path.endswith("SKILL.md")):
        if not txt.lstrip().startswith("---"):
            issues.append(f"[structural] {path}: YAML frontmatter yok")
        elif "description:" not in txt.split("---",2)[1]:
            issues.append(f"[structural] {path}: description: eksik")
    # Vendored MIT katalog metni (ornek: "eval(" anlatimi) false-positive uretir.
    if "/katalog-mit/" in path.replace("\\", "/"):
        return
    for pat in FORBIDDEN:
        if re.search(pat, txt):
            issues.append(f"[semantic] {path}: tehlikeli desen /{pat}/")

def collect_files(cli_paths):
    missing = []
    files = []
    if cli_paths:
        for p in cli_paths:
            if not os.path.exists(p):
                missing.append(p)
                continue
            if os.path.isdir(p):
                files.extend(glob.glob(os.path.join(p, "**/*.md"), recursive=True))
            else:
                files.append(p)
        return files, missing
    files = glob.glob(".claude/**/*.md", recursive=True) + glob.glob("docs/*.md") + ["CLAUDE.md"]
    if not os.path.exists("CLAUDE.md"):
        missing.append("CLAUDE.md")
    return files, missing

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Structural/semantic/integrity check (fail-closed on missing paths)")
    ap.add_argument("paths", nargs="*", help="Files/dirs; if given, missing paths = KALDI")
    args = ap.parse_args(argv)
    files, missing = collect_files(args.paths)
    for p in missing:
        issues.append(f"[integrity] {p}: missing path (fail-closed)")
    for f in files:
        check(f)
    print(f"Tarandi: {len(files)} dosya missing={len(missing)}")
    if issues:
        print("DENETIM: KALDI")
        for i in issues:
            print(" -", i)
        return 1
    print("DENETIM: GECTI")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
