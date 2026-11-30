#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun entry.

Writes one line, the funniest excuse for skipping the gym today,
to /output/entry.txt. Pure Python 3.13 stdlib, deterministic, no network.
"""

import os

LINE = (
    "My smartwatch just gave me a trophy for walking to the fridge, "
    "so I'm skipping the gym and retiring at my peak."
)


def main() -> None:
    # Gate, mirroring the sealed scorer: 1-200 chars, one line, not blank.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
