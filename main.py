#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes exactly one funny line about the moment a phone hits 1% and dies
to /output/entry.txt. Python 3 standard library only.
"""

import os

LINE = (
    "My phone died at 1% right after I typed 'I love y' \u2014 "
    "so now my girlfriend thinks I died mid-sentence, which, "
    "technically, I did."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
