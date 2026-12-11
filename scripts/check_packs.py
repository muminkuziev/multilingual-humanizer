#!/usr/bin/env python3
"""Check that every language pack has the required parts. Run: python3 scripts/check_packs.py"""
import pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent / "languages"
errors = 0
packs = sorted(p for p in root.glob("*.md") if not p.name.startswith("_"))
for p in packs:
    text = p.read_text(encoding="utf-8")
    code = p.stem
    problems = []
    m = re.search(r"^code:\s*(\S+)", text, re.M)
    if not text.startswith("---") or not m:
        problems.append("missing front matter with code:")
    elif m.group(1) != code:
        problems.append(f"code '{m.group(1)}' does not match file name")
    if text.count("|---|") < 1:
        problems.append("no calque table")
    if text.count("\n> ") < 2:
        problems.append("needs at least one before/after pair")
    if "\t" in text:
        problems.append("contains tabs")
    for pr in problems:
        print(f"{p.name}: {pr}")
    errors += len(problems)
print(f"{len(packs)} packs checked, {errors} problem(s)")
sys.exit(1 if errors else 0)
