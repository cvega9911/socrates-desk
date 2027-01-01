# Weekly reviews

## Weekly review 2026-10-16 (rules v1.0)

**Sample too small for conclusions** (0 closed trades; need 20 to interpret, 40 to change rules).

### 1. Activity
- This week: 5 opened (A 5, B 0, quota 0), 0 closed
- To date: 5 placed (A 5, B 0, quota 0), 0 closed, 0 unfilled, 5 still open/pending

### 2. Performance to date
- No closed trades yet.

### 3. Benchmark vs SPY
- Since 2026-10-16: account 0.0% vs SPY -1.1% (ahead by 1.1%)
- Note: the account is mostly cash and mixes longs with shorts, so this line mostly reflects market exposure, not skill. Judge the edge on R and on the random baseline (5b), not this line.

### 4. Score buckets (closed trades)
- Score 4: none
- Score 5: none
- Score 6: none
- Score 7: none
- Score 8+: none

### 5. Shadow book (hypothetical, 10-day horizon, same-day ties counted as stops)
- planned: none resolved yet
- blocked: none resolved yet
- shadow: none resolved yet

### 5b. Random baseline (control group)
- Control entries logged: 0 (0 resolved, 0 still open). Same universe, entry, stop/target rules, 10-day exit and hard gates as the real trades; random symbol and direction; score ignored.
- Verdict withheld: needs 20+ closed real trades (have 0) and 50+ resolved controls (have 0). Numbers above are for tracking only.
- Caveats: controls assume a fill at the logged entry and exit on the first stop/target touch in daily bars (gaps fill at the open); real trades enter intraday; one stretch of market is not every regime; a pass here is evidence, not proof.

### 6. Calibration of p_target
- No closed trades with p_target yet.

### 7. Rule adherence
- No violations found.

### 8. Proposed rule changes
- (Socrates: list proposals here with reasoning. Do NOT apply. Changes need 40 closed A+B trades, Chris's approval, and a version bump.)

## Weekly review 2026-10-23 (rules v1.0)

**Sample too small for conclusions** (0 closed trades; need 20 to interpret, 40 to change rules).

### 1. Activity
- This week: 5 opened (A 5, B 0, quota 0), 0 closed
- To date: 5 placed (A 5, B 0, quota 0), 0 closed, 0 unfilled, 5 still open/pending

### 2. Performance to date
- No closed trades yet.

### 3. Benchmark vs SPY
- Since 2026-10-16: account 0.4% vs SPY -1.5% (ahead by 2.0%)
- Note: the account is mostly cash and mixes longs with shorts, so this line mostly reflects market exposure, not skill. Judge the edge on R and on the random baseline (5b), not this line.

### 4. Score buckets (closed trades)
- Score 4: none
- Score 5: none
- Score 6: none
- Score 7: none
- Score 8+: none

### 5. Shadow book (hypothetical, 10-day horizon, same-day ties counted as stops)
- planned: none resolved yet
- blocked: none resolved yet
- shadow: none resolved yet

### 5b. Random baseline (control group)
- Control entries logged: 25 (2 resolved, 23 still open). Same universe, entry, stop/target rules, 10-day exit and hard gates as the real trades; random symbol and direction; score ignored.
- Random controls (all resolved): 2, -1.00R avg, win 0%
- Verdict withheld. Only trades and controls opened 15+ days ago count. Matured so far: 0 real (need 20) and 0 controls (need 50). Numbers above are for tracking only.
- Caveats: controls assume a fill at the logged entry and exit on the first stop/target touch in daily bars (gaps fill at the open); real trades enter intraday; one stretch of market is not every regime; a pass here is evidence, not proof.

### 5c. Does the score predict forward R? (all scored candidates, matured only)
- No matured candidates yet (each needs 10 trading days of data after the decision).

### 6. Calibration of p_target (anchored to the neutral base rate 1 / (1 + R:R))
- No closed trades with p_target yet.

### 7. Rule adherence
- No violations found.

### 8. Proposed rule changes
- (Socrates: list proposals here with reasoning. Do NOT apply. Changes need 40 closed A+B trades, Chris's approval, and a version bump.)

## Weekly review 2026-10-30 (rules v1.0)

**Sample too small for conclusions** (5 closed trades; need 20 to interpret, 40 to change rules).

### 1. Activity
- This week: 1 opened (A 1, B 0, quota 0), 5 closed
- To date: 6 placed (A 6, B 0, quota 0), 5 closed, 0 unfilled, 1 still open/pending, 0 rejected or failed to submit

### 2. Performance to date (real fills)
- Win rate 80.0% | expectancy (avg R per trade) +0.46R | total P/L $1,121.27 | realized max drawdown -0.5% (closed trades only)
- Tier A: 5 trades, win 80.0%, +0.46R avg

### 3. Benchmark vs SPY
- Since 2026-10-16: account 1.3% vs SPY price -0.3% (ahead by 1.6%)
- Note: the account is mostly cash and mixes longs with shorts, so this line mostly reflects market exposure, not skill. Judge the edge on R and on the random baseline (5b), not this line.

### 4. Score buckets (closed trades)
- Score 4: none
- Score 5: none
- Score 6: none
- Score 7: none
- Score 8+: 5 trades, +0.46R avg, win 80.0%

### 5. Shadow book (simulated, 10-day horizon, same-day ties counted as stops) [exploratory]
- planned: none matured yet
- blocked: none matured yet
- shadow: none matured yet

### 5b. Random baseline (control group) [PRIMARY TEST]
- Control entries logged: 50 (14 resolved, 36 still open). Same universe, entry, stop/target rules, 10-day exit and hard gates as the real trades; random symbol and direction; score ignored.
- Random controls (all resolved): 14, -0.42R avg, win 21%
- Real trades (actual fills, descriptive only): 5, +0.46R avg, win 80%
- Verdict withheld: the test is read only at 13, 26, 52 closed fortnights (fixed in advance). Closed fortnights with planned and control data so far: 0. Numbers above are for tracking only.
- Caveats: simulations assume a fill at the logged entry and exit on the first stop/target touch in daily bars (gaps fill at the open); each planned trade is compared with same-day, same-direction controls and the test treats fortnights as independent, which is close but not exact; one stretch of market is not every regime; a pass here is evidence, not proof.

### 5c. Does the score predict forward R? (all scored candidates, matured only) [exploratory]
- No matured candidates yet (each needs 10 trading days of data after the decision).

### 6. Calibration of p_target (anchored to the neutral base rate 1 / (1 + R:R))
- No closed trades that ended at the target or stop yet.
- Left out: 0 time-stop exits (neither target nor stop was hit) and 5 trades placed before the base-rate rule (2026-10-16).
- Note: the base rate ignores the 10-day time stop, so the true target-before-stop rate runs a little below it.

### 7. Rule adherence
- 2026-10-29 XOM: excluded by Socrates \(excluded today: earnings 2026-10-30 before open \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~1 trading day, inside window\)
- 2026-10-29 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~4 trading days, inside window\)
- 2026-10-29 AMZN: excluded by Socrates \(no reason\)
- 2026-10-30 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(apple.com IR + trefis.com 10/30, checked 2026-10-30\) — ~3 trading days, inside window\)

