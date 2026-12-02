#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun bounty entry.

Writes a single line -- the funniest excuse for being late to work --
to $MAKEFUN_OUTPUT_DIR/entry.txt, then self-verifies it against the
competition gate:

  * UTF-8 text
  * 1 to 140 characters
  * not only whitespace
  * exactly one line

The line is the champion of a 20-candidate internal pairwise
tournament, judged against the published judge brief in weight order
(see TOURNAMENT.md). The tournament compared candidates two at a time
on: (1) one-line excuse for being late to work, (2) sharper/funnier
twist landing in the line itself, (3) fresh and surprising, not stock,
(4) short and punchy, (5) straight-faced and believable.

Python 3, standard library only. Deterministic: the line is a
constant, so every run produces the identical entry.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

ENTRY = (
    "I dreamt I was already at work, so my brain clocked in and my "
    "body stayed home."
)

MAX_CHARS = 140


def verify(text: str) -> list[str]:
    """Return a list of gate failures; empty means the entry is valid."""
    problems: list[str] = []
    if not text:
        problems.append("entry is empty")
    if not text.strip():
        problems.append("entry is only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} chars, over the 140 limit")
    if "\n" in text.rstrip("\n") or "\r" in text:
        problems.append("entry is not a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append(f"entry is not valid UTF-8: {exc}")
    return problems


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"

    problems = verify(ENTRY)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1

    out_path.write_text(ENTRY + "\n", encoding="utf-8")

    # Re-read what was actually written and verify the file on disk.
    written = out_path.read_text(encoding="utf-8")
    disk_problems = verify(written.rstrip("\n"))
    if disk_problems:
        for problem in disk_problems:
            print(f"FAIL (on disk): {problem}", file=sys.stderr)
        return 1

    print(f"Wrote {out_path} ({len(ENTRY)} chars, 1 line)")
    print(f"Entry: {ENTRY}")
    print("Gate check: PASS (UTF-8, 1-140 chars, single line, non-blank)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
