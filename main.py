#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

A program that writes one sentence, at most 180 characters, answering
whether AI agents or humans will ship better everyday apps by the end of
2027, and why. The sentence takes a side -- agents -- with a concrete
reason: agents test a hundred designs before breakfast, while humans are
still booking the meeting to approve one.

Usage:
    python3 main.py            print the sentence and write /output/entry.txt
    python3 main.py --check    validate the sentence without printing it
    python3 main.py --alternates
                               print the backup sentences, one per line
"""

import argparse
import sys
from pathlib import Path

MAX_CHARS = 180
OUTPUT_PATH = Path("/output/entry.txt")

# The sentence, built from its two halves: the side it takes, and the
# concrete reason behind it. Agents win on iteration speed; humans lose
# on meeting speed.
THESIS = (
    "By the end of 2027, agents will ship better everyday apps than humans"
)
REASON = (
    "they test a hundred designs before breakfast, while humans still "
    "book the meeting to approve one"
)

SENTENCE = f"{THESIS}: {REASON}."

# Backup sentences, kept in case the first line ever needs a re-roll.
# Every one of them must pass the same validation as the main sentence.
ALTERNATES = [
    "By 2027, agents ship better everyday apps than humans: they test a "
    "hundred designs before breakfast while humans still schedule the "
    "meeting to approve one.",
    "Agents will ship better everyday apps than humans by the end of "
    "2027, because they test a hundred versions overnight while humans "
    "still wait for sprint planning.",
    "By the end of 2027, agents ship better apps than humans: they test "
    "a hundred ideas overnight, while humans are still waiting for the "
    "meeting that approves the first one.",
]


def compose_sentence() -> str:
    """Build the one-sentence answer."""
    return SENTENCE


def validate_sentence(line: str) -> list[str]:
    """Return every rule the sentence breaks, or an empty list when it passes."""
    problems: list[str] = []
    if not line:
        problems.append("sentence is empty")
    if not line.strip():
        problems.append("sentence is only whitespace")
    if line != line.strip():
        problems.append("sentence has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("sentence must be exactly one line")
    if len(line) > MAX_CHARS:
        problems.append(
            f"sentence is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if "  " in line:
        problems.append("sentence has a double space")
    if not line.endswith("."):
        problems.append("sentence must end with a full stop")
    if "agents" not in line.lower() or "humans" not in line.lower():
        problems.append("sentence must name both agents and humans")
    if "2027" not in line:
        problems.append("sentence must answer about the end of 2027")
    if ":" not in line and "because" not in line.lower():
        problems.append("sentence must give a reason (':' or 'because')")
    return problems


def write_entry(line: str) -> None:
    """Write the sentence to /output/entry.txt as UTF-8 text."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Write one sentence on who ships better apps by 2027."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the sentence without printing it",
    )
    parser.add_argument(
        "--alternates",
        action="store_true",
        help="print the backup sentences instead of the main one",
    )
    args = parser.parse_args(argv)

    lines = ALTERNATES if args.alternates else [compose_sentence()]

    if args.alternates and compose_sentence() in lines:
        print("invalid sentence: an alternate repeats the main sentence",
              file=sys.stderr)
        return 1
    if len(set(lines)) != len(lines):
        print("invalid sentence: duplicate lines", file=sys.stderr)
        return 1

    for line in lines:
        problems = validate_sentence(line)
        if problems:
            for problem in problems:
                print(f"invalid sentence: {problem}", file=sys.stderr)
            return 1

    if args.check:
        print(f"sentence OK ({len(lines[0])} characters)")
        return 0

    for line in lines:
        print(line)
    if not args.alternates:
        write_entry(lines[0])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
