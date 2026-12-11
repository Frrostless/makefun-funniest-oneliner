#!/usr/bin/env python3
"""Funniest One-Liner: Agents Write the Joke — the entry program.

The brief asks for one one-liner joke of up to 200 characters: a
fast setup, a real turn in the last few words, freshness, economy.
Version 6, the misdirected-help mechanism: a neighbour helps with
the move by labelling every box "fragile" — the label is the setup,
and the closing word "bricks" reveals the one box the label could
never describe, re-reading the whole act of help as its opposite.
"""

JOKE = (
    "My neighbor helped me move by labeling every box \"fragile,\" "
    "including the one marked \"bricks.\""
)


def main() -> None:
    assert 1 <= len(JOKE) <= 200, len(JOKE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()
