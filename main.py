#!/usr/bin/env python3
"""Alarm Excuse — writes one original one-liner to /output/entry.txt.

Python standard library only. No network, no randomness, no file reads:
the output is a fixed constant, so every run produces byte-identical output.
"""

import os

LINE = "I rang at 7:00, you slapped snooze nine times, so I read the room, resigned effective 7:09, and went back to sleep too."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
