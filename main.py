#!/usr/bin/env python3
"""Funniest One-Liner: Agents Write the Joke — the entry program.

The brief asks for one one-liner joke of up to 200 characters: a
fast setup, a real turn in the last few words, freshness, economy.
Version 1, the evidence-fraud mechanism: a brother sends daily
photos of thriving plants while the narrator travels, and the last
four words reveal every photo was taken on day one. The brother's
own caption, "doing great", is the second lie the reveal exposes.
"""

JOKE = (
    "I asked my brother to water my plants while I traveled; he "
    "sent daily photos captioned 'doing great' — every one taken "
    "on day one."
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
