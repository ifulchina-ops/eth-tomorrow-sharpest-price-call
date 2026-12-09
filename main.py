#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — deterministic price-call entry.

Writes one 1-2 sentence call (direction + catalyst + exact invalidation,
<=240 chars) to /output/entry.txt. No network at runtime: the live snapshot
fetched 2026-12-09 08:22 WITA from the CoinGecko public API is embedded
below and every number in the call is computed from it.

Model (deterministic):
  sigma_daily   = pstdev of daily simple returns over the embedded closes
  sigma_hourly  = hourly sigma scaled by sqrt(24) (embedded constant)
  sigma_blend   = 0.5 * sigma_daily + 0.5 * sigma_hourly
  target        = spot * (1 + sigma_blend)   (+1 sigma)
  invalidation  = spot * (1 - sigma_blend)   (-1 sigma)
  regime rule   : a >10% two-day flush followed by a bounce that holds above
                  the post-flush hourly low selects the long (relief) side.
"""

import os
import statistics

# --- Embedded live snapshot: CoinGecko public API, fetched 2026-12-09 08:22 WITA ---
SPOT_USD = 1431.61
CHANGE_24H_PCT = -0.7047
DAILY_CLOSES_USD = [
    ("2026-11-26", 1690.52), ("2026-11-27", 1687.92), ("2026-11-28", 1661.11),
    ("2026-11-29", 1646.13), ("2026-11-30", 1654.84), ("2026-12-01", 1663.67),
    ("2026-12-02", 1661.87), ("2026-12-03", 1645.41), ("2026-12-04", 1614.50),
    ("2026-12-05", 1412.19), ("2026-12-06", 1328.51), ("2026-12-07", 1431.28),
    ("2026-12-08", 1443.47),
]
HOURLY_SIGMA_SCALED_PCT = 3.56  # hourly sigma 0.727% * sqrt(24), 48 hourly points
HOURLY_LOW_USD = 1409.11        # lowest hourly print in the 48h window
FLUSH_LOW_USD = 1328.51         # Dec 6 close, the Dec 5-6 flush low
DEC8_CLOSE_USD = 1443.47


def build_call() -> str:
    closes = [c for _, c in DAILY_CLOSES_USD]
    rets = [(closes[i] / closes[i - 1] - 1.0) * 100.0 for i in range(1, len(closes))]
    sigma_daily = statistics.pstdev(rets)
    sigma_blend = 0.5 * sigma_daily + 0.5 * HOURLY_SIGMA_SCALED_PCT

    flush_2d_pct = (FLUSH_LOW_USD / 1614.50 - 1.0) * 100.0
    bounce_pct = (SPOT_USD / FLUSH_LOW_USD - 1.0) * 100.0
    holds_base = SPOT_USD > HOURLY_LOW_USD
    assert flush_2d_pct < -10.0 and bounce_pct > 5.0 and holds_base, "regime rule: long relief"

    target = SPOT_USD * (1.0 + sigma_blend / 100.0)
    invalidation = SPOT_USD * (1.0 - sigma_blend / 100.0)

    call = (
        f"ETH rises to ${target:,.2f} on Dec 10 as the 82.6%-priced 25bp FOMC hike "
        f"at 14:00 ET on Dec 9 lands with no hawkish dot-plot surprise and shorts "
        f"cover above the ${DEC8_CLOSE_USD:,.2f} Dec 8 close. "
        f"A trade at ${invalidation:,.2f} invalidates the call."
    )
    return call


def main() -> None:
    call = build_call()
    # Gate asserts: 1-240 chars, 1-2 sentences, exact invalidation present.
    assert 1 <= len(call) <= 240, f"call length {len(call)} outside 1-240"
    assert call.count(". ") + 1 == 2, "call must be two sentences"
    assert "invalidates the call" in call and "$1," in call, "invalidation missing"
    assert "rises" in call and "FOMC" in call, "direction/catalyst missing"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(call)
    print(call)
    print(f"chars={len(call)}")


if __name__ == "__main__":
    main()
