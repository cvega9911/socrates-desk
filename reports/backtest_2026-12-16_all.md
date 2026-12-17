# Backtest of rules v1.0: all, 2016-04-01 to 2026-12-01

Run 2026-12-16. Data: sip daily bars, split-adjusted. 31 symbols. Costs 5 bps per side on top of the live 0.05% entry slip. Regime points fixed at neutral (1), so the top score is 9. Self-check: 300 samples matched the live code exactly.

## 1. The verdict: v1.0 vs random picks under the same rules

- v1.0 portfolio: 1735 trades, average **-0.059R** net per trade (-0.020R before costs), win rate 44%.
- 200 random portfolios (random symbol and direction, same entry, stops, targets, 10-day exit, R:R gate and risk limits): median **-0.096R** per trade, middle 90% from -0.139R to -0.046R.
- v1.0 beat 88% of random portfolios (one-sided p = 0.124).
- Read it as: below about 95% (p above 0.05) means no evidence the score picks better than chance. Above 95% is evidence for the five mechanical factors only, on this stretch of history.

## 2. What the money would have looked like (paper, $100,000 start)

- v1.0: ending equity $63,167, -4.2% a year, worst drawdown -42.5%. Exits: 171 targets, 683 stops, 881 time stops.
- Random portfolios: median -5.5% a year (every random pick sized like a tier A trade).
- SPY buy-and-hold over the same days: +257% total, +12.7% a year. Not a fair race: the desk risks under 2.5% of the account at a time and is long and short, so it should be judged on R.

## 3. v1.0 trades by year (does it hold up in different markets?)

| Year | trades | avg net R | win rate | total R |
|---|---|---|---|---|
| 2016 | 123 | -0.216 | 37% | -26.6 |
| 2017 | 165 | -0.051 | 45% | -8.4 |
| 2018 | 167 | -0.114 | 36% | -19.0 |
| 2019 | 159 | -0.007 | 50% | -1.2 |
| 2020 | 169 | +0.190 | 53% | +32.1 |
| 2021 | 165 | -0.212 | 39% | -34.9 |
| 2022 | 163 | -0.087 | 45% | -14.1 |
| 2023 | 155 | -0.062 | 45% | -9.7 |
| 2024 | 165 | -0.062 | 43% | -10.3 |
| 2025 | 162 | -0.136 | 40% | -22.0 |
| 2026 | 142 | +0.077 | 51% | +11.0 |

| Side / tier | trades | avg net R | win rate |
|---|---|---|---|
| long | 1078 | +0.016 | 49% |
| short | 657 | -0.184 | 36% |
| A | 1734 | -0.060 | 44% |
| B | 1 | +0.883 | 100% |

## 4. Score study: does a higher score lead to better results? (all candidates, best side per symbol)

| Score | candidates | avg net R | win rate |
|---|---|---|---|
| 3 | 556 | -0.091 | 43% |
| 4 | 4840 | -0.092 | 40% |
| 5 | 13537 | -0.082 | 41% |
| 6 | 19710 | -0.085 | 41% |
| 7 | 18030 | -0.069 | 43% |
| 8 | 17251 | -0.039 | 45% |
| 9 | 9249 | -0.049 | 44% |

- Score vs net R, averaged per day then per fortnight: correlation +0.0244 over 279 fortnights, two-sided p = 0.003.
- First 70% of days: avg -0.061R, correlation +0.0234. Last 30%: avg -0.085R, correlation +0.0267. A real edge should show up in both halves.

Each factor on its own:

| trend | candidates | avg net R | win rate |
|---|---|---|---|
| 0 | 11707 | -0.130 | 38% |
| 1 | 22973 | -0.061 | 42% |
| 2 | 48493 | -0.056 | 44% |

| rs | candidates | avg net R | win rate |
|---|---|---|---|
| 0 | 13959 | -0.073 | 42% |
| 1 | 21126 | -0.063 | 43% |
| 2 | 48088 | -0.069 | 43% |

| rr | candidates | avg net R | win rate |
|---|---|---|---|
| 0 | 9030 | -0.090 | 46% |
| 1 | 8272 | -0.080 | 41% |
| 2 | 65871 | -0.064 | 42% |

| momentum | candidates | avg net R | win rate |
|---|---|---|---|
| 0 | 22939 | -0.089 | 39% |
| 1 | 60234 | -0.060 | 44% |

| volume | candidates | avg net R | win rate |
|---|---|---|---|
| 0 | 49423 | -0.062 | 43% |
| 1 | 33750 | -0.077 | 42% |

## 5. The two open questions from review section 5d

- **Momentum vs pullback:** momentum point 1: -0.060R (n=60234); pullback point 1: -0.076R (n=18822). Score with pullback instead of momentum: correlation +0.0114, p = 0.213 (current score +0.0244).
- **Stops 25% wider:** current stops -0.068R per candidate, wider stops -0.053R (each net of costs, measured on its own risk).

## 6. Caveats (read before trusting any number above)

- Socrates' regime points are not tested: every day is scored neutral. This tests the five mechanical factors only.
- No earnings blackout (past earnings dates aren't available here), no shortable check, no daily halt. `--etfs-only` removes the earnings problem.
- The 31 symbols were chosen in 2026. Stocks like NVDA and AVGO are in the list because they won, which flatters longs in the all-symbol run (survivorship bias). The ETF-only run is the fairer one.
- Entry is the day's opening price plus the live 0.05% slip; the live desk enters around 10:15.
- Bars are split-adjusted, not dividend-adjusted (same as live): a dividend shows up as a price drop, which flatters shorts on TLT, IEF, XLU and other dividend payers slightly.
- Same-day stop and target counts as a stop; a gap through the stop fills at the open.
- This is one stretch of history. Edges fade, and past results do not promise future ones. A pass here makes the live test worth continuing; it doesn't replace it.

