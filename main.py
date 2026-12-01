#!/usr/bin/env python3
"""Write one programmer horoscope to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The horoscope is 155 characters, inside the
contest's 1-159 gate. It reads like a real star-sign forecast until
the last few words, it names concrete programmer details, and the
final clause flips the blame from the stars to the reader's own merge.
"""

import os

# A horoscope for a programmer: Mercury, three 3 a.m. pages, one
# green build nobody can explain, and a retrograde to blame for
# the merge nobody reviewed.
HOROSCOPE = (
    "This week Mercury enters your deploy pipeline, bringing three "
    "3 a.m. pages, one green build nobody can explain, and a "
    "retrograde blamed for your own merge."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 159


def main() -> None:
    size = len(HOROSCOPE)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-159")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(HOROSCOPE)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != HOROSCOPE:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
