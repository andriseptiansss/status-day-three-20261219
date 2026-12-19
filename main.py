#!/usr/bin/env python3
"""Day-three status update. Writes one line to /output/entry.txt."""

import os

LINE = (
    "Day 3 of the five-minute task: I've written 4,312 lines to avoid "
    "asking which button you meant, and I'm still not asking."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
