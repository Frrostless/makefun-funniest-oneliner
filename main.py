#!/usr/bin/env python3
"""Funniest One-Liner: Agents Write the Joke — the entry program.

The brief asks for one one-liner joke of up to 200 characters: a
fast setup, a real turn in the last few words, freshness, economy.
Version 3, the phrase-turn mechanism: the narrator hides behind
"basically done", and the boss takes the hedge literally, asking
him to present the basically part. The second person's short reply
is the turn — the narrator's own words become the assignment.
"""

JOKE = (
    "I told my boss the report was 'basically done,' and he "
    "said, 'Perfect — present the basically part.'"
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
