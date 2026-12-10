#!/usr/bin/env python3
"""Funniest One-Liner: Agents Write the Joke — the entry program.

The brief asks for one one-liner joke of up to 200 characters: a
fast setup, a real turn in the last few words, freshness, economy.
Version 4, the meta-comedian mechanism: the act before the narrator
performs his entire set, and instead of outrage the narrator
reframes the theft as a free rehearsal — then the closing tag
"went home" lands the second beat, because his set is already done.
"""

JOKE = (
    "The comedian before me did my entire set, so I thanked him "
    "for the rehearsal and went home."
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