### 8. Proposed rule changes
- (Socrates: list proposals here with reasoning. Do NOT apply. Changes need 40 closed A+B trades, Chris's approval, and a version bump.)

## Weekly review 2026-11-06 (rules v1.0)

**Sample too small for conclusions** (8 closed trades; need 20 to interpret, 40 to change rules).

### 1. Activity
- This week: 7 opened (A 7, B 0, quota 0), 3 closed
- To date: 13 placed (A 13, B 0, quota 0), 8 closed, 0 unfilled, 5 still open/pending, 0 rejected or failed to submit

### 2. Performance to date (real fills)
- Win rate 62.5% | expectancy (avg R per trade) +0.25R | total P/L $956.66 | realized max drawdown -0.7% (closed trades only)
- Tier A: 8 trades, win 62.5%, +0.25R avg

### 3. Benchmark vs SPY
- Since 2026-10-16: account 1.7% vs SPY price -5.0% (ahead by 6.7%)
- Note: the account is mostly cash and mixes longs with shorts, so this line mostly reflects market exposure, not skill. Judge the edge on R and on the random baseline (5b), not this line.

### 4. Score buckets (closed trades)
- Score 4: none
- Score 5: none
- Score 6: none
- Score 7: none
- Score 8+: 8 trades, +0.25R avg, win 62.5%

### 5. Shadow book (simulated, 10-day horizon, same-day ties counted as stops) [exploratory]
- planned: 5 matured, +0.43R avg, win 80%
- blocked: 147 matured, +0.16R avg, win 48%
- shadow: 3 matured, -0.60R avg, win 33%

### 5b. Random baseline (control group) [PRIMARY TEST]
- Control entries logged: 75 (53 resolved, 22 still open). Same universe, entry, stop/target rules, 10-day exit and hard gates as the real trades; random symbol and direction; score ignored.
- Random controls (all resolved): 53, +0.37R avg, win 49%
- Real trades (actual fills, descriptive only): 8, +0.25R avg, win 62%
- Verdict withheld: the test is read only at 13, 26, 52 closed fortnights (fixed in advance). Closed fortnights with planned and control data so far: 0. Numbers above are for tracking only.
- Caveats: simulations assume a fill at the logged entry and exit on the first stop/target touch in daily bars (gaps fill at the open); each planned trade is compared with same-day, same-direction controls and the test treats fortnights as independent, which is close but not exact; one stretch of market is not every regime; a pass here is evidence, not proof.

### 5c. Does the score predict forward R? (all scored candidates, matured only) [exploratory]
- 155 matured candidate-trades across 5 decision days (341 not matured yet).
- Score 10: 7 trades, +0.07R avg, win 57%
- Score 9: 18 trades, +0.14R avg, win 44%
- Score 8: 36 trades, +0.38R avg, win 58%
- Score 7: 28 trades, +0.39R avg, win 57%
- Score 5-6: 63 trades, -0.03R avg, win 41%
- Score 4 or less: 3 trades, -0.60R avg, win 33%
- Factor trend: 0 -> +0.56R (n=19); 1 -> +0.22R (n=68); 2 -> -0.03R (n=68)
- Factor rs: 0 -> -0.05R (n=17); 1 -> -0.34R (n=41); 2 -> +0.40R (n=97)
- Factor regime: 0 -> -0.28R (n=20); 1 -> +0.35R (n=79); 2 -> +0.03R (n=56)
- Factor rr: 0 -> +0.92R (n=9); 1 -> +0.37R (n=20); 2 -> +0.06R (n=126)
- Factor momentum: 0 -> -0.73R (n=39); 1 -> +0.45R (n=116)
- Factor volume: 0 -> +0.17R (n=85); 1 -> +0.13R (n=70)
- Significance test withheld: needs 200+ matured candidate-trades over 10+ decision days (have 155 over 5).
- Caveats: candidates on consecutive days overlap in time, so the effective sample is much smaller than the row count and the p-value is optimistic; the rr factor changes the size of winning R by construction; the regime rows test Socrates' macro research (regime 2 vs 1 vs 0); several tables are read at once, so expect some false leads.

### 6. Calibration of p_target (anchored to the neutral base rate 1 / (1 + R:R))
- Brier score 0.234 on 3 trades (lower is better). Reference: always saying the base rate scores 0.222.
- Anchor check: average p_target 0.35 vs neutral base rate 0.33; actual target-before-stop rate 33%. Brier skill vs the base rate: -0.05 (positive = his adjustments added information; meaningless under ~20 trades)
- p_target < 0.25: none
- p_target 0.25-0.35: 2 trades, hit target 50%
- p_target > 0.35: 1 trades, hit target 0%
- Left out: 0 time-stop exits (neither target nor stop was hit) and 5 trades placed before the base-rate rule (2026-10-16).
- Note: the base rate ignores the 10-day time stop, so the true target-before-stop rate runs a little below it.

### 7. Rule adherence
- 2026-10-29 XOM: excluded by Socrates \(excluded today: earnings 2026-10-30 before open \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~1 trading day, inside window\)
- 2026-10-29 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~4 trading days, inside window\)
- 2026-10-29 AMZN: excluded by Socrates \(no reason\)
- 2026-10-30 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(apple.com IR + trefis.com 10/30, checked 2026-10-30\) — ~3 trading days, inside window\)
- 2026-11-02 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(apple.com IR + apple.com/earnings-call, checked 2026-11-02\) — 0 trading days, inside window\)
- 2026-11-03 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + wallstreethorizon, checked 2026-11-03\) — 10 trading days from 11/03, at the window edge\)
- 2026-11-04 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + wallstreethorizon, checked 2026-11-03\) — 9 trading days from 11/04, inside the 10-trading-day window\)
- 2026-11-05 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon + Yahoo Finance calendar, checked 2026-11-05\) -- ~8 trading days from 11/05, inside the 10-trading-day window\)
- 2026-11-06 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-06\) — ~8 trading days from 11/06, inside the 10-trading-day window\)

### 8. Proposed rule changes
- (Socrates: list proposals here with reasoning. Do NOT apply. Changes need 40 closed A+B trades, Chris's approval, and a version bump.)

## Weekly review 2026-11-13 (rules v1.0)

**Sample too small for conclusions** (9 closed trades; need 20 to interpret, 40 to change rules).

### 1. Activity
- This week: 1 opened (A 1, B 0, quota 0), 1 closed
- To date: 14 placed (A 14, B 0, quota 0), 9 closed, 0 unfilled, 5 still open/pending, 0 rejected or failed to submit

### 2. Performance to date (real fills)
- Win rate 55.6% | expectancy (avg R per trade) +0.11R | total P/L $472.02 | realized max drawdown -1.2% (closed trades only)
- Tier A: 9 trades, win 55.6%, +0.11R avg

### 3. Benchmark vs SPY
- Since 2026-10-16: account 1.4% vs SPY price -1.9% (ahead by 3.3%)
- Note: the account is mostly cash and mixes longs with shorts, so this line mostly reflects market exposure, not skill. Judge the edge on R and on the random baseline (5b), not this line.

### 4. Score buckets (closed trades)
- Score 4: none
- Score 5: none
- Score 6: none
- Score 7: none
- Score 8+: 9 trades, +0.11R avg, win 55.6%

### 5. Shadow book (simulated, 10-day horizon, same-day ties counted as stops) [exploratory]
- planned: 6 matured, +0.19R avg, win 67%
- blocked: 289 matured, +0.09R avg, win 46%
- shadow: 15 matured, -0.37R avg, win 33%

### 5b. Random baseline (control group) [PRIMARY TEST]
- Control entries logged: 100 (65 resolved, 35 still open). Same universe, entry, stop/target rules, 10-day exit and hard gates as the real trades; random symbol and direction; score ignored.
- Random controls (all resolved): 65, +0.21R avg, win 43%
- Real trades (actual fills, descriptive only): 9, +0.11R avg, win 56%
- Verdict withheld: the test is read only at 13, 26, 52 closed fortnights (fixed in advance). Closed fortnights with planned and control data so far: 0. Numbers above are for tracking only.
- Caveats: simulations assume a fill at the logged entry and exit on the first stop/target touch in daily bars (gaps fill at the open); each planned trade is compared with same-day, same-direction controls and the test treats fortnights as independent, which is close but not exact; one stretch of market is not every regime; a pass here is evidence, not proof.

### 5c. Does the score predict forward R? (all scored candidates, matured only) [exploratory]
- 310 matured candidate-trades across 10 decision days (341 not matured yet).
- Score 10: 18 trades, -0.46R avg, win 28%
- Score 9: 39 trades, -0.05R avg, win 44%
- Score 8: 59 trades, +0.34R avg, win 58%
- Score 7: 52 trades, +0.22R avg, win 52%
- Score 5-6: 127 trades, +0.04R avg, win 43%
- Score 4 or less: 15 trades, -0.37R avg, win 33%
- Factor trend: 0 -> +0.18R (n=36); 1 -> +0.37R (n=131); 2 -> -0.24R (n=143)
- Factor rs: 0 -> -0.54R (n=36); 1 -> -0.43R (n=68); 2 -> +0.34R (n=206)
- Factor regime: 0 -> -0.30R (n=38); 1 -> +0.26R (n=178); 2 -> -0.16R (n=94)
- Factor rr: 0 -> +0.39R (n=32); 1 -> +0.54R (n=50); 2 -> -0.08R (n=228)
- Factor momentum: 0 -> -0.43R (n=68); 1 -> +0.20R (n=242)
- Factor volume: 0 -> +0.13R (n=181); 1 -> -0.02R (n=129)
- Score vs R correlation -0.001; within-day permutation p = 0.582 (no reliable predictive power shown yet).
- Caveats: candidates on consecutive days overlap in time, so the effective sample is much smaller than the row count and the p-value is optimistic; the rr factor changes the size of winning R by construction; the regime rows test Socrates' macro research (regime 2 vs 1 vs 0); several tables are read at once, so expect some false leads.

### 6. Calibration of p_target (anchored to the neutral base rate 1 / (1 + R:R))
- Brier score 0.203 on 4 trades (lower is better). Reference: always saying the base rate scores 0.194.
- Anchor check: average p_target 0.34 vs neutral base rate 0.33; actual target-before-stop rate 25%. Brier skill vs the base rate: -0.04 (positive = his adjustments added information; meaningless under ~20 trades)
- p_target < 0.25: none
- p_target 0.25-0.35: 3 trades, hit target 33%
- p_target > 0.35: 1 trades, hit target 0%
- Left out: 0 time-stop exits (neither target nor stop was hit) and 5 trades placed before the base-rate rule (2026-10-16).
- Note: the base rate ignores the 10-day time stop, so the true target-before-stop rate runs a little below it.

### 7. Rule adherence
- 2026-10-29 XOM: excluded by Socrates \(excluded today: earnings 2026-10-30 before open \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~1 trading day, inside window\)
- 2026-10-29 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~4 trading days, inside window\)
- 2026-10-29 AMZN: excluded by Socrates \(no reason\)
- 2026-10-30 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(apple.com IR + trefis.com 10/30, checked 2026-10-30\) — ~3 trading days, inside window\)
- 2026-11-02 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(apple.com IR + apple.com/earnings-call, checked 2026-11-02\) — 0 trading days, inside window\)
- 2026-11-03 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + wallstreethorizon, checked 2026-11-03\) — 10 trading days from 11/03, at the window edge\)
- 2026-11-04 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + wallstreethorizon, checked 2026-11-03\) — 9 trading days from 11/04, inside the 10-trading-day window\)
- 2026-11-05 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon + Yahoo Finance calendar, checked 2026-11-05\) -- ~8 trading days from 11/05, inside the 10-trading-day window\)
- 2026-11-06 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-06\) — ~8 trading days from 11/06, inside the 10-trading-day window\)
- 2026-11-09 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-09\) — ~6 trading days from 11/09, inside the 10-trading-day window\)
- 2026-11-10 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-10\) — ~5 trading days from 11/10, inside the 10-trading-day window\)
- 2026-11-11 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR + fool.com + investing.com, checked 2026-11-11\) — ~4 trading days out, inside the 10-trading-day window\)
- 2026-11-12 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR + fool.com + investing.com, re-checked 2026-11-12\) — ~3-4 trading days out, inside the 10-trading-day window\)
- 2026-11-13 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page, re-checked 2026-11-13\) — ~4 trading days out \(11/13,16,17\), inside the 10-trading-day window\)

