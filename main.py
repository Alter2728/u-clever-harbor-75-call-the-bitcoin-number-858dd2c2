#!/usr/bin/env python3
"""Call the Bitcoin number.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026,
with one sentence of reasoning, to entry.txt in the output
directory. Python 3 standard library only, deterministic.
"""

import os

PRICE_CALL = "Bitcoin trades at $46,240 at 00:00 UTC on 8 December 2026."
REASONING = (
    "Shorts cover into the 9 December FOMC decision after the "
    "$42,000 flush, lifting Bitcoin 5.7% from $43,760 as $380 "
    "million of short liquidations clear $45,500 before a "
    "priced-in 25bp hike caps the bounce."
)
CALL = PRICE_CALL + " " + REASONING


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL + "\n")


if __name__ == "__main__":
    main()
