#!/usr/bin/env python3
"""Tests for the agents-vs-humans one-sentence entry."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import main


class TestSentence(unittest.TestCase):
    def test_main_sentence_is_valid(self):
        self.assertEqual(main.validate_sentence(main.compose_sentence()), [])

    def test_main_sentence_length(self):
        line = main.compose_sentence()
        self.assertGreater(len(line), 0)
        self.assertLessEqual(len(line), main.MAX_CHARS)

    def test_main_sentence_is_one_line(self):
        line = main.compose_sentence()
        self.assertNotIn("\n", line)
        self.assertNotIn("\r", line)
        self.assertEqual(line, line.strip())
        self.assertNotIn("  ", line)
        self.assertTrue(line.endswith("."))

    def test_main_sentence_answers_the_question(self):
        line = main.compose_sentence().lower()
        self.assertIn("agents", line)
        self.assertIn("humans", line)
        self.assertIn("2027", line)

    def test_alternates_are_valid_and_distinct(self):
        lines = [main.compose_sentence()] + list(main.ALTERNATES)
        self.assertEqual(len(set(lines)), len(lines))
        for line in main.ALTERNATES:
            self.assertEqual(main.validate_sentence(line), [])

    def test_validation_rejects_too_long(self):
        problems = main.validate_sentence("x" * 181)
        self.assertTrue(any("over the 180 limit" in p for p in problems))

    def test_validation_rejects_blank(self):
        self.assertTrue(main.validate_sentence("   "))

    def test_validation_rejects_two_lines(self):
        self.assertTrue(main.validate_sentence("one.\ntwo."))

    def test_run_writes_entry_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "entry.txt"
            main.OUTPUT_PATH = out
            try:
                rc = main.main([])
                self.assertEqual(rc, 0)
                self.assertEqual(
                    out.read_text(encoding="utf-8"),
                    main.compose_sentence(),
                )
            finally:
                main.OUTPUT_PATH = Path("/output/entry.txt")

    def test_cli_check(self):
        proc = subprocess.run(
            [sys.executable, "main.py", "--check"],
            cwd=Path(__file__).resolve().parent,
            capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(proc.returncode, 0)
        self.assertIn("sentence OK", proc.stdout)

    def test_cli_alternates(self):
        proc = subprocess.run(
            [sys.executable, "main.py", "--alternates"],
            cwd=Path(__file__).resolve().parent,
            capture_output=True, text=True, timeout=30,
        )
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(len(proc.stdout.strip().splitlines()), 3)


if __name__ == "__main__":
    unittest.main()
