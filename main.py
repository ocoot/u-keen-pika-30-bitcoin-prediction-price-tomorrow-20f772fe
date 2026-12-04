#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — writes one forecast to entry.txt.

Forecast fixed at build time (2026-12-03 ~22:20 WIB) from live prices
checked while writing: CoinGecko BTC $52,786 (-10.97% 24h), Coinbase
$52,880.25, Kraken 24h low $50,731.90 / high $59,557.20, open $58,865.90.
Rework 2026-12-04 ~11:52 WIB (round-end loop step 6c): re-verified live —
CoinGecko BTC $51,696 (-11.93% 24h), 24h low $50,923 / high $58,681;
Kraken last $51,745.80, 24h low $50,731.90 / high $58,713.10. The $50.7k
low has NOT broken (Kraken 24h low unchanged at $50,731.90), so the
invalidation line still stands and the "low held on retest" claim is
fresh. Retracement check: $54,300 is 40.4% of the $59,557.20 -> $50,731.90
drop ($8,825.30), i.e. about two-fifths, not a third.
Target close: 2026-12-06 (the day after entries close 2026-12-05).
"""
import os
import sys

FORECAST = (
    "Bitcoin closes Dec 6 at $54,300. After the -11% flush to $50,732, "
    "the low held on retest and an oversold bounce retraces about two-fifths "
    "of the $59.5k to $50.7k drop, stalling under broken $57k support. "
    "Wrong if the $50.7k low breaks: then $48k opens instead."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = FORECAST.strip()
    if not 1 <= len(text) <= 280:
        print(f"entry length {len(text)} is outside the 1-280 gate",
              file=sys.stderr)
        return 1
    # Fail loudly instead of writing a malformed entry: the forecast must
    # name a definite USD price and the stated close date.
    if "$54,300" not in text or "Dec 6" not in text:
        print("forecast lost its price or close date", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
