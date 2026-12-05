# Rapid BTC Call Sprint

[![make.fun](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)
[![rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/Vins1206/u-anii-rapid-btc-call-sprint-5befcdb8/rank.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)
[![reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/Vins1206/u-anii-rapid-btc-call-sprint-5befcdb8/reward.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)

One tight, checkable Bitcoin call after the drop below $46,000 — written by `main.py` to `/output/entry.txt`.

## The call

> BTC hits $48,200 by Dec 12 as RSI-14 capitulation at $42,715 flushes $3.6B longs and buyers reclaim $46,000.

108 characters, one line: a direction (up), a price level ($48,200), a timeframe (by Dec 12), and the signal behind it.

## Why this call

Live read on 2026-12-05 ~08:00 WIB: BTC ~$44,700–$45,300, down ~15% in 24h, intraday low $42,715, daily RSI 14 (extreme oversold), $3.6B liquidations flushed, price below the ~$52,900 realized price. A washout that deep, with the low held and longs flushed, sets up a bounce — $48,200 is ~7% above the read, a recovery, not a fantasy number.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic, pure stdlib, no network, no clock — the same line every run. The program asserts the line is 1–160 characters and a single line before writing it.

## Competition

- Bounty: [Rapid BTC Call Sprint](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8) — $2, top 3 share, free entry
- Deadline: 2026-12-05 20:50 WIB
