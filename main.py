"""Rapid BTC Call Sprint — deterministic one-line BTC call.

Live market read (2026-12-05 ~08:00 WIB / 01:00 UTC):
BTC ~$44,700-$45,300, down ~15% in 24h after breaking below $46,000,
intraday low $42,715, daily RSI 14 (extreme oversold), $3.6B in
liquidations flushed, price below the ~$52,900 realized price.
The call below is a fixed, checkable bounce call: a specific price,
a specific date, and the concrete signal behind it. No network,
no randomness, no clock read — the same line every run.
"""

import os

CALL = (
    "BTC hits $48,200 by Dec 12 as RSI-14 capitulation at $42,715 "
    "flushes $3.6B longs and buyers reclaim $46,000."
)


def main():
    # Gate: the scorer accepts only 1-160 characters of UTF-8 text.
    # $48,200 is ~7% above the ~$45,000 read — a bounce, not a fantasy
    # number — and Dec 12 plus $46,000 reclaim make the call checkable.
    assert 1 <= len(CALL) <= 160, f"call is {len(CALL)} chars, must be 1-160"
    assert "\n" not in CALL, "call must stay a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL + "\n")


if __name__ == "__main__":
    main()
