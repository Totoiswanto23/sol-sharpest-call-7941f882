#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins (make.fun bounty entry).

Writes one short SOL price call for tomorrow (5 Dec 2026) to
/output/entry.txt: a concrete forecast, the market thesis behind it,
and the invalidation level that would prove it wrong.

The call is fixed text: no network, no clock, no randomness, so two
runs produce byte-identical output. Levels as of 4 Dec 2026 ~10:00 UTC:
SOL ~$66.50-67.50, 3 Dec flush low $62.35, 24h high $70.90, 7-day low
$64.45, BTC steady above $52,000 after its own flush.
"""

import os

CALL = (
    "SOL closes tomorrow near $69.50: the $62.35 flush low held, dip buyers "
    "are stepping in while BTC steadies above $52,000, but the $70.90 supply "
    "shelf caps the bounce. Wrong if SOL loses $64.45 \u2014 a close below the "
    "7-day low reopens the flush toward $60."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print(f"wrote {CALL!r} ({len(CALL)} chars)")


if __name__ == "__main__":
    main()