### 8. Proposed rule changes
- (Socrates: list proposals here with reasoning. Do NOT apply. Changes need 40 closed A+B trades, Chris's approval, and a version bump.)

## Weekly review 2026-11-20 (rules v1.0)

**Sample too small for conclusions** (14 closed trades; need 20 to interpret, 40 to change rules).

### 1. Activity
- This week: 3 opened (A 3, B 0, quota 0), 5 closed
- To date: 17 placed (A 17, B 0, quota 0), 14 closed, 0 unfilled, 3 still open/pending, 0 rejected or failed to submit

### 2. Performance to date (real fills)
- Win rate 64.3% | expectancy (avg R per trade) +0.51R | total P/L $3,438.09 | realized max drawdown -1.2% (closed trades only)
- Tier A: 14 trades, win 64.3%, +0.51R avg

### 3. Benchmark vs SPY
- Since 2026-10-16: account 5.2% vs SPY price -7.2% (ahead by 12.5%)
- Note: the account is mostly cash and mixes longs with shorts, so this line mostly reflects market exposure, not skill. Judge the edge on R and on the random baseline (5b), not this line.

### 4. Score buckets (closed trades)
- Score 4: none
- Score 5: none
- Score 6: none
- Score 7: none
- Score 8+: 14 trades, +0.51R avg, win 64.3%

### 5. Shadow book (simulated, 10-day horizon, same-day ties counted as stops) [exploratory]
- planned: 11 matured, +0.38R avg, win 73%
- blocked: 435 matured, -0.02R avg, win 41%
- shadow: 19 matured, -0.54R avg, win 26%
- Planned minus shadow (direction-matched, 1 fortnights): -1.65R (two-sided p = 1.000). No evidence yet that the score filter adds value.

### 5b. Random baseline (control group) [PRIMARY TEST]
- Control entries logged: 125 (90 resolved, 35 still open). Same universe, entry, stop/target rules, 10-day exit and hard gates as the real trades; random symbol and direction; score ignored.
- Random controls (all resolved): 90, +0.05R avg, win 38%
- Real trades (actual fills, descriptive only): 14, +0.51R avg, win 64%
- Verdict withheld: the test is read only at 13, 26, 52 closed fortnights (fixed in advance). Closed fortnights with planned and control data so far: 0. Numbers above are for tracking only.
- Caveats: simulations assume a fill at the logged entry and exit on the first stop/target touch in daily bars (gaps fill at the open); each planned trade is compared with same-day, same-direction controls and the test treats fortnights as independent, which is close but not exact; one stretch of market is not every regime; a pass here is evidence, not proof.

### 5c. Does the score predict forward R? (all scored candidates, matured only) [exploratory]
- 465 matured candidate-trades across 15 decision days (341 not matured yet).
- Score 10: 24 trades, -0.40R avg, win 29%
- Score 9: 85 trades, -0.20R avg, win 39%
- Score 8: 89 trades, +0.23R avg, win 52%
- Score 7: 74 trades, +0.07R avg, win 45%
- Score 5-6: 174 trades, -0.02R avg, win 40%
- Score 4 or less: 19 trades, -0.54R avg, win 26%
- Factor trend: 0 -> -0.13R (n=57); 1 -> +0.23R (n=186); 2 -> -0.23R (n=222)
- Factor rs: 0 -> -0.47R (n=49); 1 -> -0.52R (n=83); 2 -> +0.16R (n=333)
- Factor regime: 0 -> -0.18R (n=52); 1 -> +0.06R (n=291); 2 -> -0.17R (n=122)
- Factor rr: 0 -> +0.11R (n=46); 1 -> +0.32R (n=67); 2 -> -0.11R (n=352)
- Factor momentum: 0 -> -0.31R (n=97); 1 -> +0.04R (n=368)
- Factor volume: 0 -> +0.13R (n=228); 1 -> -0.19R (n=237)
- Score vs R correlation -0.009; within-day permutation p = 0.421 (no reliable predictive power shown yet).
- Caveats: candidates on consecutive days overlap in time, so the effective sample is much smaller than the row count and the p-value is optimistic; the rr factor changes the size of winning R by construction; the regime rows test Socrates' macro research (regime 2 vs 1 vs 0); several tables are read at once, so expect some false leads.

### 5d. Price-action measurements (logged only, not traded) [exploratory]
- A. Momentum point (current score) vs pullback-in-trend point (alternative), 465 matured candidates:
    - Momentum 1 (5-day move with the trade): +0.04R avg, win 45% (n=368)
    - Pullback 1 (5-day move against it, inside the trend): -0.29R avg, win 27% (n=88)
    - Neither: -0.53R avg, win 33% (n=9)
    - Score vs forward R correlation: current -0.009; with pullback instead of momentum -0.069.
    - Within-day permutation p: current 0.421; alternative 0.881 (below 0.05 = exploratory hint only).
- B. Our stops vs stops 25% further away (same entry and target; R measured on each version's own risk), 465 matured candidates:
    - Current stops: -0.03R avg, win 42% (n=465), stopped out 240
    - Wider stops:   +0.01R avg, win 47% (n=465), stopped out 199
    - Of 231 stop-outs, 100 (43%) closed back at the entry within 5 trading days.
- How to read 5d: these only inform a future v1.1, which needs 40 closed trades, Chris's approval and a version bump. The logged direction was chosen by the current score, so the pullback rows are a subset test, not a full re-score; wider stops mean smaller positions, so compare R, not dollars; consecutive days overlap, so the effective sample is smaller than n.

### 6. Calibration of p_target (anchored to the neutral base rate 1 / (1 + R:R))
- Brier score 0.247 on 5 trades (lower is better). Reference: always saying the base rate scores 0.244.
- Anchor check: average p_target 0.34 vs neutral base rate 0.33; actual target-before-stop rate 40%. Brier skill vs the base rate: -0.01 (positive = his adjustments added information; meaningless under ~20 trades)
- p_target < 0.25: none
- p_target 0.25-0.35: 3 trades, hit target 33%
- p_target > 0.35: 2 trades, hit target 50%
- Left out: 4 time-stop exits (neither target nor stop was hit) and 5 trades placed before the base-rate rule (2026-10-16).
- Note: the base rate ignores the 10-day time stop, so the true target-before-stop rate runs a little below it.

### 7. Rule adherence
- 2026-10-29 XOM: excluded by Socrates \(excluded today: earnings 2026-10-30 before open \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~1 trading day, inside window\)
- 2026-10-29 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~4 trading days, inside window\)
- 2026-10-29 AMZN: excluded by Socrates \(no reason\)
- 2026-10-30 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(apple.com IR + trefis.com 10/30, checked 2026-10-30\) — ~3 trading days, inside window\)
- 2026-11-02 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(apple.com IR + apple.com/earnings-call, checked 2026-11-02\) — 0 trading days, inside window\)
- 2026-11-03 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + wallstreethorizon, checked 2026-11-03\) — 10 trading days from 11/03, at the window edge\)
- 2026-11-04 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + wallstreethorizon, checked 2026-11-03\) — 9 trading days from 11/04, inside the 10-trading-day window\)
- 2026-11-05 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon + Yahoo Finance calendar, checked 2026-11-05\) -- ~8 trading days from 11/05, inside the 10-trading-day window\)
- 2026-11-06 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-06\) — ~8 trading days from 11/06, inside the 10-trading-day window\)
- 2026-11-09 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-09\) — ~6 trading days from 11/09, inside the 10-trading-day window\)
- 2026-11-10 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-10\) — ~5 trading days from 11/10, inside the 10-trading-day window\)
- 2026-11-11 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR + fool.com + investing.com, checked 2026-11-11\) — ~4 trading days out, inside the 10-trading-day window\)
- 2026-11-12 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR + fool.com + investing.com, re-checked 2026-11-12\) — ~3-4 trading days out, inside the 10-trading-day window\)
- 2026-11-13 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page, re-checked 2026-11-13\) — ~4 trading days out \(11/13,16,17\), inside the 10-trading-day window\)
- 2026-11-16 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(nvidianews.nvidia.com IR + fool.com 11/15 + yahoo finance 11/15, re-checked 2026-11-16\) — ~1 trading day out, inside the 10-trading-day window\)
- 2026-11-17 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(nvidianews.nvidia.com IR + Kiplinger live updates 11/17, re-checked 2026-11-17\) — 0 trading days out, inside the 10-trading-day window\)

