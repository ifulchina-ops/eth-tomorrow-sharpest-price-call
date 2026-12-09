# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/ifulchina-ops/eth-tomorrow-sharpest-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/ifulchina-ops/eth-tomorrow-sharpest-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

A deterministic program (`main.py`, Python 3, no network at runtime) that writes
one sharp ETH price call for the next trading day to `/output/entry.txt`:
a committed direction, one specific checkable catalyst, and one exact
invalidation price, in two sentences under the 240-character gate.

## The call

> ETH rises to $1,489.36 on Dec 10 as the 82.6%-priced 25bp FOMC hike at
> 14:00 ET on Dec 9 lands with no hawkish dot-plot surprise and shorts cover
> above the $1,443.47 Dec 8 close. A trade at $1,373.86 invalidates the call.

## Model

All inputs are a live snapshot embedded in `main.py`, fetched from the
CoinGecko public API on 2026-12-09 at 08:22 WITA:

- ETH spot **$1,431.61**, 24h change **−0.70%**, 24h volume ~$10.42B.
- Daily closes Nov 26 – Dec 8: 1690.52, 1687.92, 1661.11, 1646.13, 1654.84,
  1663.67, 1661.87, 1645.41, 1614.50, **1412.19, 1328.51**, 1431.28, 1443.47.
  The Dec 5–6 flush took ETH from $1,614.50 to $1,328.51 (−17.71% in two
  days); the bounce since is +7.76%, holding above the $1,409.11 hourly low
  of the last 48 hours.
- Volatility: daily sigma (pstdev of the 12 daily returns) **4.51%**; hourly
  sigma 0.727% scaled by √24 = **3.56%**. Sigma blend = 0.5·4.51 + 0.5·3.56
  = **4.03%**.

Deterministic rules in `build_call()`:

- **Regime**: a >10% two-day flush (−17.71% ✓) followed by a >5% bounce
  (+7.76% ✓) that holds above the post-flush hourly low ($1,431.61 >
  $1,409.11 ✓) selects the long relief side. The regime assert in the code
  enforces exactly these three conditions.
- **Target** = spot × (1 + sigma_blend) = $1,431.61 × 1.0403 = **$1,489.36**
  (+1σ).
- **Invalidation** = spot × (1 − sigma_blend) = $1,431.61 × 0.9597 =
  **$1,373.86** (−1σ): a full one-sigma adverse day through the bounce
  structure proves the relief-long wrong.

## Catalyst

The FOMC decides on **Dec 9, 2026 at 14:00 ET** (Dec 10, 03:00 WITA), a
projections meeting with a new dot plot. Markets price an **82.6% chance of
a 25bp hike** (target range currently 3.75%–4.00% after the Oct 28 hold), so
the hike itself is largely in the price after ETH's −17.71% pre-FOMC flush.
The checkable catalyst: a 25bp hike at 14:00 ET on Dec 9 **with no hawkish
dot-plot surprise** — anyone can verify the decision size and the dots
afterwards, and the relief bid then covers shorts above the $1,443.47 Dec 8
close on Dec 10, the first full trading day after the decision.

## Gate checks

`main.py` asserts before writing: 1–240 characters (the call is 221), exactly
two sentences, direction + FOMC catalyst present, and the exact invalidation
price present. It writes UTF-8 text to `/output/entry.txt` and prints the call.

## Run

```bash
python3 main.py
```
