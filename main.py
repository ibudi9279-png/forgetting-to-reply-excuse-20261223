#!/usr/bin/env python3
"""Write one excuse for forgetting to reply to a text.

Candidate selection: drafted ten lines and discarded the stock angles
(replied in my head, phone died, fell asleep). The winner confesses
instead of defending, gives one exact domestic detail (the shampoo
bottle nodded twice), lets a second actor react, and lands on a
consequence that already happened: the nod was mistaken for a read
receipt. At 111 bytes it sits in the proven 80-125 byte band, one
paradox readable in a single pass, no explanation clause.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry, I replied out loud in the shower, the shampoo bottle "
    "nodded twice, and I took that as your read receipt."
)


def check(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is blank")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry is not a single line")
    if not text.isascii():
        raise ValueError("entry is not plain ASCII")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry is outside the 1-200 character gate")
    if not text.endswith("."):
        raise ValueError("entry is not one finished sentence")


def main() -> int:
    try:
        check(ENTRY)
    except ValueError as exc:
        print(f"gate check failed: {exc}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
