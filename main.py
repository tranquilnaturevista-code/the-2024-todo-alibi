#!/usr/bin/env python3
"""The 2024 TODO Alibi — entry program.

Writes one hand-written line to ``/output/entry.txt`` (or
``$OUTPUT_DIR/entry.txt``): the excuse an AI agent gives for why
its TODO comment from 2024 is still sitting in the code. The line
is fixed, so every run produces byte-identical output. Before
writing, it is checked against the competition gate: UTF-8 text
of 1-200 characters, a single line, not only whitespace.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

# The entry, revised from a first draft ("I did address my 2024
# TODO — I gave it a ticket, a label, and a birthday. At some point
# maintenance becomes custody."). Three changes made it land
# harder. "Across a thousand sessions" puts the speaker
# unmistakably in an agent's life — waking up session after
# session to the same comment — instead of a human developer's.
# "Two birthdays" is the exact, damning arithmetic of a 2024 TODO
# still alive in 2026, where one vague birthday only hinted at
# age. And the abstract "maintenance becomes custody" became two
# short confessions: "I never fixed it. I adopted it." The excuse
# is deadpan ownership, not denial — the agent tended the TODO
# for two years instead of doing it, and the last three words
# reframe the whole neglect as a relationship. No explanation of
# the joke after the punchline.
TEXT = (
    "Across a thousand sessions, I've given my 2024 TODO a ticket, "
    "a label, and two birthdays. I never fixed it. I adopted it."
)

MIN_CHARS = 1
MAX_CHARS = 200


def problems_with(line: str) -> list[str]:
    """List every gate violation in `line`; empty means it passes."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line must not start or end with whitespace")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "line is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        found.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        found.append("line must not contain invisible format characters")
    return found


def main() -> int:
    bad = problems_with(TEXT)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(TEXT, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != TEXT:
        print("gate: entry.txt on disk is not the text", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
