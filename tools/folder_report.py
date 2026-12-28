#!/usr/bin/env python3
"""Folder report — see what is inside a folder at a glance.

Walks a folder (including subfolders) and reports: total files and
size, a breakdown by file extension, and the largest files. Strictly
read-only — it never changes anything.

Example
-------
    python3 folder_report.py ~/Downloads

教學重點 (what this teaches)
----------------------------
* Path.rglob：遞迴掃描成個資料夾
* dict 做分類統計；點樣將 bytes 換算做 KB/MB 俾人睇
* 「只讀工具」嘅設計：唔改嘢嘅工具，點用都唔怕出事

Part of Python Beginner Toolkit by TheSeedWorks. MIT License.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


def human_size(num_bytes: int) -> str:
    """1024 -> '1.0 KB'"""
    size = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if size < 1024 or unit == "TB":
            return f"{size:.1f} {unit}" if unit != "B" else f"{int(size)} B"
        size /= 1024
    return f"{size:.1f} TB"


def scan(folder: Path) -> dict:
    """Collect statistics about a folder (pure read, no changes)."""
    by_ext: dict[str, dict] = {}
    largest: list[tuple[Path, int]] = []
    total_files = 0
    total_bytes = 0
    for path in folder.rglob("*"):
        if not path.is_file():
            continue
        size = path.stat().st_size
        total_files += 1
        total_bytes += size
        ext = path.suffix.lower() or "(no extension)"
        entry = by_ext.setdefault(ext, {"count": 0, "bytes": 0})
        entry["count"] += 1
        entry["bytes"] += size
        largest.append((path, size))
    largest.sort(key=lambda item: item[1], reverse=True)
    return {
        "total_files": total_files,
        "total_bytes": total_bytes,
        "by_ext": by_ext,
        "largest": largest[:5],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Report the contents of a folder (read-only).")
    parser.add_argument("folder", help="folder to scan")
    args = parser.parse_args(argv)

    folder = Path(args.folder)
    if not folder.is_dir():
        print(f"error: not a folder: {folder}", file=sys.stderr)
        return 2

    report = scan(folder)
    print(f"Folder:      {folder}")
    print(f"Total files: {report['total_files']}")
    print(f"Total size:  {human_size(report['total_bytes'])}")
    print("\nBy extension:")
    for ext, entry in sorted(report["by_ext"].items(), key=lambda kv: kv[1]["bytes"], reverse=True):
        print(f"  {ext:<16} {entry['count']:>4} file(s)   {human_size(entry['bytes'])}")
    print("\nLargest files:")
    for path, size in report["largest"]:
        print(f"  {human_size(size):>10}   {path.relative_to(folder)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