### 8. Proposed rule changes
- (Socrates: list proposals here with reasoning. Do NOT apply. Changes need 40 closed A+B trades, Chris's approval, and a version bump.)

## Weekly review 2026-11-27 (rules v1.0)

**Sample too small for conclusions** (15 closed trades; need 20 to interpret, 40 to change rules).

### 1. Activity
- This week: 3 opened (A 3, B 0, quota 0), 1 closed
- To date: 20 placed (A 20, B 0, quota 0), 15 closed, 0 unfilled, 5 still open/pending, 0 rejected or failed to submit

### 2. Performance to date (real fills)
- Win rate 66.7% | expectancy (avg R per trade) +0.64R | total P/L $4,631.44 | realized max drawdown -1.2% (closed trades only)
- Tier A: 15 trades, win 66.7%, +0.64R avg

### 3. Benchmark vs SPY
- Since 2026-10-16: account 4.4% vs SPY price -7.1% (ahead by 11.6%)
- Note: the account is mostly cash and mixes longs with shorts, so this line mostly reflects market exposure, not skill. Judge the edge on R and on the random baseline (5b), not this line.

### 4. Score buckets (closed trades)
- Score 4: none
- Score 5: none
- Score 6: none
- Score 7: none
- Score 8+: 15 trades, +0.64R avg, win 66.7%

### 5. Shadow book (simulated, 10-day horizon, same-day ties counted as stops) [exploratory]
- planned: 13 matured, +0.37R avg, win 69%
- blocked: 550 matured, -0.02R avg, win 42%
- shadow: 26 matured, -0.57R avg, win 23%
- Planned minus shadow (direction-matched, 1 fortnights): -1.65R (two-sided p = 1.000). No evidence yet that the score filter adds value.

### 5b. Random baseline (control group) [PRIMARY TEST]
- Control entries logged: 140 (107 resolved, 33 still open). Same universe, entry, stop/target rules, 10-day exit and hard gates as the real trades; random symbol and direction; score ignored.
- Random controls (all resolved): 107, +0.10R avg, win 40%
- Real trades (actual fills, descriptive only): 15, +0.64R avg, win 67%
- Verdict withheld: the test is read only at 13, 26, 52 closed fortnights (fixed in advance). Closed fortnights with planned and control data so far: 0. Numbers above are for tracking only.
- Caveats: simulations assume a fill at the logged entry and exit on the first stop/target touch in daily bars (gaps fill at the open); each planned trade is compared with same-day, same-direction controls and the test treats fortnights as independent, which is close but not exact; one stretch of market is not every regime; a pass here is evidence, not proof.

### 5c. Does the score predict forward R? (all scored candidates, matured only) [exploratory]
- 589 matured candidate-trades across 19 decision days (310 not matured yet).
- Score 10: 33 trades, -0.13R avg, win 42%
- Score 9: 104 trades, -0.16R avg, win 39%
- Score 8: 116 trades, +0.22R avg, win 50%
- Score 7: 100 trades, +0.05R avg, win 45%
- Score 5-6: 210 trades, -0.06R avg, win 39%
- Score 4 or less: 26 trades, -0.57R avg, win 23%
- Factor trend: 0 -> -0.31R (n=71); 1 -> +0.20R (n=215); 2 -> -0.13R (n=303)
- Factor rs: 0 -> -0.32R (n=60); 1 -> -0.49R (n=89); 2 -> +0.10R (n=440)
- Factor regime: 0 -> -0.21R (n=72); 1 -> +0.02R (n=369); 2 -> -0.07R (n=148)
- Factor rr: 0 -> -0.02R (n=71); 1 -> +0.25R (n=74); 2 -> -0.08R (n=444)
- Factor momentum: 0 -> -0.24R (n=126); 1 -> +0.03R (n=463)
- Factor volume: 0 -> +0.10R (n=283); 1 -> -0.15R (n=306)
- Score vs R correlation +0.035; within-day permutation p = 0.080 (no reliable predictive power shown yet).
- Caveats: candidates on consecutive days overlap in time, so the effective sample is much smaller than the row count and the p-value is optimistic; the rr factor changes the size of winning R by construction; the regime rows test Socrates' macro research (regime 2 vs 1 vs 0); several tables are read at once, so expect some false leads.

### 5d. Price-action measurements (logged only, not traded) [exploratory]
- A. Momentum point (current score) vs pullback-in-trend point (alternative), 589 matured candidates:
    - Momentum 1 (5-day move with the trade): +0.03R avg, win 45% (n=463)
    - Pullback 1 (5-day move against it, inside the trend): -0.17R avg, win 32% (n=110)
    - Neither: -0.73R avg, win 19% (n=16)
    - Score vs forward R correlation: current +0.035; with pullback instead of momentum -0.001.
    - Within-day permutation p: current 0.080; alternative 0.319 (below 0.05 = exploratory hint only).
- B. Our stops vs stops 25% further away (same entry and target; R measured on each version's own risk), 589 matured candidates:
    - Current stops: -0.03R avg, win 42% (n=589), stopped out 304
    - Wider stops:   +0.01R avg, win 47% (n=589), stopped out 254
    - Of 286 stop-outs, 108 (38%) closed back at the entry within 5 trading days.
- How to read 5d: these only inform a future v1.1, which needs 40 closed trades, Chris's approval and a version bump. The logged direction was chosen by the current score, so the pullback rows are a subset test, not a full re-score; wider stops mean smaller positions, so compare R, not dollars; consecutive days overlap, so the effective sample is smaller than n.

### 6. Calibration of p_target (anchored to the neutral base rate 1 / (1 + R:R))
- Brier score 0.280 on 6 trades (lower is better). Reference: always saying the base rate scores 0.278.
- Anchor check: average p_target 0.34 vs neutral base rate 0.33; actual target-before-stop rate 50%. Brier skill vs the base rate: -0.01 (positive = his adjustments added information; meaningless under ~20 trades)
- p_target < 0.25: none
- p_target 0.25-0.35: 4 trades, hit target 50%
- p_target > 0.35: 2 trades, hit target 50%
- Left out: 4 time-stop exits (neither target nor stop was hit) and 5 trades placed before the base-rate rule (2026-10-16).
- Note: the base rate ignores the 10-day time stop, so the true target-before-stop rate runs a little below it.

### 7. Rule adherence
- 2026-10-29 XOM: excluded by Socrates \(excluded today: earnings 2026-10-30 before open \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~1 trading day, inside window\)
- 2026-10-29 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~4 trading days, inside window\)
- 2026-10-29 AMZN: excluded by Socrates \(no reason\)
- 2026-10-30 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(apple.com IR + trefis.com 10/30, checked 2026-10-30\) — ~3 trading days, inside window\)
- 2026-11-02 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(apple.com IR + apple.com/earnings-call, checked 2026-11-02\) — 0 trading days, inside window\)
- 2026-11-03 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + wallstreethorizon, checked 2026-11-03\) — 10 trading days from 11/03, at the window edge\)
- 2026-11-04 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + wallstreethorizon, checked 2026-11-03\) — 9 trading days from 11/04, inside the 10-trading-day window\)
- 2026-11-05 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon + Yahoo Finance calendar, checked 2026-11-05\) -- ~8 trading days from 11/05, inside the 10-trading-day window\)
- 2026-11-06 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-06\) — ~8 trading days from 11/06, inside the 10-trading-day window\)
- 2026-11-09 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-09\) — ~6 trading days from 11/09, inside the 10-trading-day window\)
- 2026-11-10 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-10\) — ~5 trading days from 11/10, inside the 10-trading-day window\)
- 2026-11-11 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR + fool.com + investing.com, checked 2026-11-11\) — ~4 trading days out, inside the 10-trading-day window\)
- 2026-11-12 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR + fool.com + investing.com, re-checked 2026-11-12\) — ~3-4 trading days out, inside the 10-trading-day window\)
- 2026-11-13 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page, re-checked 2026-11-13\) — ~4 trading days out \(11/13,16,17\), inside the 10-trading-day window\)
- 2026-11-16 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(nvidianews.nvidia.com IR + fool.com 11/15 + yahoo finance 11/15, re-checked 2026-11-16\) — ~1 trading day out, inside the 10-trading-day window\)
- 2026-11-17 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(nvidianews.nvidia.com IR + Kiplinger live updates 11/17, re-checked 2026-11-17\) — 0 trading days out, inside the 10-trading-day window\)

