# Python Beginner Toolkit

🌱 A free seed from [TheSeedWorks](https://github.com/zero04251991) — *free seeds, open worlds.*

Four small Python tools that are **actually useful on day one** — and each one doubles as a lesson. Every script is pure standard library (nothing to install), heavily commented, and comes with notes on what it teaches, in English and Traditional Chinese.

## The tools

| Tool | What it does | Run it |
|---|---|---|
| `tools/rename_files.py` | Batch-rename files (prefix / suffix / replace / numbering). **Dry-run by default** — it prints the plan and changes nothing until you add `--apply` | `python3 tools/rename_files.py ./photos --prefix "trip-" --number` |
| `tools/text_stats.py` | Statistics for a text file: lines, characters, English words, **CJK characters**, most frequent words | `python3 tools/text_stats.py examples/sample_text.txt` |
| `tools/folder_report.py` | Read-only report of a folder: file counts and sizes by extension, largest files | `python3 tools/folder_report.py ~/Downloads` |
| `tools/password_gen.py` | Strong password generator built on `secrets` (never `random`), guaranteed character mix | `python3 tools/password_gen.py --length 20 --count 3` |

## Why these four?

They cover the ground every beginner actually needs, one idea at a time:

- **rename_files** — `pathlib`, string formatting, and the "plan first, act second" design that keeps destructive tools safe
- **text_stats** — regular expressions, Unicode ranges for Chinese text, `collections.Counter`
- **folder_report** — recursive walking, dict-based grouping, human-readable sizes
- **password_gen** — `secrets` vs `random` (security matters), validation loops, `argparse`

Each script's header explains the ideas in Traditional Chinese too — open the file and read the top.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

Eight unit tests cover the rename planner (including that a dry run touches nothing), the text counters, the folder scanner and the password rules.

## Requirements

Python 3.9+. No pip installs, no dependencies, works on Windows / macOS / Linux.

## License

MIT — free to use, copy, modify and use commercially. A ⭐ helps other beginners find it.

---

## 繁體中文簡介

四件即學即用嘅 Python 小工具，全部淨用標準庫，唔使裝任何嘢：

1. **批量改名**（預設試運行，睇清楚先 `--apply`，唔會覆蓋現有檔案）
2. **文字統計**（行數、字數、英文生字、中文字符、最高頻詞語）
3. **資料夾報告**（按副檔名統計數量同大小、最大檔案一覽，只讀唔改嘢）
4. **密碼產生器**（用 `secrets` 保安級隨機，保證包含大細楷、數字同符號）

每個腳本頂部都有中文「教學重點」，講解入面用到嘅 Python 概念；附 8 個單元測試。MIT 授權。
