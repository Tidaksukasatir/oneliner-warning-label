#!/usr/bin/env python3
"""One-line entry: the most honest warning label for a human being.

Writes one warning label, a single line of plain text, at most 25 words,
to /output/entry.txt. The program is deterministic: the label is the
entry, and the judge compares labels two at a time on how well they read
as a warning for humans, how true the observation is and how hard it lands.
"""

import os

LINE = (
    "WARNING: Contains one human. Runs on caffeine and deadlines, "
    "cries at 3 a.m. over a 2019 text, and will read the instructions "
    "after breaking it."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 180, f"line is {len(text)} chars, gate is 1-180"
    assert len(text.split()) <= 25, f"{len(text.split())} words, limit is 25"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
