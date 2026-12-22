#!/usr/bin/env python3
"""One-line excuse, in the printer's own voice, for jamming again.

Writes the entry line to entry.txt under $MAKEFUN_OUTPUT_DIR
(default /output), per the bounty rules: exactly one line of
English, UTF-8 text, 1-160 characters, not only white space,
no quotation marks around the whole line.
"""

import os
import sys

LINE = (
    "I survived a 200-page thesis, sticky label sheets, and a "
    "window envelope; PLEASE STOP JAMMING on my lid in 72-point "
    "bold made it personal."
)

MAX_CHARS = 160
MAX_BYTES = 140


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing space")
    if line[0] in "\"'" and line[-1] == line[0]:
        raise ValueError("entry must not be wrapped in quotation marks")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {MAX_CHARS}"
        )
    size = len(line.encode("utf-8"))
    if size > MAX_BYTES:
        raise ValueError(f"entry is {size} bytes; limit is {MAX_BYTES}")


def main() -> int:
    validate(LINE)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(
        f"wrote {len(LINE)} characters "
        f"({len(LINE.encode('utf-8'))} bytes) to {path}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
