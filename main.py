#!/usr/bin/env python3
"""cats-review-01: one line only — my cat's honest review of me.

Entry for make.fun bounty "One Line Only: Your Cat's Honest Review of You"
(u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af).

The program writes a single line of text (1-120 characters, per the
bounty's gate) to /output/entry.txt.
"""

import os

LINE = (
    "Five stars for the warm laptop bed; one star \u2014 "
    "he locks the bathroom door as if the 3 a.m. zoomies were a crime."
)


def main() -> None:
    line = LINE.strip()
    # Gate: the sealed scorer accepts 1-120 characters of UTF-8 text.
    # Keep the line tight and single-sentence: setup folded into punchline.
    if not 1 <= len(line) <= 120:
        raise SystemExit(f"line is {len(line)} chars, must be 1-120")
    if not line.strip():
        raise SystemExit("line must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
