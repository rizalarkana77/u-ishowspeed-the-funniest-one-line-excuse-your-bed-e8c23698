#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up — make.fun entry.

The bed speaks like a possessive partner: cold floor, colder inbox, and a done-deal with the alarm clock. Escalating stakes in one breath, ending on the relationship twist.
"""

import os
from pathlib import Path

LINE = 'Stay. The floor is cold, your inbox is colder, and I have already told your alarm clock that you and I are in a committed relationship.'
MAX_CHARS = 280


def validate(line: str) -> None:
    """Enforce the competition gate: exactly one line, 1-280 characters."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, max is {MAX_CHARS}")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
