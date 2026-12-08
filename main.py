#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes tomorrow's BTC call (one direction, one target, one named catalyst,
one exact invalidation level) to /output/entry.txt.

Anchor: BTC $46,931 at build time (Dec 8 2026, +0.43% in 24h), after the
$59,640-$40,833 flush. The call is long to $48,000, the 38.2% retracement
of that flush; it dies on a daily close below $45,271, the 23.6%
retracement the price has just reclaimed.
"""

import os

ENTRY = (
    "Tomorrow BTC pushes to $48,000, the 38.2% retracement of the "
    "$59,640-$40,833 flush ($40,833 + 0.382 x $18,807 = $48,017), as shorts "
    "buy back after the $3.8B liquidation cascade exhausted sellers, "
    "carrying price off the $45,271 23.6% level that $46,931 just reclaimed. "
    "Dead on a daily close below $45,271."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"chars: {len(ENTRY)}  bytes: {len(ENTRY.encode('utf-8'))}")


if __name__ == "__main__":
    main()