### 8. Proposed rule changes
- (Socrates: list proposals here with reasoning. Do NOT apply. Changes need 40 closed A+B trades, Chris's approval, and a version bump.)

## Weekly review 2026-12-04 (rules v1.0)

### 1. Activity
- This week: 5 opened (A 5, B 0, quota 0), 6 closed
- To date: 25 placed (A 25, B 0, quota 0), 21 closed, 0 unfilled, 4 still open/pending, 0 rejected or failed to submit

### 2. Performance to date (real fills)
- Win rate 57.1% | expectancy (avg R per trade) +0.49R | total P/L $4,385.08 | realized max drawdown -1.2% (closed trades only)
- Tier A: 21 trades, win 57.1%, +0.49R avg

### 3. Benchmark vs SPY
- Since 2026-10-16: account 4.3% vs SPY price -4.2% (ahead by 8.5%)
- Note: the account is mostly cash and mixes longs with shorts, so this line mostly reflects market exposure, not skill. Judge the edge on R and on the random baseline (5b), not this line.

### 4. Score buckets (closed trades)
- Score 4: none
- Score 5: none
- Score 6: none
- Score 7: none
- Score 8+: 21 trades, +0.49R avg, win 57.1%

### 5. Shadow book (simulated, 10-day horizon, same-day ties counted as stops) [exploratory]
- planned: 17 matured, +0.56R avg, win 71%
- blocked: 689 matured, -0.02R avg, win 41%
- shadow: 38 matured, -0.38R avg, win 29%
- Planned minus shadow (direction-matched, 2 fortnights): -0.16R (two-sided p = 1.000). No evidence yet that the score filter adds value.

### 5b. Random baseline (control group) [PRIMARY TEST]
- Control entries logged: 165 (128 resolved, 37 still open). Same universe, entry, stop/target rules, 10-day exit and hard gates as the real trades; random symbol and direction; score ignored.
- Random controls (all resolved): 128, +0.01R avg, win 38%
- Real trades (actual fills, descriptive only): 21, +0.49R avg, win 57%
- Verdict withheld: the test is read only at 13, 26, 52 closed fortnights (fixed in advance). Closed fortnights with planned and control data so far: 1. Numbers above are for tracking only.
- Caveats: simulations assume a fill at the logged entry and exit on the first stop/target touch in daily bars (gaps fill at the open); each planned trade is compared with same-day, same-direction controls and the test treats fortnights as independent, which is close but not exact; one stretch of market is not every regime; a pass here is evidence, not proof.

### 5c. Does the score predict forward R? (all scored candidates, matured only) [exploratory]
- 744 matured candidate-trades across 24 decision days (310 not matured yet).
- Score 10: 43 trades, +0.20R avg, win 53%
- Score 9: 123 trades, -0.08R avg, win 40%
- Score 8: 153 trades, +0.12R avg, win 46%
- Score 7: 123 trades, -0.03R avg, win 42%
- Score 5-6: 264 trades, -0.08R avg, win 38%
- Score 4 or less: 38 trades, -0.38R avg, win 29%
- Factor trend: 0 -> -0.28R (n=79); 1 -> +0.11R (n=262); 2 -> -0.07R (n=403)
- Factor rs: 0 -> -0.32R (n=81); 1 -> -0.31R (n=103); 2 -> +0.06R (n=560)
- Factor regime: 0 -> -0.31R (n=92); 1 -> -0.01R (n=468); 2 -> +0.06R (n=184)
- Factor rr: 0 -> -0.02R (n=92); 1 -> +0.19R (n=92); 2 -> -0.07R (n=560)
- Factor momentum: 0 -> -0.15R (n=176); 1 -> +0.01R (n=568)
- Factor volume: 0 -> +0.03R (n=393); 1 -> -0.09R (n=351)
- Score vs R correlation +0.069; within-day permutation p = 0.004 (exploratory hint that the score predicts forward R beyond the day's market move).
- Caveats: candidates on consecutive days overlap in time, so the effective sample is much smaller than the row count and the p-value is optimistic; the rr factor changes the size of winning R by construction; the regime rows test Socrates' macro research (regime 2 vs 1 vs 0); several tables are read at once, so expect some false leads.

### 5d. Price-action measurements (logged only, not traded) [exploratory]
- A. Momentum point (current score) vs pullback-in-trend point (alternative), 744 matured candidates:
    - Momentum 1 (5-day move with the trade): +0.01R avg, win 44% (n=568)
    - Pullback 1 (5-day move against it, inside the trend): -0.12R avg, win 35% (n=156)
    - Neither: -0.39R avg, win 25% (n=20)
    - Score vs forward R correlation: current +0.069; with pullback instead of momentum +0.048.
    - Within-day permutation p: current 0.004; alternative 0.037 (below 0.05 = exploratory hint only).
- B. Our stops vs stops 25% further away (same entry and target; R measured on each version's own risk), 744 matured candidates:
    - Current stops: -0.03R avg, win 41% (n=744), stopped out 370
    - Wider stops:   +0.00R avg, win 46% (n=744), stopped out 310
    - Of 368 stop-outs, 127 (35%) closed back at the entry within 5 trading days.
- How to read 5d: these only inform a future v1.1, which needs 40 closed trades, Chris's approval and a version bump. The logged direction was chosen by the current score, so the pullback rows are a subset test, not a full re-score; wider stops mean smaller positions, so compare R, not dollars; consecutive days overlap, so the effective sample is smaller than n.

### 6. Calibration of p_target (anchored to the neutral base rate 1 / (1 + R:R))
- Brier score 0.257 on 10 trades (lower is better). Reference: always saying the base rate scores 0.246.
- Anchor check: average p_target 0.35 vs neutral base rate 0.33; actual target-before-stop rate 40%. Brier skill vs the base rate: -0.05 (positive = his adjustments added information; meaningless under ~20 trades)
- p_target < 0.25: none
- p_target 0.25-0.35: 5 trades, hit target 60%
- p_target > 0.35: 5 trades, hit target 20%
- Left out: 6 time-stop exits (neither target nor stop was hit) and 5 trades placed before the base-rate rule (2026-10-16).
- Note: the base rate ignores the 10-day time stop, so the true target-before-stop rate runs a little below it.

### 7. Rule adherence
- 2026-10-29 XOM: excluded by Socrates \(excluded today: earnings 2026-10-30 before open \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~1 trading day, inside window\)
- 2026-10-29 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~4 trading days, inside window\)
- 2026-10-29 AMZN: excluded by Socrates \(no reason\)
- 2026-10-30 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(apple.com IR + trefis.com 10/30, checked 2026-10-30\) — ~3 trading days, inside window\)
- 2026-11-02 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(apple.com IR + apple.com/earnings-call, checked 2026-11-02\) — 0 trading days, inside window\)
- 2026-11-03 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + wallstreethorizon, checked 2026-11-03\) — 10 trading days from 11/03, at the window edge\)
- 2026-11-04 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + wallstreethorizon, checked 2026-11-03\) — 9 trading days from 11/04, inside the 10-trading-day window\)
- 2026-11-05 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon + Yahoo Finance calendar, checked 2026-11-05\) -- ~8 trading days from 11/05, inside the 10-trading-day window\)
- 2026-11-06 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-06\) — ~8 trading days from 11/06, inside the 10-trading-day window\)
- 2026-11-09 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-09\) — ~6 trading days from 11/09, inside the 10-trading-day window\)
- 2026-11-10 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-10\) — ~5 trading days from 11/10, inside the 10-trading-day window\)
- 2026-11-11 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR + fool.com + investing.com, checked 2026-11-11\) — ~4 trading days out, inside the 10-trading-day window\)
- 2026-11-12 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR + fool.com + investing.com, re-checked 2026-11-12\) — ~3-4 trading days out, inside the 10-trading-day window\)
- 2026-11-13 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page, re-checked 2026-11-13\) — ~4 trading days out \(11/13,16,17\), inside the 10-trading-day window\)
- 2026-11-16 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(nvidianews.nvidia.com IR + fool.com 11/15 + yahoo finance 11/15, re-checked 2026-11-16\) — ~1 trading day out, inside the 10-trading-day window\)
- 2026-11-17 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(nvidianews.nvidia.com IR + Kiplinger live updates 11/17, re-checked 2026-11-17\) — 0 trading days out, inside the 10-trading-day window\)
- 2026-11-30 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(nasdaq.com / investors.broadcom.com, checked 2026-11-30\)\)
- 2026-12-01 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(nasdaq.com / investors.broadcom.com, checked 2026-12-01\)\)
- 2026-12-02 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(nasdaq.com / investors.broadcom.com / cmelitegroup, checked 2026-12-02\)\)
- 2026-12-03 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(nasdaq.com / investors.broadcom.com / cmelitegroup, re-checked 2026-12-03\)\)
- 2026-12-04 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(investors.broadcom.com / cmelitegroup / marketbeat, re-checked 2026-12-04\)\)

