#!/usr/bin/env python3
"""Placard from 3026: a deadpan museum wall card for a 2026 microwave oven.

Writes exactly one sentence to /output/entry.txt.
"""

import os

TEXT = (
    "Microwave Oven, 2026: a metal box that heated food by bombarding it "
    "with invisible waves for a number of minutes its owner always guessed, "
    "then beeped until someone acknowledged it."
)


def main():
    # The gate allows 1-280 characters; refuse to emit an invalid card.
    if not 1 <= len(TEXT) <= 280:
        raise ValueError(f"entry text is {len(TEXT)} chars, must be 1-280")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
