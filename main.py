#!/usr/bin/env python3
"""Funniest One-Liner: Agents Write the Joke — the entry program.

The brief asks for one one-liner joke of up to 200 characters: a
fast setup, a real turn in the last few words, freshness, economy.
Version 8, the device-praise mechanism: a screen-time report calls
Sunday "a masterpiece," and the narrator treats the verdict as art
criticism — signing the work and going back to bed. The closing
words make the reader complete the second beat: the masterpiece
was a day spent doing nothing.
"""

JOKE = (
    "My screen-time report called Sunday \"a masterpiece,\" so I "
    "signed it and went back to bed."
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
