# Backtest of rules v1.0: etfs, 2016-04-01 to 2026-12-01

Run 2026-12-16. Data: sip daily bars, split-adjusted. 21 symbols. Costs 5 bps per side on top of the live 0.05% entry slip. Regime points fixed at neutral (1), so the top score is 9. Self-check: 300 samples matched the live code exactly.

## 1. The verdict: v1.0 vs random picks under the same rules

- v1.0 portfolio: 1743 trades, average **-0.080R** net per trade (-0.036R before costs), win rate 43%.
- 200 random portfolios (random symbol and direction, same entry, stops, targets, 10-day exit, R:R gate and risk limits): median **-0.105R** per trade, middle 90% from -0.151R to -0.060R.
- v1.0 beat 82% of random portfolios (one-sided p = 0.189).
- Read it as: below about 95% (p above 0.05) means no evidence the score picks better than chance. Above 95% is evidence for the five mechanical factors only, on this stretch of history.

## 2. What the money would have looked like (paper, $100,000 start)

- v1.0: ending equity $53,382, -5.7% a year, worst drawdown -49.0%. Exits: 168 targets, 705 stops, 870 time stops.
- Random portfolios: median -5.4% a year (every random pick sized like a tier A trade).
- SPY buy-and-hold over the same days: +257% total, +12.7% a year. Not a fair race: the desk risks under 2.5% of the account at a time and is long and short, so it should be judged on R.

## 3. v1.0 trades by year (does it hold up in different markets?)

| Year | trades | avg net R | win rate | total R |
|---|---|---|---|---|
| 2016 | 124 | -0.265 | 35% | -32.9 |
| 2017 | 170 | -0.127 | 39% | -21.6 |
| 2018 | 159 | -0.038 | 42% | -6.1 |
| 2019 | 159 | -0.081 | 47% | -12.8 |
| 2020 | 171 | +0.077 | 47% | +13.1 |
| 2021 | 167 | -0.212 | 37% | -35.4 |
| 2022 | 159 | +0.004 | 48% | +0.7 |
| 2023 | 158 | -0.051 | 44% | -8.1 |
| 2024 | 167 | -0.165 | 38% | -27.5 |
| 2025 | 162 | -0.055 | 41% | -8.9 |
| 2026 | 147 | +0.000 | 50% | +0.0 |

| Side / tier | trades | avg net R | win rate |
|---|---|---|---|
| long | 1075 | -0.010 | 47% |
| short | 668 | -0.192 | 36% |
| A | 1739 | -0.080 | 43% |
| B | 4 | -0.133 | 25% |

## 4. Score study: does a higher score lead to better results? (all candidates, best side per symbol)

| Score | candidates | avg net R | win rate |
|---|---|---|---|
| 3 | 387 | -0.077 | 43% |
| 4 | 3493 | -0.083 | 41% |
| 5 | 9531 | -0.098 | 41% |
| 6 | 13893 | -0.101 | 41% |
| 7 | 12424 | -0.082 | 43% |
| 8 | 10982 | -0.058 | 44% |
| 9 | 5633 | -0.073 | 43% |

- Score vs net R, averaged per day then per fortnight: correlation +0.0189 over 279 fortnights, two-sided p = 0.032.
- First 70% of days: avg -0.079R, correlation +0.0130. Last 30%: avg -0.094R, correlation +0.0324. A real edge should show up in both halves.

Each factor on its own:

| trend | candidates | avg net R | win rate |
|---|---|---|---|
| 0 | 8319 | -0.112 | 39% |
| 1 | 15545 | -0.080 | 41% |
| 2 | 32479 | -0.078 | 43% |

| rs | candidates | avg net R | win rate |
|---|---|---|---|
| 0 | 10642 | -0.090 | 42% |
| 1 | 16156 | -0.081 | 42% |
| 2 | 29545 | -0.083 | 42% |

| rr | candidates | avg net R | win rate |
|---|---|---|---|
| 0 | 5856 | -0.103 | 45% |
| 1 | 5506 | -0.090 | 42% |
| 2 | 44981 | -0.080 | 42% |

| momentum | candidates | avg net R | win rate |
|---|---|---|---|
| 0 | 15581 | -0.107 | 38% |
| 1 | 40762 | -0.075 | 44% |

| volume | candidates | avg net R | win rate |
|---|---|---|---|
| 0 | 32998 | -0.077 | 43% |
| 1 | 23345 | -0.094 | 41% |

## 5. The two open questions from review section 5d

- **Momentum vs pullback:** momentum point 1: -0.075R (n=40762); pullback point 1: -0.098R (n=12573). Score with pullback instead of momentum: correlation +0.0020, p = 0.847 (current score +0.0189).
- **Stops 25% wider:** current stops -0.084R per candidate, wider stops -0.066R (each net of costs, measured on its own risk).

## 6. Caveats (read before trusting any number above)

- Socrates' regime points are not tested: every day is scored neutral. This tests the five mechanical factors only.
- No earnings blackout (past earnings dates aren't available here), no shortable check, no daily halt. `--etfs-only` removes the earnings problem.
- The 31 symbols were chosen in 2026. Stocks like NVDA and AVGO are in the list because they won, which flatters longs in the all-symbol run (survivorship bias). The ETF-only run is the fairer one.
- Entry is the day's opening price plus the live 0.05% slip; the live desk enters around 10:15.
- Bars are split-adjusted, not dividend-adjusted (same as live): a dividend shows up as a price drop, which flatters shorts on TLT, IEF, XLU and other dividend payers slightly.
- Same-day stop and target counts as a stop; a gap through the stop fills at the open.
- This is one stretch of history. Edges fade, and past results do not promise future ones. A pass here makes the live test worth continuing; it doesn't replace it.