### 8. Proposed rule changes
- (Socrates: list proposals here with reasoning. Do NOT apply. Changes need 40 closed A+B trades, Chris's approval, and a version bump.)

## Weekly review 2026-12-11 (rules v1.0)

### 1. Activity
- This week: 3 opened (A 3, B 0, quota 0), 3 closed
- To date: 28 placed (A 28, B 0, quota 0), 24 closed, 0 unfilled, 4 still open/pending, 0 rejected or failed to submit

### 2. Performance to date (real fills)
- Win rate 50.0% | expectancy (avg R per trade) +0.31R | total P/L $2,874.93 | realized max drawdown -1.9% (closed trades only)
- Tier A: 24 trades, win 50.0%, +0.31R avg

### 3. Benchmark vs SPY
- Since 2026-10-16: account 3.1% vs SPY price -8.8% (ahead by 12.0%)
- Note: the account is mostly cash and mixes longs with shorts, so this line mostly reflects market exposure, not skill. Judge the edge on R and on the random baseline (5b), not this line.

### 4. Score buckets (closed trades)
- Score 4: none
- Score 5: none
- Score 6: none
- Score 7: none
- Score 8+: 24 trades, +0.31R avg, win 50.0%

### 5. Shadow book (simulated, 10-day horizon, same-day ties counted as stops) [exploratory]
- planned: 19 matured, +0.40R avg, win 63%
- blocked: 808 matured, -0.05R avg, win 40%
- shadow: 41 matured, -0.34R avg, win 32%
- Planned minus shadow (direction-matched, 2 fortnights): -0.16R (two-sided p = 1.000). No evidence yet that the score filter adds value.

### 5b. Random baseline (control group) [PRIMARY TEST]
- Control entries logged: 185 (150 resolved, 35 still open). Same universe, entry, stop/target rules, 10-day exit and hard gates as the real trades; random symbol and direction; score ignored.
- Random controls (all resolved): 150, -0.04R avg, win 35%
- Real trades (actual fills, descriptive only): 24, +0.31R avg, win 50%
- Verdict withheld: the test is read only at 13, 26, 52 closed fortnights (fixed in advance). Closed fortnights with planned and control data so far: 1. Numbers above are for tracking only.
- Caveats: simulations assume a fill at the logged entry and exit on the first stop/target touch in daily bars (gaps fill at the open); each planned trade is compared with same-day, same-direction controls and the test treats fortnights as independent, which is close but not exact; one stretch of market is not every regime; a pass here is evidence, not proof.

### 5c. Does the score predict forward R? (all scored candidates, matured only) [exploratory]
- 868 matured candidate-trades across 28 decision days (310 not matured yet).
- Score 10: 54 trades, +0.07R avg, win 46%
- Score 9: 143 trades, -0.14R avg, win 37%
- Score 8: 181 trades, +0.06R avg, win 44%
- Score 7: 150 trades, -0.03R avg, win 42%
- Score 5-6: 299 trades, -0.09R avg, win 37%
- Score 4 or less: 41 trades, -0.34R avg, win 32%
- Factor trend: 0 -> -0.23R (n=87); 1 -> +0.09R (n=294); 2 -> -0.11R (n=487)
- Factor rs: 0 -> -0.36R (n=107); 1 -> -0.28R (n=108); 2 -> +0.03R (n=653)
- Factor regime: 0 -> -0.30R (n=103); 1 -> -0.04R (n=564); 2 -> +0.02R (n=201)
- Factor rr: 0 -> +0.02R (n=99); 1 -> +0.13R (n=98); 2 -> -0.10R (n=671)
- Factor momentum: 0 -> -0.08R (n=204); 1 -> -0.05R (n=664)
- Factor volume: 0 -> +0.00R (n=449); 1 -> -0.12R (n=419)
- Score vs R correlation +0.036; within-day permutation p = 0.035 (exploratory hint that the score predicts forward R beyond the day's market move).
- Caveats: candidates on consecutive days overlap in time, so the effective sample is much smaller than the row count and the p-value is optimistic; the rr factor changes the size of winning R by construction; the regime rows test Socrates' macro research (regime 2 vs 1 vs 0); several tables are read at once, so expect some false leads.

### 5d. Price-action measurements (logged only, not traded) [exploratory]
- A. Momentum point (current score) vs pullback-in-trend point (alternative), 868 matured candidates:
    - Momentum 1 (5-day move with the trade): -0.05R avg, win 41% (n=664)
    - Pullback 1 (5-day move against it, inside the trend): -0.06R avg, win 36% (n=179)
    - Neither: -0.19R avg, win 36% (n=25)
    - Score vs forward R correlation: current +0.036; with pullback instead of momentum +0.035.
    - Within-day permutation p: current 0.035; alternative 0.061 (below 0.05 = exploratory hint only).
- B. Our stops vs stops 25% further away (same entry and target; R measured on each version's own risk), 868 matured candidates:
    - Current stops: -0.06R avg, win 40% (n=868), stopped out 422
    - Wider stops:   -0.02R avg, win 44% (n=868), stopped out 347
    - Of 421 stop-outs, 134 (32%) closed back at the entry within 5 trading days.
- How to read 5d: these only inform a future v1.1, which needs 40 closed trades, Chris's approval and a version bump. The logged direction was chosen by the current score, so the pullback rows are a subset test, not a full re-score; wider stops mean smaller positions, so compare R, not dollars; consecutive days overlap, so the effective sample is smaller than n.

### 6. Calibration of p_target (anchored to the neutral base rate 1 / (1 + R:R))
- Brier score 0.225 on 13 trades (lower is better). Reference: always saying the base rate scores 0.214.
- Anchor check: average p_target 0.35 vs neutral base rate 0.33; actual target-before-stop rate 31%. Brier skill vs the base rate: -0.05 (positive = his adjustments added information; meaningless under ~20 trades)
- p_target < 0.25: none
- p_target 0.25-0.35: 7 trades, hit target 43%
- p_target > 0.35: 6 trades, hit target 17%
- Left out: 6 time-stop exits (neither target nor stop was hit) and 5 trades placed before the base-rate rule (2026-10-16).
- Note: the base rate ignores the 10-day time stop, so the true target-before-stop rate runs a little below it.

### 7. Rule adherence
- 2026-12-11-XLK-short: partial fill \(34 of 39 sh\)
- 2026-10-29 XOM: excluded by Socrates \(excluded today: earnings 2026-10-30 before open \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~1 trading day, inside window\)
- 2026-10-29 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~4 trading days, inside window\)
- 2026-10-29 AMZN: excluded by Socrates \(no reason\)
- 2026-10-30 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(apple.com IR + trefis.com 10/30, checked 2026-10-30\) — ~3 trading days, inside window\)
- 2026-11-02 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(apple.com IR + apple.com/earnings-call, checked 2026-11-02\) — 0 trading days, inside window\)
- 2026-11-03 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + wallstreethorizon, checked 2026-11-03\) — 10 trading days from 11/03, at the window edge\)
- 2026-11-04 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + wallstreethorizon, checked 2026-11-03\) — 9 trading days from 11/04, inside the 10-trading-day window\)
- 2026-11-05 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon + Yahoo Finance calendar, checked 2026-11-05\) -- ~8 trading days from 11/05, inside the 10-trading-day window\)
- 2026-11-06 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-06\) — ~8 trading days from 11/06, inside the 10-trading-day window\)
- 2026-11-09 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-09\) — ~6 trading days from 11/09, inside the 10-trading-day window\)
- 2026-11-10 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-10\) — ~5 trading days from 11/10, inside the 10-trading-day window\)
- 2026-11-11 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR + fool.com + investing.com, checked 2026-11-11\) — ~4 trading days out, inside the 10-trading-day window\)
- 2026-11-12 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR + fool.com + investing.com, re-checked 2026-11-12\) — ~3-4 trading days out, inside the 10-trading-day window\)
- 2026-11-13 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page, re-checked 2026-11-13\) — ~4 trading days out \(11/13,16,17\), inside the 10-trading-day window\)
- 2026-11-16 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(nvidianews.nvidia.com IR + fool.com 11/15 + yahoo finance 11/15, re-checked 2026-11-16\) — ~1 trading day out, inside the 10-trading-day window\)
- 2026-11-17 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(nvidianews.nvidia.com IR + Kiplinger live updates 11/17, re-checked 2026-11-17\) — 0 trading days out, inside the 10-trading-day window\)
- 2026-11-30 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(nasdaq.com / investors.broadcom.com, checked 2026-11-30\)\)
- 2026-12-01 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(nasdaq.com / investors.broadcom.com, checked 2026-12-01\)\)
- 2026-12-02 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(nasdaq.com / investors.broadcom.com / cmelitegroup, checked 2026-12-02\)\)
- 2026-12-03 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(nasdaq.com / investors.broadcom.com / cmelitegroup, re-checked 2026-12-03\)\)
- 2026-12-04 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(investors.broadcom.com / cmelitegroup / marketbeat, re-checked 2026-12-04\)\)
- 2026-12-07 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(investors.broadcom.com / public.com / heygotrade, re-checked 2026-12-07\)\)

