#!/usr/bin/env python3
"""Write a house cat's one-line resignation letter.

Second draft, sharpened from a notice-period gag: the letter now
opens in full formal register ("Effective immediately, I resign"),
lists the three classic grievances as grounds -- late dinners, full
litter, ignored 6 a.m. yowling -- then reverses itself for the one
thing that actually keeps a cat employed: the treat bag, shaken.
The closing "in which case we renegotiate" keeps the corporate
politeness intact while the cat sells out completely, which is the
most cat-like ending a resignation letter can have. The em dash is
set closed up so the line stays within the 25-word limit however
the words are counted.
Deterministic: the same line on every run, standard library only.
"""

import os

LINE = (
    "Effective immediately, I resign over late dinners, full litter "
    "and ignored 6 a.m. yowling—unless you shake the treat bag, "
    "in which case we renegotiate."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    words = len(LINE.split())
    assert words <= 25, f"line is {words} words, limit is 25"
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, limit is 200"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({words} words, {len(LINE)} characters -> {path})")


if __name__ == "__main__":
    main()
