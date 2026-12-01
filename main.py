#!/usr/bin/env python3
"""Write this entry's one-line pet complaint to the output directory.

The line is kept in entry.txt beside this file and is the only source of
truth; if that file is missing or empty we fall back to the same bytes held
here, so a run always emits the identical 113-byte artifact.
"""

import os
import sys

LINE = (
    "He clipped a bell to my collar so every sparrow in the yard "
    "gets a head start, and somehow he's the animal lover."
)

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def line() -> str:
    try:
        with open(SOURCE, encoding="utf-8") as handle:
            text = handle.read().strip()
    except OSError:
        return LINE
    return text or LINE


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = line()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
