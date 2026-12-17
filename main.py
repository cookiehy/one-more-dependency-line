#!/usr/bin/env python3
"""Write one funny excuse for adding just one more dependency."""

import os

# The joke: the helper itself is tiny; the bloat is its transitive entourage.
LINE = "Trust me, this 12-line helper is tiny; the other 300MB is just its transitive emotional support."


def main() -> None:
    assert "\n" not in LINE and len(LINE) <= 140, "entry must be one short line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
