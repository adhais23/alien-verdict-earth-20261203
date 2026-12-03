#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a one-star review of planet Earth from a disappointed alien
tourist to /output/entry.txt (UTF-8, 1-250 chars, at most two sentences).
"""

import os

ENTRY = (
    "The advertised complimentary oxygen arrived pre-breathed, and "
    "nobody at reception would admit it. "
    "One star; would not orbit again."
)


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
