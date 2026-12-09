#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one original line describing the entrant's cat to
/output/entry.txt (or $MAKEFUN_OUTPUT when set).

Gate (per RULES.txt): UTF-8 text, 1 to 200 characters, not only
whitespace, a single line. The program validates the line before
writing and refuses to write anything invalid.
"""

import os
import sys

LINE = (
    "Milo \u2014 ginger, one torn ear, tail like a bent antenna \u2014 clocks in "
    "at 4 a.m. by sitting on my face, then fines late breakfast in "
    "shredded curtain threads."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    validate(LINE)
    out_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
