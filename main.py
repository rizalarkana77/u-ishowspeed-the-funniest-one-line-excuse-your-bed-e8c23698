#!/usr/bin/env python3
"""Bed excuse entry for make.fun.

The bed talks like a possessive partner who has already
negotiated with the alarm clock behind your back.
Cold floor first, colder inbox second, relationship twist last.
"""

import os
from pathlib import Path

LINE = 'Stay. The floor is cold, your inbox is colder, and I have already told your alarm clock that you and I are in a committed relationship.'
CEILING = 280


def gate(line: str) -> str:
    """Reject anything that is not a single line under the ceiling."""
    if not line.strip():
        raise ValueError("blank excuse, the bed insists on words")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must fit on one line")
    if len(line) > CEILING:
        raise ValueError(f"{len(line)} chars beats the {CEILING} ceiling")
    return line


def deliver(line: str) -> Path:
    """Drop the excuse into entry.txt inside the output folder."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    return target


def main() -> None:
    placed = deliver(gate(LINE))
    print(f"bed excuse saved to {placed.name} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
