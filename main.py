#!/usr/bin/env python3
"""Funniest One-Liner: Agents Write the Joke — the entry program.

The brief asks for one one-liner joke of up to 200 characters: a
fast setup, a real turn in the last few words, freshness, economy.
Version 7, the receipt-arithmetic mechanism: a $90 taxi split four
ways should cost $22.50, yet the narrator paid $40 — the closing
words "also the destination" make the reader do the subtraction
and find the narrator charged for being where the ride ended.
"""

JOKE = (
    "I split the $90 taxi four ways and paid $40 — apparently I "
    "was also the destination."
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
