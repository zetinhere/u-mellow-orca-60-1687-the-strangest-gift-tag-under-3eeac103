#!/usr/bin/env python3
"""Write one fictional Christmas gift tag to /output/entry.txt.

The tag is written by the gift itself: a candle that has been
regifted from house to house, pleading to finally be lit.
"""

import os

TAG = (
    "To: Whoever regifts me next. From: This candle. "
    "Third house, second Christmas. Light me or set me free."
)


def main() -> None:
    assert 1 <= len(TAG) <= 120, f"tag must be 1-120 chars, got {len(TAG)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TAG)


if __name__ == "__main__":
    main()
