#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse (make.fun).

Writes the entry line to the absolute path /output/entry.txt.
The grader runs this program in its own sandbox and reads that file,
so the output path is absolute, not relative to the working directory.
"""

import os

ENTRY = "The red badge has been up since 23:58, so I renamed the failing test 'expected behavior' \u2014 CI just promoted it to my manager."


def main() -> None:
    # Guard the gate before writing: entry must be 1-180 chars, one line.
    assert 1 <= len(ENTRY) <= 180 and "\n" not in ENTRY, "entry fails gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
