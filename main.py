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
V1 AUDIT-REJECTED (DELTA_TEST_REPORT-R3.md, defect D1): within minutes of
the 19:54 check the $41,416.30 low BROKE — Kraken 24h low $41,145.10 at
19:58, $41,111.00 by ~20:01, and the 19:45 WIB 15m candle closed
$41,407.50 below the anchor. V1's own invalidation had already triggered.
Rework v2 2026-12-05 ~20:12 WIB: fresh prices re-verified by the
finisher (3 reads) — CoinGecko $41,465 (-20.02%) at 20:07, $41,361
(-20.23%) at 20:10, $41,091 (-20.77%) at 20:12; Kraken last $41,480.20
(20:07) -> $40,885.80 (20:10) -> $41,242.40 (20:12), 24h low $41,111.00
(20:07) -> $40,702.60 (20:10, new low) -> $40,702.60 UNCHANGED at 20:12;
Coinbase $41,522.97 -> $41,111.69 -> $41,235.02. THE LOW IS STILL
FALLING / only just bouncing: it made a new low $40,702.60 at ~20:10,
then bounced +1.33% to $41,242.40 with no new low in the ~2 min to 20:12
(current 15m candle: open $41,293.90, low $40,702.60, last $41,263.30).
So v2 does NOT claim "the low held" — it states only the verified fact
"crash toward $40,703". Re-anchored chain: today's slide $45,432.70
(open) -> $40,702.60 (low) = $4,730.10; half retracement 40,702.60 +
0.5 x 4,730.10 = $43,067.65, rounded to $43,100 (50.1% retracement).
Target $43,100 is +4.50% vs Kraken last $41,242.40, +4.89% vs CoinGecko
$41,091, +4.52% vs Coinbase $41,235.02 — inside the +/-5% band on all
three sources at build time. Invalidation names the fresh low $40.7k
with $39k next level; room $43,100 vs $40,702.60 = $2,397.40 (5.89%).
Target close: 2026-12-06.
"""
import os
import sys

FORECAST = (
    "Bitcoin closes Dec 6 at $43,100. After the -20% crash toward $40,703, "
    "an oversold bounce retraces about half of today's $4,730 slide from "
    "$45.4k to $40.7k, stalling under broken $45.4k resistance. "
    "Wrong if the $40.7k low breaks: then $39k opens instead."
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
    if "$43,100" not in text or "Dec 6" not in text:
        print("forecast lost its price or close date", file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
