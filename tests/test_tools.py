"""Unit tests for the Python Beginner Toolkit. Run with:

    python3 -m unittest discover -s tests -v

Standard library only — same promise as the tools themselves.
"""

import os
import string
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "tools"))

import folder_report  # noqa: E402
import password_gen  # noqa: E402
import rename_files  # noqa: E402
import text_stats  # noqa: E402


class TestRenamePlan(unittest.TestCase):
    def test_prefix_and_number(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "b.txt").write_text("x")
            (folder / "a.txt").write_text("x")
            plan = rename_files.plan_renames(folder, prefix="doc-", number=True)
            names = [(old.name, new.name) for old, new in plan]
            self.assertEqual(names, [("a.txt", "doc-001_a.txt"), ("b.txt", "doc-002_b.txt")])
            # Dry-run planning must not touch the disk.
            self.assertTrue((folder / "a.txt").exists())

    def test_replace(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "IMG_01.jpg").write_text("x")
            plan = rename_files.plan_renames(folder, replace=("IMG", "photo"))
            self.assertEqual(plan[0][1].name, "photo_01.jpg")


class TestTextStats(unittest.TestCase):
    def test_counts(self):
        stats = text_stats.analyze("Hello world hello\n種子發芽")
        self.assertEqual(stats["english_words"], 3)
        self.assertEqual(stats["cjk_chars"], 4)
        self.assertEqual(stats["top_words"][0], ("hello", 2))
        self.assertEqual(stats["lines"], 2)


class TestFolderReport(unittest.TestCase):
    def test_human_size(self):
        self.assertEqual(folder_report.human_size(512), "512 B")
        self.assertEqual(folder_report.human_size(1024), "1.0 KB")
        self.assertEqual(folder_report.human_size(1024 * 1024), "1.0 MB")

    def test_scan(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "a.txt").write_text("hello")
            (folder / "b.txt").write_text("hi")
            (folder / "c.py").write_text("pass")
            report = folder_report.scan(folder)
            self.assertEqual(report["total_files"], 3)
            self.assertEqual(report["by_ext"][".txt"]["count"], 2)


class TestPasswordGen(unittest.TestCase):
    def test_length_and_classes(self):
        pw = password_gen.generate(20, symbols=True)
        self.assertEqual(len(pw), 20)
        self.assertTrue(any(c in string.ascii_lowercase for c in pw))
        self.assertTrue(any(c in string.ascii_uppercase for c in pw))
        self.assertTrue(any(c in string.digits for c in pw))
        self.assertTrue(any(c in password_gen.SYMBOLS for c in pw))

    def test_no_symbols(self):
        pw = password_gen.generate(16, symbols=False)
        self.assertFalse(any(c in password_gen.SYMBOLS for c in pw))

    def test_too_short_rejected(self):
        with self.assertRaises(ValueError):
            password_gen.generate(3)


if __name__ == "__main__":
    unittest.main()
