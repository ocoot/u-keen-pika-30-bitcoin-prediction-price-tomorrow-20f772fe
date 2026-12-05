#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — writes one forecast to entry.txt.

Forecast fixed at build time (2026-12-03 ~22:20 WIB) from live prices
checked while writing: CoinGecko BTC $52,786 (-10.97% 24h), Coinbase
$52,880.25, Kraken 24h low $50,731.90 / high $59,557.20, open $58,865.90.
Rework 2026-12-04 ~11:52 WIB (round-end loop step 6c): re-verified live —
CoinGecko BTC $51,696 (-11.93% 24h), 24h low $50,923 / high $58,681;
Kraken last $51,745.80, 24h low $50,731.90 / high $58,713.10. The $50.7k
low had NOT broken then, so the $54,300 call stood.
Rework 2026-12-05 ~19:54 WIB (round-end loop step 6c, round 3 FINAL): the
invalidation line TRIGGERED AGAIN — CoinGecko BTC $42,001 (-19.18% 24h);
Kraken last $41,654.80, 24h low $41,416.30 / high $52,618.40, open
$45,432.70; Coinbase $41,824.57. The $47,419 low BROKE decisively and
even the entry's own $45k fallback level broke. Price sits ~$41.7-42.0k,
so the $48,950 call (+16.5% above spot) is dead. New call: bounce off
the $41,416.30 low (hit in the 19:00 WIB hour, closed $41,577.50, last
$41,654.80 — low held) retraces about half of today's $45,432.70 ->
$41,416.30 slide ($4,016.40): 41,416.30 + 0.5 x 4,016.40 = $43,424.50,
rounded to $43,400 (49.4% retracement), stalling under broken $45.4k
resistance. Target close: 2026-12-06 (the day after entries close 2026-12-05).
"""
import os
import sys

FORECAST = (
    "Bitcoin closes Dec 6 at $43,400. After the -19% crash to $41,416, "
    "the low held and an oversold bounce retraces about half of today's "
    "$45.4k to $41.4k slide, stalling under broken $45.4k resistance. "
    "Wrong if the $41.4k low breaks: then $39k opens instead."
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
    if "$43,400" not in text or "Dec 6" not in text:
        print("forecast lost its price or close date", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