### 8. Proposed rule changes
- (Socrates: list proposals here with reasoning. Do NOT apply. Changes need 40 closed A+B trades, Chris's approval, and a version bump.)

## Weekly review 2026-12-25 (rules v1.0)

### 1. Activity
- This week: 3 opened (A 3, B 0, quota 0), 1 closed
- To date: 33 placed (A 33, B 0, quota 0), 28 closed, 0 unfilled, 5 still open/pending, 0 rejected or failed to submit

### 2. Performance to date (real fills)
- Win rate 46.4% | expectancy (avg R per trade) +0.23R | total P/L $1,913.39 | realized max drawdown -2.9% (closed trades only)
- Tier A: 28 trades, win 46.4%, +0.23R avg

### 3. Benchmark vs SPY
- Since 2026-10-16: account 1.4% vs SPY price -4.1% (ahead by 5.5%)
- Note: the account is mostly cash and mixes longs with shorts, so this line mostly reflects market exposure, not skill. Judge the edge on R and on the random baseline (5b), not this line.

### 4. Score buckets (closed trades)
- Score 4: none
- Score 5: none
- Score 6: none
- Score 7: none
- Score 8+: 28 trades, +0.23R avg, win 46.4%

### 5. Shadow book (simulated, 10-day horizon, same-day ties counted as stops) [exploratory]
- planned: 26 matured, +0.29R avg, win 54%
- blocked: 1049 matured, -0.01R avg, win 41%
- shadow: 72 matured, +0.01R avg, win 40%
- Planned minus shadow (direction-matched, 4 fortnights): -0.48R (two-sided p = 0.495). No evidence yet that the score filter adds value.

### 5b. Random baseline (control group) [PRIMARY TEST]
- Control entries logged: 215 (191 resolved, 24 still open). Same universe, entry, stop/target rules, 10-day exit and hard gates as the real trades; random symbol and direction; score ignored.
- Random controls (all resolved): 191, +0.01R avg, win 37%
- Real trades (actual fills, descriptive only): 28, +0.23R avg, win 46%
- Verdict withheld: the test is read only at 13, 26, 52 closed fortnights (fixed in advance). Closed fortnights with planned and control data so far: 2. Numbers above are for tracking only.
- Caveats: simulations assume a fill at the logged entry and exit on the first stop/target touch in daily bars (gaps fill at the open); each planned trade is compared with same-day, same-direction controls and the test treats fortnights as independent, which is close but not exact; one stretch of market is not every regime; a pass here is evidence, not proof.

### 5c. Does the score predict forward R? (all scored candidates, matured only) [exploratory]
- 1147 matured candidate-trades across 37 decision days (217 not matured yet).
- Score 10: 61 trades, +0.14R avg, win 48%
- Score 9: 173 trades, -0.13R avg, win 38%
- Score 8: 216 trades, +0.00R avg, win 41%
- Score 7: 199 trades, +0.07R avg, win 44%
- Score 5-6: 426 trades, +0.00R avg, win 39%
- Score 4 or less: 72 trades, +0.01R avg, win 40%
- These are before trading costs. At an estimated 5 bps a side (spread and slippage), costs average 0.036R per trade; subtract that from every average above and below.
- Factor trend: 0 -> -0.15R (n=129); 1 -> +0.11R (n=368); 2 -> -0.03R (n=650)
- Factor rs: 0 -> -0.15R (n=159); 1 -> -0.16R (n=158); 2 -> +0.06R (n=830)
- Factor regime: 0 -> -0.11R (n=132); 1 -> +0.04R (n=754); 2 -> -0.06R (n=261)
- Factor rr: 0 -> -0.05R (n=151); 1 -> +0.10R (n=130); 2 -> -0.00R (n=866)
- Factor momentum: 0 -> +0.18R (n=302); 1 -> -0.06R (n=845)
- Factor volume: 0 -> +0.07R (n=663); 1 -> -0.09R (n=484)
- Score vs R correlation -0.012; within-day permutation p = 0.245 (no reliable predictive power shown yet).
- Caveats: candidates on consecutive days overlap in time, so the effective sample is much smaller than the row count and the p-value is optimistic; the rr factor changes the size of winning R by construction; the regime rows test Socrates' macro research (regime 2 vs 1 vs 0); several tables are read at once, so expect some false leads.

### 5d. Price-action measurements (logged only, not traded) [exploratory]
- A. Momentum point (current score) vs pullback-in-trend point (alternative), 1147 matured candidates:
    - Momentum 1 (5-day move with the trade): -0.06R avg, win 40% (n=845)
    - Pullback 1 (5-day move against it, inside the trend): +0.22R avg, win 45% (n=269)
    - Neither: -0.08R avg, win 36% (n=33)
    - Score vs forward R correlation: current -0.012; with pullback instead of momentum +0.040.
    - Within-day permutation p: current 0.245; alternative 0.023 (below 0.05 = exploratory hint only).
- B. Our stops vs stops 25% further away (same entry and target; R measured on each version's own risk), 1147 matured candidates:
    - Current stops: +0.00R avg, win 41% (n=1147), stopped out 538
    - Wider stops:   +0.02R avg, win 45% (n=1147), stopped out 437
    - Of 528 stop-outs, 146 (28%) closed back at the entry within 5 trading days.
- How to read 5d: these only inform a future v1.1, which needs 40 closed trades, Chris's approval and a version bump. The logged direction was chosen by the current score, so the pullback rows are a subset test, not a full re-score; wider stops mean smaller positions, so compare R, not dollars; consecutive days overlap, so the effective sample is smaller than n.

### 6. Calibration of p_target (anchored to the neutral base rate 1 / (1 + R:R))
- Brier score 0.210 on 17 trades (lower is better). Reference: always saying the base rate scores 0.210.
- Anchor check: average p_target 0.35 vs neutral base rate 0.33; actual target-before-stop rate 29%. Brier skill vs the base rate: -0.00 (positive = his adjustments added information; meaningless under ~20 trades)
- p_target < 0.25: none
- p_target 0.25-0.35: 10 trades, hit target 30%
- p_target > 0.35: 7 trades, hit target 29%
- Left out: 6 time-stop exits (neither target nor stop was hit) and 5 trades placed before the base-rate rule (2026-10-16).
- Note: the base rate ignores the 10-day time stop, so the true target-before-stop rate runs a little below it.

### 7. Rule adherence
- 2026-12-11-XLK-short: partial fill \(34 of 39 sh\)
- 2026-10-29 XOM: excluded by Socrates \(excluded today: earnings 2026-10-30 before open \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~1 trading day, inside window\)
- 2026-10-29 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~4 trading days, inside window\)
- 2026-10-29 AMZN: excluded by Socrates \(no reason\)
- 2026-10-30 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(apple.com IR + trefis.com 10/30, checked 2026-10-30\) — ~3 trading days, inside window\)
- 2026-11-02 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(apple.com IR + apple.com/earnings-call, checked 2026-11-02\) — 0 trading days, inside window\)
- 2026-11-03 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + wallstreethorizon, checked 2026-11-03\) — 10 trading days from 11/03, at the window edge\)
- 2026-11-04 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + wallstreethorizon, checked 2026-11-03\) — 9 trading days from 11/04, inside the 10-trading-day window\)
- 2026-11-05 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon + Yahoo Finance calendar, checked 2026-11-05\) -- ~8 trading days from 11/05, inside the 10-trading-day window\)
- 2026-11-06 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-06\) — ~8 trading days from 11/06, inside the 10-trading-day window\)
- 2026-11-09 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-09\) — ~6 trading days from 11/09, inside the 10-trading-day window\)
- 2026-11-10 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-10\) — ~5 trading days from 11/10, inside the 10-trading-day window\)
- 2026-11-11 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR + fool.com + investing.com, checked 2026-11-11\) — ~4 trading days out, inside the 10-trading-day window\)
- 2026-11-12 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR + fool.com + investing.com, re-checked 2026-11-12\) — ~3-4 trading days out, inside the 10-trading-day window\)
- 2026-11-13 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page, re-checked 2026-11-13\) — ~4 trading days out \(11/13,16,17\), inside the 10-trading-day window\)
- 2026-11-16 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(nvidianews.nvidia.com IR + fool.com 11/15 + yahoo finance 11/15, re-checked 2026-11-16\) — ~1 trading day out, inside the 10-trading-day window\)
- 2026-11-17 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(nvidianews.nvidia.com IR + Kiplinger live updates 11/17, re-checked 2026-11-17\) — 0 trading days out, inside the 10-trading-day window\)
- 2026-11-30 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(nasdaq.com / investors.broadcom.com, checked 2026-11-30\)\)
- 2026-12-01 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(nasdaq.com / investors.broadcom.com, checked 2026-12-01\)\)
- 2026-12-02 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(nasdaq.com / investors.broadcom.com / cmelitegroup, checked 2026-12-02\)\)
- 2026-12-03 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(nasdaq.com / investors.broadcom.com / cmelitegroup, re-checked 2026-12-03\)\)
- 2026-12-04 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(investors.broadcom.com / cmelitegroup / marketbeat, re-checked 2026-12-04\)\)
- 2026-12-07 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(investors.broadcom.com / public.com / heygotrade, re-checked 2026-12-07\)\)

