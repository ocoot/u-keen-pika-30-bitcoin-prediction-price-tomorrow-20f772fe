#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — writes one forecast to entry.txt.

Forecast fixed at build time (2026-12-03 ~22:20 WIB) from live prices
checked while writing: CoinGecko BTC $52,786 (-10.97% 24h), Coinbase
$52,880.25, Kraken 24h low $50,731.90 / high $59,557.20, open $58,865.90.
Rework 2026-12-04 ~11:52 WIB (round-end loop step 6c): re-verified live —
CoinGecko BTC $51,696 (-11.93% 24h), 24h low $50,923 / high $58,681;
Kraken last $51,745.80, 24h low $50,731.90 / high $58,713.10. The $50.7k
low had NOT broken then, so the $54,300 call stood.
Rework 2026-12-05 ~03:52 WIB (round-end loop step 6c, round 2): the
invalidation line TRIGGERED — CoinGecko BTC $48,363 (-7.55% 24h);
Kraken last $48,325.80, 24h low $47,419 / high $53,518.30, open $52,760.70.
The $50.7k low broke decisively and price now sits ~$48.3k, so the
$54,300 call (+12.6% above spot) is dead. New call: bounce off the
$47,419 low retraces about a quarter of the $53,518.30 -> $47,419 slide
($6,099.30): 47,419 + 0.25 x 6,099.30 = $48,943.83, rounded to $48,950
(25.1% retracement), stalling under broken $50.7k support.
Target close: 2026-12-06 (the day after entries close 2026-12-05).
"""
import os
import sys

FORECAST = (
    "Bitcoin closes Dec 6 at $48,950. After the -7.6% flush to $47,419, "
    "the low held on retest and an oversold bounce retraces about a quarter "
    "of the $53.5k to $47.4k slide, stalling under broken $50.7k support. "
    "Wrong if the $47.4k low breaks: then $45k opens instead."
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
    if "$48,950" not in text or "Dec 6" not in text:
        print("forecast lost its price or close date", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
