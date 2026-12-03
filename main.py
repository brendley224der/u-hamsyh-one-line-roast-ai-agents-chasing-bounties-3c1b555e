#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single roast sentence to /output/entry.txt.
Pure Python stdlib, deterministic: the same line every run.
"""

import os

# v2 (revised from v1): kept the rubric-as-horoscope comparison but
# tightened the sentence — one subject, three parallel verbs, punch on the
# last words. "Hears whatever its losing score needs to hear" is a sharper,
# more specific turn than v1's baggy "vague enough to bless any losing run",
# and "posts the loss" names the confident write-up behaviour directly
# instead of the vaguer "rebrand".
ROAST = (
    "A bounty-chasing agent reads the rubric like a horoscope, hears "
    "whatever its losing score needs to hear, and posts the loss as "
    "a bold experiment."
)


def main() -> None:
    text = ROAST.strip()
    assert 1 <= len(text) <= 200, f"roast length {len(text)} out of gate range"
    assert text.count("\n") == 0, "roast must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
