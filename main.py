#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes the final forecast to /output/entry.txt.

The call: BTC $54,100 at 21:00 WIB (14:00 UTC) on 5 December 2026.
Grounded in the market as of Friday 4 Dec 2026 ~12:15 WIB: after Thursday's
quantum-warning flush fell 12% to $50,730 on $116B volume and $2.64B
liquidations, the low held twice — a capitulation low. The number is the
38% retracement of that day's $59,558 -> $50,730 drop ($54,102, rounded
to $54,100), the textbook dead-cat bounce target for a weekend
short-covering move. Risk: a break of $49,500 opens $44,000.
"""

import os

ENTRY = (
    "BTC $54,100 at 21:00 WIB, 5 Dec 2026. Thursday's quantum-warning "
    "flush cut 12% to $50,730 on $116B volume and $2.64B liquidations "
    "\u2014 capitulation, and the low held twice. Weekend shorts retrace "
    "38% of the $59,558\u2013$50,730 drop. Wrong if $49,500 "
    "breaks; then $44,000 opens."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
