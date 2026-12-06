#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny quantum line (at most 280 characters) to
/output/entry.txt and prints it to stdout.

The line is fixed, so every run is deterministic.
"""

import os

ENTRY = (
    "My quantum computer failed its driving test \u2014 it was in both "
    "lanes at once until the examiner looked, and then it was in the "
    "wrong one."
)


def main() -> None:
    line = ENTRY.strip()
    assert len(line) <= 280, f"entry is {len(line)} chars, over the 280 limit"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    # Read back and confirm the file holds exactly this one line.
    with open(entry_path, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()
    assert lines == [line], "entry.txt must hold exactly one line"

    print(line)


if __name__ == "__main__":
    main()
