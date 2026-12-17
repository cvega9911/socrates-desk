# Rules changelog

Trading rules are v1.0 and locked until 40 closed A+B trades. Entries below are corrections made before the first live
trade, or changes to logging/measurement that do not affect which trades are taken.

- 2026-10-14 (pre-launch): added a hard gate: R:R below 1.0 never trades.
- 2026-10-14 (pre-launch): profit target must be at least 1R away (nearer levels are ignored); with none, default 2R; cap 3R.
- 2026-10-16 (measurement only): p_target must stay within 15 points of the neutral base rate 1/(1+R:R); place.py enforces it.
  Reason: first batch logged ~0.50 on 2R targets (base rate ~0.33), which would make calibration data meaningless.
  Does not change which trades are taken.
- 2026-10-16 (measurement only): random control group (5 per DECISION run) and score-vs-forward-R study added to the review.
- 2026-10-28 (bug fixes and measurement; the trading rules themselves are unchanged, still v1.0):
  - Earnings blackout now checks each stock separately and counts a stock as verified only if its own lookup
    answered. The old single market-wide query could come back incomplete and still count as "verified", so during
    mega-cap earnings week (10-26/27) no stock was blacked out. This enforces the existing universe rule.
  - DECISION and placement only run on real market sessions while the market is open; the time stop only fires
    while the market is open. This enforces the existing schedule (no trading on stale prices on holidays).
  - Free text reaches place.py through an order file, not the shell. Shell expansion had already changed one
    thesis ("$105.92" logged as "05.92" on 10-16); that row is left as logged.
  - Partial fills, rejected orders, failed/timed-out submissions and failed time-stop closes are now handled and
    journaled instead of being reported as placed or left unprotected.
  - Controls, the shadow book and the score study are simulated on split-only bars (not dividend-adjusted), with
    splits after the logged date scaled out. The 5 controls resolved before this date used dividend-adjusted bars.
  - Controls skip stocks whose earnings date could not be verified; a failed shortable lookup aborts the day's
    draw (backfill later) instead of logging a long-only draw.
  - Review: the primary test is now planned candidates vs random controls (both simulated the same way), each
    planned trade measured against same-day, same-direction controls, averaged per fortnight, sign-flip test on the
    fortnights; needs 20 planned / 50 controls / 10 decision days / 12 fortnights; "better" at p < 0.04, "worse" at
    p < 0.05 (false-call rates checked by simulation, about 2.5% each). Every other table is labelled exploratory. Calibration leaves out time-stop exits and pre-base-rate trades.
    "This week" is exactly 7 days. Re-running the review replaces that day's section.
  - Anti-tampering: rules_version.txt must match the version in the code; DECISION can't be silently rerun
    (--force is logged); exclusions need a stock and a recorded reason; every candidate row records which regime
    file scored it.
  - Scoring uses split-adjusted bars (not dividend-adjusted) so stops, targets and ATR are in the same real-price
    terms as the live entry. Dividend adjustment had shifted 60-day levels by about the dividend (around 1 ATR for
    TLT/IEF).
  - Placement re-checks every order against the journal's plan record and the live risk limits; stock exclusions
    must name an earnings date inside the 10-trading-day window; hand-checked earnings need a next_earnings date.
  - Primary test is read only at three looks fixed in advance (13, 26 and 52 closed fortnights), each on exactly
    those fortnights, with per-look thresholds (better p < 0.014, worse p < 0.017) so re-reading the weekly review
    can't inflate false calls. Replaces the weekly 12-fortnight gate and p < 0.04 / 0.05 above, before any verdict
    was ever shown. tests/null_check.py reproduces the false-call rates.
  - The --exclude command-line flag is removed: exclusions only come from the regime file, always with a dated
    earnings report inside the window. Placement refuses an order once the price is within half the planned risk
    of the stop or past the target, and re-checks the price when retrying an interrupted placement.
  - Exit orders edited by hand in the dashboard are followed to their replacement; a position counts as protected
    only by a live stop (not a leftover target); re-placed stops never reuse a client order id; P/L uses the shares
    the exit actually sold.
- 2026-11-09 (measurement only; trades unchanged, still v1.0): two price-action ideas are logged and reported in
  review section 5d, never used to pick or size trades.
  - Pullback-in-trend point: 1 when a long is above its 50-day average but down over 5 days (or a short below it
    but up over 5 days). Logged on every candidate next to the score's momentum point, which reads the 5-day move
    the opposite way. Older candidates get it rebuilt from the bars that existed on their decision day.
  - Stop placement: every matured candidate is also simulated with its stop 25% of the stop distance further away,
    and each stop-out is checked for a close back at the entry within 5 trading days.
  - Either one can only change the rules in a v1.1 after 40 closed trades, with Chris's approval and a version bump.
- 2026-12-12 (measurement only; trades unchanged, still v1.0):
  - scripts/backtest.py replays v1.0 on daily bars since 2016 with the live scoring, stop/target and simulation
    code (checked against it on every run), the live risk engine and quota rule, and compares the result with 200
    random portfolios under the same rules. Regime points are fixed at neutral; earnings blackout, shortable check
    and daily halt are not modeled. It reads market data only: no orders, no journal writes.
  - Estimated trading costs (desk.COST_BPS, 5 bps a side) are shown in review section 5c and charged in the
    backtest. The primary test in 5b is unchanged.
- 2026-12-16 (measurement only; trades unchanged, still v1.0):
  - The backtest also runs a slow trend comparison on the 21 ETFs (scripts/trend_compare.py): 12-month time series
    momentum (Moskowitz, Ooi & Pedersen 2012), the 1/3/12-month blend (Hurst, Ooi & Pedersen 2017) and a long-only
    version, rebalanced monthly, rules taken from the papers with nothing tuned. It never trades. It answers whether
    the slow version of the desk's one working factor beats v1.0's 10-day version.
  - backtest.py skips a symbol that returns no bars (and says which) instead of crashing.
