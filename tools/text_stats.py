#!/usr/bin/env python3
"""Text statistics for a .txt file — bilingual aware.

Reports line/character counts, English word count, Chinese (CJK)
character count, and the most frequent English words. Handy for
checking article lengths, essays, scripts and subtitles drafts.

Example
-------
    python3 text_stats.py ../examples/sample_text.txt

教學重點 (what this teaches)
----------------------------
* 用正規表達式 (re) 數英文字、用 Unicode 範圍數中文字
* collections.Counter：數出現次數最快嘅方法
* 讀檔要指定 encoding="utf-8"，中文先唔會變亂碼

Part of Python Beginner Toolkit by TheSeedWorks. MIT License.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

WORD_RE = re.compile(r"[A-Za-z0-9']+")
CJK_RE = re.compile(r"[一-鿿぀-ヿ가-힯]")


def analyze(text: str) -> dict:
    """Return statistics about a piece of text (pure function)."""
    words = [w.lower() for w in WORD_RE.findall(text)]
    return {
        "lines": text.count("\n") + 1 if text else 0,
        "chars_total": len(text),
        "chars_no_spaces": len(re.sub(r"\s", "", text)),
        "english_words": len(words),
        "cjk_chars": len(CJK_RE.findall(text)),
        "top_words": Counter(words).most_common(5),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Show statistics for a text file.")
    parser.add_argument("file", help="path to a .txt file (UTF-8)")
    args = parser.parse_args(argv)

    path = Path(args.file)
    if not path.is_file():
        print(f"error: file not found: {path}", file=sys.stderr)
        return 2

    stats = analyze(path.read_text(encoding="utf-8"))
    print(f"File:            {path.name}")
    print(f"Lines:           {stats['lines']}")
    print(f"Characters:      {stats['chars_total']} ({stats['chars_no_spaces']} without spaces)")
    print(f"English words:   {stats['english_words']}")
    print(f"CJK characters:  {stats['cjk_chars']}")
    if stats["top_words"]:
        top = ", ".join(f"{word} ×{count}" for word, count in stats["top_words"])
        print(f"Top words:       {top}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
