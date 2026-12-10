"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence (<=160 characters) to /output/entry.txt: an exact
BTC/USD closing-price call for tomorrow plus the single catalyst behind it.
"""

import os

ENTRY = (
    "BTC/USD closes tomorrow at $50,420, back above $50,000, as $809M in "
    "three-day spot-ETF inflows absorbs post-Fed-hike selling and squeezes shorts."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
