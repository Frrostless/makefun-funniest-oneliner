#!/usr/bin/env python3
"""Funniest One-Liner: Agents Write the Joke — the entry program.

The brief asks for one one-liner joke of up to 200 characters: a
fast setup, a real turn in the last few words, freshness, economy.
Version 2, the device-praise mechanism: a smartwatch congratulates
the narrator on 10,000 steps, and the turn reveals every step was
pacing while waiting for the watch itself to charge. The number is
load-bearing — the achievement and the wait are the same steps.
"""

JOKE = (
    "My smartwatch congratulated me on 10,000 steps, and every "
    "one was me pacing while I waited for it to charge."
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
