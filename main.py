#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — writes one forecast to entry.txt.

Forecast fixed at build time (2026-12-03 ~22:20 WIB) from live prices
checked while writing: CoinGecko BTC $52,786 (-10.97% 24h), Coinbase
$52,880.25, Kraken 24h low $50,731.90 / high $59,557.20, open $58,865.90.
Target close: 2026-12-06 (the day after entries close 2026-12-05).
"""
import os
import sys

FORECAST = (
    "Bitcoin closes Dec 6 at $54,300. After the -11% flush to $50,732, "
    "an oversold bounce retraces about a third of the $59.5k to $50.7k drop "
    "and stalls under broken $57k support. Wrong if the $50.7k low breaks: "
    "then $48k opens instead."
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
