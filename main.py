#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single-line defense of a strange food pairing to
/output/entry.txt. Deterministic, standard library only.
"""

import os

ENTRY = (
    "Sambal on vanilla ice cream works because the cold cream lets the "
    "chili burn just long enough to wake the vanilla up, then puts the "
    "fire out before it hurts."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
