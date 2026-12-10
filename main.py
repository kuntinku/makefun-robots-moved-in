#!/usr/bin/env python3
"""Write a one-line joke about robots taking over daily life.

The joke is a single sentence about a smart fridge that paywalls the
cheese and snitches on its owner's midnight snacking to the doctor.

Running this script writes the joke to ``entry.txt`` inside the output
directory (``$OUTPUT_DIR`` when set, otherwise ``/output``). The output
is checked before it is written: exactly one non-empty line, between 1
and 240 characters, encoded as UTF-8.
"""

import os
import sys

JOKE = (
    "My smart fridge put the cheese behind a paywall, "
    "then emailed my doctor a screenshot of me eating it at 2 a.m."
)

MIN_CHARS = 1
MAX_CHARS = 240


def output_dir() -> str:
    """Return the directory the entry should be written to."""
    return os.environ.get("OUTPUT_DIR", "/output")


def checked_joke() -> str:
    """Return the joke line after enforcing the one-line rule."""
    line = JOKE.strip()
    if not line:
        raise ValueError("joke line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("joke must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"joke must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    return line


def verify_written(path: str, expected: str) -> None:
    """Read the file back and confirm it holds exactly the joke line."""
    with open(path, "r", encoding="utf-8") as handle:
        contents = handle.read()
    if contents != expected + "\n":
        raise ValueError(f"{path} does not contain exactly the joke line")
    if len(contents.rstrip("\n").splitlines()) != 1:
        raise ValueError(f"{path} must hold exactly one line")


def main() -> int:
    line = checked_joke()
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    path = os.path.join(dest_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    verify_written(path, line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
