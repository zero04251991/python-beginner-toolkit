#!/usr/bin/env python3
"""Batch file renamer — with a safety-first dry run.

Renames every file in a folder using simple rules: add a prefix or
suffix, replace a piece of text, or add sequence numbers. By default
it only PRINTS the plan and changes nothing; pass --apply to really
rename. If a target name already exists, that file is skipped and
reported — nothing is ever overwritten.

Examples
--------
    python3 rename_files.py ./photos --prefix "2026-trip-"
    python3 rename_files.py ./photos --replace "IMG:photo" --number --apply
    python3 rename_files.py ./docs --suffix "-v2"

教學重點 (what this teaches)
----------------------------
* pathlib.Path：點樣列出資料夾入面嘅檔案
* 字串處理：replace、f-string 格式化（編號補零）
* 「先計劃、後執行」嘅安全設計：plan_renames() 係純函數，唔掂磁碟，
  所以可以放心寫測試；真正改名嗰步分開處理。

Part of Python Beginner Toolkit by TheSeedWorks. MIT License.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def plan_renames(folder: Path, prefix: str = "", suffix: str = "",
                 replace: tuple[str, str] | None = None,
                 number: bool = False, start: int = 1, width: int = 3) -> list[tuple[Path, Path]]:
    """Build the rename plan WITHOUT touching the disk.

    Returns a list of (old_path, new_path). Files whose name would not
    change are left out.
    """
    files = sorted(p for p in folder.iterdir() if p.is_file())
    plan: list[tuple[Path, Path]] = []
    counter = start
    for path in files:
        stem = path.stem
        if replace:
            stem = stem.replace(replace[0], replace[1])
        if number:
            stem = f"{counter:0{width}d}_{stem}"
            counter += 1
        new_name = f"{prefix}{stem}{suffix}{path.suffix}"
        if new_name != path.name:
            plan.append((path, path.with_name(new_name)))
    return plan


def apply_plan(plan: list[tuple[Path, Path]]) -> tuple[int, list[str]]:
    """Execute a plan. Returns (renamed_count, problems)."""
    done = 0
    problems: list[str] = []
    for old, new in plan:
        if new.exists():
            problems.append(f"SKIP (target exists): {old.name} -> {new.name}")
            continue
        old.rename(new)
        done += 1
    return done, problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Batch-rename files (dry run unless --apply).")
    parser.add_argument("folder", help="folder whose files will be renamed")
    parser.add_argument("--prefix", default="", help="text to add at the start of each name")
    parser.add_argument("--suffix", default="", help="text to add before the extension")
    parser.add_argument("--replace", default=None, metavar="OLD:NEW",
                        help="replace text in names, written as OLD:NEW")
    parser.add_argument("--number", action="store_true", help="add sequence numbers 001_, 002_, ...")
    parser.add_argument("--apply", action="store_true", help="really rename (default: dry run only)")
    args = parser.parse_args(argv)

    folder = Path(args.folder)
    if not folder.is_dir():
        print(f"error: not a folder: {folder}", file=sys.stderr)
        return 2

    replace = None
    if args.replace:
        if ":" not in args.replace:
            print("error: --replace must look like OLD:NEW", file=sys.stderr)
            return 2
        old_text, new_text = args.replace.split(":", 1)
        replace = (old_text, new_text)

    plan = plan_renames(folder, prefix=args.prefix, suffix=args.suffix,
                         replace=replace, number=args.number)
    if not plan:
        print("Nothing to rename — every name already matches the rules.")
        return 0

    print(f"{'APPLYING' if args.apply else 'DRY RUN (nothing will change)'} — {len(plan)} file(s):")
    for old, new in plan:
        print(f"  {old.name}  ->  {new.name}")

    if not args.apply:
        print("\nThis was a dry run. Re-run with --apply to actually rename.")
        return 0

    done, problems = apply_plan(plan)
    for problem in problems:
        print(problem)
    print(f"Renamed: {done}, skipped: {len(problems)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
