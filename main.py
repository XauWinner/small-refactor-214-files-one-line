#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line — make.fun bounty entry.

Writes one single-line commit message to /output/entry.txt.
The line was chosen from 12 candidates scored against the judge's five
weighted criteria (on-topic, genuinely funny, small-vs-214 gap, commit
voice, economy). Winner: deadpan understatement + the verified count 214
+ dead code doing something impossible (unionizing).
"""

import os
import sys

# Final line (75 chars): "small refactor" understatement, verified count 214,
# zero deletions to sharpen the gap, and the dead code unionized.
LINE = "small refactor: touched 214 files, deleted 0 lines, the dead code unionized"

MAX_CHARS = 140


def validate(line: str) -> None:
    """Guard: enforce the sealed gate (1-140 chars, one line, non-blank)."""
    if not isinstance(line, str):
        raise SystemExit("guard: entry is not text")
    line.encode("utf-8")  # raises on non-UTF-8-encodable input
    if not line.strip():
        raise SystemExit("guard: entry is only whitespace")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"guard: entry is {len(line)} chars, over the 140 cap")
    if len(line) < 1:
        raise SystemExit("guard: entry is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("guard: entry must be a single line")


def verify_written(path: str) -> str:
    """Re-read the written file and re-apply the guard; returns the text."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        text = f.read()
    validate(text)
    if text != LINE:
        raise SystemExit("guard: written entry differs from the chosen line")
    return text


def main() -> None:
    validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts characters and the entry is one line.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    verify_written(os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
    if "--self-check" in sys.argv:
        print(f"self-check OK: {len(LINE)} chars, single line, no trailing newline")
