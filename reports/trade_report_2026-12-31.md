# TRADE REPORT — 2026-12-31 DECISION RUN (10:15 ET)

Equity at run: $101,860.94 | Day P/L +0.20% | Halted: False
Open positions before today: 5 | Open risk: $2,164.55 | Trading days since last A/B trade: 2
Earnings blackout (auto-blocked): JPM

## DECISION: NO TRADE

NO TRADE. Top candidate: GDX SHORT 9/10 (trend 2, rs 2, regime 2, rr 2, mom 1, vol 0) entry 76.12 stop 78.46 target 69.11 R:R 3.0. Failed: risk rule 2: max 5 open positions

Would trade if: a slot frees (any open position stops out, tags target, or times out at 10 trading days) and GDX still scores 7+ at the next DECISION run — entry limit 76.12, invalidated on a close above the 78.46 stop. No other candidate is tradeable while the desk sits at the 5-position cap.

## BLOCKED (from score output)
- GDX SHORT 9/10 (trend 2, rs 2, regime 2, rr 2, mom 1, vol 0) entry 76.12 stop 78.46 target 69.11 R:R 3.0 -> risk rule 2: max 5 open positions
- SLV SHORT 9/10 (trend 2, rs 2, regime 2, rr 1, mom 1, vol 1) entry 38.56 stop 39.82 target 36.29 R:R 1.8 -> risk rule 2: max 5 open positions
- IWM SHORT 8/10 (trend 2, rs 2, regime 1, rr 2, mom 1, vol 0) entry 260.34 stop 268.44 target 244.14 R:R 2.0 -> risk rule 2: max 5 open positions
- XLB SHORT 7/10 (trend 2, rs 2, regime 1, rr 2, mom 0, vol 0) entry 49.3 stop 50.1 target 47.34 R:R 2.45 -> risk rule 2: max 5 open positions
- AVGO LONG 7/10 (trend 2, rs 2, regime 0, rr 2, mom 1, vol 0) entry 391.27 stop 357.54 target 458.73 R:R 2.0 -> risk rule 2: max 5 open positions

## SHADOW BOOK (from score output)
- QQQ LONG 4/10 (trend 0, rs 1, regime 0, rr 2, mom 1, vol 0) entry 666.17 stop 637.95 target 750.83 R:R 3.0
- XLV SHORT 4/10 (trend 1, rs 0, regime 1, rr 2, mom 0, vol 0) entry 179.86 stop 182.99 target 173.55 R:R 2.02
- META SHORT 4/10 (trend 0, rs 0, regime 2, rr 1, mom 1, vol 0) entry 699.9 stop 744.13 target 622.45 R:R 1.75

## NOTES
- No orders were placed, so no order files were written and no place.py calls were made.
- No sync.py run needed after orders (none placed); the 5 control-baseline entries were logged automatically by the script.
- Regime file unchanged since briefing: jobless claims printed 188K (vs 185K estimate, prior 181K; TheStreet 12/31 08:30 ET) — in line with the hawkish-dollars tone the regime file already priced in (DXY 107.01, metals short 2). No material change requiring a regime update.
- Context: premarket oil +5% on reports the administration is weighing new strikes on Iran (TheStreet/Yahoo 12/31), consistent with the energy-long regime call.
