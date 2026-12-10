#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes a single-line joke (<=240 chars) about robots quietly taking
over everyday life to /output/entry.txt. The joke aims at what the
judge rewards: a fresh, relatable premise with a sharp twist.
"""

import os

LINE = "My smart fridge put the cheese behind a paywall, then emailed my doctor a screenshot of me eating it at 2 a.m."


def validate(line):
    """The gate: UTF-8 text of 1 to 240 characters, one line, not blank."""
    assert line and not line.isspace(), "line must not be blank"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 240, f"line is {len(line)} chars, must be 1-240"


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
