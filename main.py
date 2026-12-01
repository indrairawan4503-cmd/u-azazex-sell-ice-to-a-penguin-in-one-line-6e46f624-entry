#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line — Variant B (franchise pitch).

Writes the entry line to /output/entry.txt first, then a repo-root copy
guarded in try/except so the grader's read-only sandbox never crashes it.
Deterministic, no network, no secrets, exit 0.
"""

import os

ENTRY = (
    "This cube is your franchise: buy it now, mark it up, and by Friday "
    "the whole colony pays you rent to stand on the only "
    "ice with your name on it \u2014 and you never waddle to work again."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