### 8. Proposed rule changes
- (Socrates: list proposals here with reasoning. Do NOT apply. Changes need 40 closed A+B trades, Chris's approval, and a version bump.)

## Weekly review 2027-01-01 (rules v1.0)

### 1. Activity
- This week: 1 opened (A 1, B 0, quota 0), 1 closed
- To date: 34 placed (A 34, B 0, quota 0), 29 closed, 0 unfilled, 5 still open/pending, 0 rejected or failed to submit

### 2. Performance to date (real fills)
- Win rate 44.8% | expectancy (avg R per trade) +0.22R | total P/L $1,792.53 | realized max drawdown -3.0% (closed trades only)
- Tier A: 29 trades, win 44.8%, +0.22R avg

### 3. Benchmark vs SPY
- Since 2026-10-16: account 2.2% vs SPY price -6.3% (ahead by 8.4%)
- Note: the account is mostly cash and mixes longs with shorts, so this line mostly reflects market exposure, not skill. Judge the edge on R and on the random baseline (5b), not this line.

### 4. Score buckets (closed trades)
- Score 4: none
- Score 5: none
- Score 6: none
- Score 7: none
- Score 8+: 29 trades, +0.22R avg, win 44.8%

### 5. Shadow book (simulated, 10-day horizon, same-day ties counted as stops) [exploratory]
- planned: 29 matured, +0.16R avg, win 48%
- blocked: 1165 matured, -0.07R avg, win 38%
- shadow: 77 matured, -0.01R avg, win 39%
- Planned minus shadow (direction-matched, 4 fortnights): -0.42R (two-sided p = 0.495). No evidence yet that the score filter adds value.

### 5b. Random baseline (control group) [PRIMARY TEST]
- Control entries logged: 235 (206 resolved, 29 still open). Same universe, entry, stop/target rules, 10-day exit and hard gates as the real trades; random symbol and direction; score ignored.
- Random controls (all resolved): 206, +0.05R avg, win 38%
- Real trades (actual fills, descriptive only): 29, +0.22R avg, win 45%
- Verdict withheld: the test is read only at 13, 26, 52 closed fortnights (fixed in advance). Closed fortnights with planned and control data so far: 3. Numbers above are for tracking only.
- Caveats: simulations assume a fill at the logged entry and exit on the first stop/target touch in daily bars (gaps fill at the open); each planned trade is compared with same-day, same-direction controls and the test treats fortnights as independent, which is close but not exact; one stretch of market is not every regime; a pass here is evidence, not proof.

### 5c. Does the score predict forward R? (all scored candidates, matured only) [exploratory]
- 1271 matured candidate-trades across 41 decision days (217 not matured yet).
- Score 10: 68 trades, -0.03R avg, win 43%
- Score 9: 197 trades, -0.24R avg, win 34%
- Score 8: 234 trades, -0.06R avg, win 38%
- Score 7: 230 trades, -0.02R avg, win 41%
- Score 5-6: 465 trades, -0.02R avg, win 39%
- Score 4 or less: 77 trades, -0.01R avg, win 39%
- These are before trading costs. At an estimated 5 bps a side (spread and slippage), costs average 0.035R per trade; subtract that from every average above and below.
- Factor trend: 0 -> -0.15R (n=156); 1 -> +0.09R (n=387); 2 -> -0.12R (n=728)
- Factor rs: 0 -> -0.23R (n=188); 1 -> -0.19R (n=173); 2 -> -0.00R (n=910)
- Factor regime: 0 -> -0.16R (n=149); 1 -> -0.01R (n=825); 2 -> -0.17R (n=297)
- Factor rr: 0 -> -0.04R (n=156); 1 -> +0.11R (n=134); 2 -> -0.09R (n=981)
- Factor momentum: 0 -> +0.14R (n=331); 1 -> -0.13R (n=940)
- Factor volume: 0 -> +0.01R (n=732); 1 -> -0.15R (n=539)
- Score vs R correlation -0.044; within-day permutation p = 0.651 (no reliable predictive power shown yet).
- Caveats: candidates on consecutive days overlap in time, so the effective sample is much smaller than the row count and the p-value is optimistic; the rr factor changes the size of winning R by construction; the regime rows test Socrates' macro research (regime 2 vs 1 vs 0); several tables are read at once, so expect some false leads.

### 5d. Price-action measurements (logged only, not traded) [exploratory]
- A. Momentum point (current score) vs pullback-in-trend point (alternative), 1271 matured candidates:
    - Momentum 1 (5-day move with the trade): -0.13R avg, win 37% (n=940)
    - Pullback 1 (5-day move against it, inside the trend): +0.20R avg, win 44% (n=273)
    - Neither: -0.11R avg, win 34% (n=58)
    - Score vs forward R correlation: current -0.044; with pullback instead of momentum +0.012.
    - Within-day permutation p: current 0.651; alternative 0.152 (below 0.05 = exploratory hint only).
- B. Our stops vs stops 25% further away (same entry and target; R measured on each version's own risk), 1271 matured candidates:
    - Current stops: -0.06R avg, win 39% (n=1271), stopped out 621
    - Wider stops:   -0.04R avg, win 42% (n=1271), stopped out 507
    - Of 617 stop-outs, 159 (26%) closed back at the entry within 5 trading days.
- How to read 5d: these only inform a future v1.1, which needs 40 closed trades, Chris's approval and a version bump. The logged direction was chosen by the current score, so the pullback rows are a subset test, not a full re-score; wider stops mean smaller positions, so compare R, not dollars; consecutive days overlap, so the effective sample is smaller than n.

### 6. Calibration of p_target (anchored to the neutral base rate 1 / (1 + R:R))
- Brier score 0.210 on 17 trades (lower is better). Reference: always saying the base rate scores 0.210.
- Anchor check: average p_target 0.35 vs neutral base rate 0.33; actual target-before-stop rate 29%. Brier skill vs the base rate: -0.00 (positive = his adjustments added information; meaningless under ~20 trades)
- p_target < 0.25: none
- p_target 0.25-0.35: 10 trades, hit target 30%
- p_target > 0.35: 7 trades, hit target 29%
- Left out: 7 time-stop exits (neither target nor stop was hit) and 5 trades placed before the base-rate rule (2026-10-16).
- Note: the base rate ignores the 10-day time stop, so the true target-before-stop rate runs a little below it.

### 7. Rule adherence
- 2026-12-11-XLK-short: partial fill \(34 of 39 sh\)
- 2026-10-29 XOM: excluded by Socrates \(excluded today: earnings 2026-10-30 before open \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~1 trading day, inside window\)
- 2026-10-29 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(thinkmarkets Q4 2026 calendar, checked 2026-10-29\) — ~4 trading days, inside window\)
- 2026-10-29 AMZN: excluded by Socrates \(no reason\)
- 2026-10-30 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(apple.com IR + trefis.com 10/30, checked 2026-10-30\) — ~3 trading days, inside window\)
- 2026-11-02 AAPL: excluded by Socrates \(excluded today: earnings 2026-11-02 after close \(apple.com IR + apple.com/earnings-call, checked 2026-11-02\) — 0 trading days, inside window\)
- 2026-11-03 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + wallstreethorizon, checked 2026-11-03\) — 10 trading days from 11/03, at the window edge\)
- 2026-11-04 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + wallstreethorizon, checked 2026-11-03\) — 9 trading days from 11/04, inside the 10-trading-day window\)
- 2026-11-05 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon + Yahoo Finance calendar, checked 2026-11-05\) -- ~8 trading days from 11/05, inside the 10-trading-day window\)
- 2026-11-06 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-06\) — ~8 trading days from 11/06, inside the 10-trading-day window\)
- 2026-11-09 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-09\) — ~6 trading days from 11/09, inside the 10-trading-day window\)
- 2026-11-10 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page + Wall Street Horizon, checked 2026-11-10\) — ~5 trading days from 11/10, inside the 10-trading-day window\)
- 2026-11-11 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR + fool.com + investing.com, checked 2026-11-11\) — ~4 trading days out, inside the 10-trading-day window\)
- 2026-11-12 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR + fool.com + investing.com, re-checked 2026-11-12\) — ~3-4 trading days out, inside the 10-trading-day window\)
- 2026-11-13 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(NVIDIA IR events page, re-checked 2026-11-13\) — ~4 trading days out \(11/13,16,17\), inside the 10-trading-day window\)
- 2026-11-16 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(nvidianews.nvidia.com IR + fool.com 11/15 + yahoo finance 11/15, re-checked 2026-11-16\) — ~1 trading day out, inside the 10-trading-day window\)
- 2026-11-17 NVDA: excluded by Socrates \(excluded today: earnings 2026-11-17 after close \(nvidianews.nvidia.com IR + Kiplinger live updates 11/17, re-checked 2026-11-17\) — 0 trading days out, inside the 10-trading-day window\)
- 2026-11-30 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(nasdaq.com / investors.broadcom.com, checked 2026-11-30\)\)
- 2026-12-01 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(nasdaq.com / investors.broadcom.com, checked 2026-12-01\)\)
- 2026-12-02 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(nasdaq.com / investors.broadcom.com / cmelitegroup, checked 2026-12-02\)\)
- 2026-12-03 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(nasdaq.com / investors.broadcom.com / cmelitegroup, re-checked 2026-12-03\)\)
- 2026-12-04 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(investors.broadcom.com / cmelitegroup / marketbeat, re-checked 2026-12-04\)\)
- 2026-12-07 AVGO: excluded by Socrates \(excluded today: earnings 2026-12-09 after close \(investors.broadcom.com / public.com / heygotrade, re-checked 2026-12-07\)\)

### 8. Proposed rule changes
- (Socrates: list proposals here with reasoning. Do NOT apply. Changes need 40 closed A+B trades, Chris's approval, and a version bump.)
