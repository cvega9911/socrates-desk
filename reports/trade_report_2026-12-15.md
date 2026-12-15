# DECISION 2026-12-15 — NO TRADE (5 slots maxed)

score.py decision output:
- equity $103,795.72, Day P/L 0.02%, not halted, 5 open positions (cap), open risk $2,010.67
- trading days since last A/B trade: 1

NO TRADE. Top candidate: SMH SHORT 10/10 (trend 2, rs 2, regime 2, rr 2, mom 1, vol 1) entry 411.69 stop 456.62 target 321.84 R:R 2.0. Failed: risk rule 2: max 5 open positions.

Would trade if: SMH SHORT opens (a slot frees) and SMH closes above its 10-day swing low with SPY below its 5-day low, i.e. one of the 5 open positions closes at its stop or target and the score is rerun on the new slate.

BLOCKED (all capped at max 5 open positions):
  SMH SHORT 10/10 (trend 2, rs 2, regime 2, rr 2, mom 1, vol 1) entry 411.69 stop 456.62 target 321.84 R:R 2.0 -> risk rule 2: max 5 open positions
  UUP LONG 10/10 (trend 2, rs 2, regime 2, rr 2, mom 1, vol 1) entry 30.33 stop 30.05 target 30.9 R:R 2.0 -> risk rule 2: max 5 open positions
  SPY SHORT 9/10 (trend 2, rs 2, regime 2, rr 2, mom 1, vol 0) entry 694.06 stop 717.2 target 647.78 R:R 2.0 -> risk rule 2: max 5 open positions
  XLK SHORT 9/10 (trend 2, rs 2, regime 2, rr 2, mom 1, vol 0) entry 152.42 stop 162.78 target 131.69 R:R 2.0 -> risk rule 2: max 5 open positions
  MSFT SHORT 9/10 (trend 2, rs 2, regime 2, rr 2, mom 1, vol 0) entry 429.59 stop 459.5 target 369.76 R:R 2.0 -> risk rule 2: max 5 open positions

SHADOW BOOK: none listed (empty).
CONTROL BASELINE: 5 random control entries logged automatically. 5 drawn.

No orders placed. No place.py calls made.