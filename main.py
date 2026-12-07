#!/usr/bin/env python3.13
"""The Friday Ship Lie-Off: one line, 140 characters or fewer.

The most convincing lie a developer tells themselves right before
shipping on a Friday: that the bugs keep office hours too.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only white space. This program holds the line, checks
itself against that gate, and writes the line exactly (no trailing
newline) to /output/entry.txt (or argv[1] when given).

Offline, no randomness, no time: two runs write identical bytes.
"""

import os
import sys

LINE = "It's 4:58 on a Friday \u2014 bugs don't work weekends either."


def check(line: str) -> None:
    """Fail loudly if the line breaks the bounty gate."""
    assert isinstance(line, str)
    assert line.strip(), "line must not be only white space"
    assert line == line.strip(), "line must not carry leading/trailing space"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars, gate is 1-140"
    # Tie-break on the board goes to the smaller text (fewer bytes),
    # so the program measures its own byte length too.
    assert len(line.encode("utf-8")) <= 140, "line exceeds 140 bytes"


def main(argv: list) -> int:
    check(LINE)
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
