#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown: the entry program.

Writes one short out-of-office line to /output/entry.txt. The line is
built against the judge's brief, in order: it is a real auto-reply a
person would actually set (away until Monday, replies resume after),
it charms on the first read (warm, human, a colleague who feels
present rather than a template), it finds a dry laugh without
meanness (trading the inbox for sunshine and spotty Wi-Fi, replying
only once human again), and it carries one specific voice.

The gate wants UTF-8 text of 1 to 120 characters, not only whitespace,
so the program checks its own line against exactly that before writing.
"""

import os
import sys

LINE = (
    "Away until Monday, trading my inbox for sunshine and spotty "
    "Wi-Fi. I'll reply once I'm human again."
)


def check_line(text: str) -> None:
    """Refuse to write a line the gate would refuse."""
    if not text.strip():
        sys.exit("the line is only whitespace")
    if "\n" in text:
        sys.exit("the line must fit on one line")
    if len(text) > 120:
        sys.exit(f"the line is {len(text)} characters, over the 120 cap")
    if "Monday" not in text or "reply" not in text:
        sys.exit("the line lost its out-of-office promise: when I'm back, and that I'll reply")


def main() -> None:
    check_line(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {path}: {len(LINE)} characters, one line")


if __name__ == "__main__":
    main()
