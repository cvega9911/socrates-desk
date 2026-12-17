"""Historical backtest of rules v1.0 (measurement only).

Replays the desk's own rules on past daily bars: every trading day, score all 31 symbols with the live scoring
code (desk.factors / levels / score / tier_for), enter at that day's open, walk each trade forward with the live
simulator (same stop/target/10-day rules), and run the live risk engine (5 positions, 2.5% open risk, 2 per theme,
one per symbol, quota rule). Then it asks the same question as the live review: does this beat random picks made
under the same rules?

It never places orders and never touches journal/. It only reads market data.

    .venv/bin/python scripts/backtest.py                 # 2016 to now, all 31 symbols
    .venv/bin/python scripts/backtest.py --etfs-only     # the 21 ETFs (no earnings or stock-picking hindsight)
    .venv/bin/python scripts/backtest.py --synthetic     # offline, random data: should show NO edge

What it cannot test (read the caveats in the report): Socrates' regime points (set to neutral 1 on every day, so
the top score is 9), the earnings blackout, the shortable check and the daily halt.
"""
import argparse
import datetime as dt
import json
import math
import random
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import desk as D  # noqa: E402
import trend_compare as TC  # noqa: E402

HORIZON = D.TIME_STOP_DAYS
REGIME_PTS = 1               # neutral: the backtest can't know what Socrates would have written
START_EQUITY = 100000.0
DEFAULT_COST_BPS = D.COST_BPS   # per side, on top of the 0.05% entry slip the live desk already assumes
DEFAULT_RANDOM = 200
VERIFY_SAMPLES = 300
CACHE = D.ROOT / ".cache"
FACTOR_KEYS = ("trend", "rs", "rr", "momentum", "volume")
BLOCK_EPOCH = dt.date(2016, 1, 4)     # a Monday; fortnight blocks for the significance tests


# ---------------------------------------------------------------- data
def fetch_frames(start, symbols, refresh=False):
    """Split-adjusted daily bars (the same adjustment the live scorer uses), completed bars only, cached on disk."""
    CACHE.mkdir(exist_ok=True)
    today = D.today_str()
    path = CACHE / f"backtest_bars_{start}_{today}.json"
    if path.exists() and not refresh:
        raw, feed = json.loads(path.read_text()), "cache"
    else:
        b = D.broker()
        raw = b.daily_bars(list(symbols), start + "T00:00:00Z", D.bars_end(), adjustment="split")
        feed = getattr(b, "bars_feed", "?")
        if all(raw.get(s) for s in symbols):      # never cache a download with a hole in it
            path.write_text(json.dumps(raw))
    today_d = dt.date.fromisoformat(today)
    frames, missing = {}, []
    for s in symbols:
        bars = raw.get(s) or []
        df = D.completed(D.bars_to_df(bars), today_d) if bars else None
        if df is None or df.empty:
            missing.append(s)
        else:
            frames[s] = df
    if missing:
        print("WARNING: no price bars came back for " + ", ".join(missing) + ". They are left out of this run.")
    return frames, feed


def fetch_total_return_closes(start, symbols, refresh=False):
    """Closes adjusted for splits AND dividends, for the slow trend comparison only (positions held for months)."""
    CACHE.mkdir(exist_ok=True)
    today = D.today_str()
    path = CACHE / f"backtest_closes_tr_{start}_{today}.json"
    if path.exists() and not refresh:
        raw = json.loads(path.read_text())
    else:
        raw = D.broker().daily_bars(list(symbols), start + "T00:00:00Z", D.bars_end(), adjustment="all")
        if all(raw.get(s) for s in symbols):
            path.write_text(json.dumps(raw))
    return closes_table({s: D.completed(D.bars_to_df(raw[s]), dt.date.fromisoformat(today))
                         for s in symbols if raw.get(s)})


def closes_table(frames):
    """{symbol: bars DataFrame} -> one close per day per symbol (DatetimeIndex rows)."""
    cols = {s: pd.Series(df["close"].astype(float).values, index=pd.to_datetime(df["date"]))
            for s, df in frames.items() if not df.empty}
    return pd.DataFrame(cols).sort_index()


def synthetic_frames(symbols, start="2016-01-01", end="2026-06-30", seed=11):
    """Random-walk OHLCV with a shared market factor. There is no edge in it by construction, so a correct
    backtest must NOT find one (the fastest check for look-ahead bugs)."""
    rng = np.random.default_rng(seed)
    dates = [d.date() for d in pd.bdate_range(start, end)]
    n = len(dates)
    common = rng.normal(0.0002, 0.009, size=n)
    out = {}
    for i, s in enumerate(symbols):
        beta = 0.4 + 0.9 * rng.random()
        r = beta * common + rng.normal(0, 0.012, size=n)
        close = (40 + 200 * rng.random()) * np.exp(np.cumsum(r))
        gap = rng.normal(0, 0.004, size=n)
        open_ = np.empty(n)
        open_[0] = close[0]
        open_[1:] = close[:-1] * np.exp(gap[1:])
        wig = np.abs(rng.normal(0, 0.006, size=(2, n)))
        high = np.maximum(open_, close) * np.exp(wig[0])
        low = np.minimum(open_, close) * np.exp(-wig[1])
        vol = np.exp(rng.normal(15 + i * 0.05, 0.4, size=n))
        out[s] = pd.DataFrame({"date": dates, "open": open_, "high": high, "low": low, "close": close, "volume": vol})
    return out


# ---------------------------------------------------------------- indicators (vectorised, checked against desk.factors)
def prepare(frames):
    P = {}
    for s, df in frames.items():
        df = df.reset_index(drop=True)
        o, h, l, c, v = (df[k].astype(float) for k in ("open", "high", "low", "close", "volume"))
        prev = c.shift(1)
        tr = pd.concat([h - l, (h - prev).abs(), (l - prev).abs()], axis=1).max(axis=1)
        P[s] = {
            "df": df, "dates": list(df["date"]), "pos": {d: i for i, d in enumerate(df["date"])},
            "o": o.values, "h": h.values, "l": l.values, "c": c.values,
            "sma20": c.rolling(20).mean().values, "sma50": c.rolling(50).mean().values,
            "ret20": (c / c.shift(20) - 1).values, "ret5": (c / c.shift(5) - 1).values,
            "vol_ok": (v >= v.rolling(20).mean()).values, "atr": tr.rolling(14).mean().values,
            "low10": l.rolling(10).min().values, "high10": h.rolling(10).max().values,
            "high20": h.rolling(20).max().values, "low20": l.rolling(20).min().values,
            "high60": h.rolling(60).max().values, "low60": l.rolling(60).min().values,
        }
    return P


def factors_at(p, j, spy_ret20):
    """desk.factors for the completed bars up to and including index j."""
    return {"close": float(p["c"][j]), "sma20": float(p["sma20"][j]), "sma50": float(p["sma50"][j]),
            "ret20": float(p["ret20"][j]), "ret5": float(p["ret5"][j]), "rs": float(p["ret20"][j]) - spy_ret20,
            "vol_ok": bool(p["vol_ok"][j]), "atr": float(p["atr"][j]),
            "low10": float(p["low10"][j]), "high10": float(p["high10"][j]), "high20": float(p["high20"][j]),
            "low20": float(p["low20"][j]), "high60": float(p["high60"][j]), "low60": float(p["low60"][j])}


def entry_at_open(p, i, direction):
    o = float(p["o"][i])
    return round(o * (1 + D.ENTRY_SLIP), 2) if direction == "long" else round(o * (1 - D.ENTRY_SLIP), 2)


def sim(p, i0, direction, entry, stop, target, horizon=HORIZON):
    """desk.simulate_path starting ON the entry bar i0 (the trade is entered at that bar's open). Returns
    (R, reason, exit_index) or None if the data ends first."""
    o, h, l, c = p["o"], p["h"], p["l"], p["c"]
    n = len(c)
    last = min(n, i0 + horizon)
    for i in range(i0, last):
        if direction == "long":
            hit_stop, hit_tgt = l[i] <= stop, h[i] >= target
            fill = float(o[i]) if o[i] <= stop else stop
        else:
            hit_stop, hit_tgt = h[i] >= stop, l[i] <= target
            fill = float(o[i]) if o[i] >= stop else stop
        if hit_stop:
            return D.r_multiple(direction, entry, stop, fill), "stop", i
        if hit_tgt:
            return D.r_multiple(direction, entry, stop, target), "target", i
    if last - i0 < horizon:
        return None
    return D.r_multiple(direction, entry, stop, float(c[last - 1])), "time", last - 1


# ---------------------------------------------------------------- candidates
def build_candidates(P, symbols, cost_bps):
    """One row per (decision day, symbol, direction). Decision day d uses only bars dated before d for the score,
    and d's opening price for the entry: nothing from the future."""
    spy = P["SPY"]
    days = spy["dates"]
    rows = []
    for k in range(D.MIN_BARS, len(days)):
        d, prev = days[k], days[k - 1]
        spy_ret20 = float(spy["ret20"][k - 1])
        for s in symbols:
            p = P.get(s)
            if p is None:
                continue
            j = p["pos"].get(prev)
            if j is None or j < D.MIN_BARS - 1 or j + 1 >= len(p["dates"]) or p["dates"][j + 1] != d:
                continue          # stale or missing bar: the live scorer skips the symbol too
            f = factors_at(p, j, spy_ret20)
            for direction in ("long", "short"):
                e = entry_at_open(p, j + 1, direction)
                stop, target, rr = D.levels(f, e, direction)
                total, br = D.score(f, direction, REGIME_PTS, rr, is_spy=(s == "SPY"))
                res = sim(p, j + 1, direction, e, stop, target)
                wide_stop = D.buffered_stop(direction, e, stop)
                wide = sim(p, j + 1, direction, e, wide_stop, target)
                row = {"k": k, "date": d, "symbol": s, "direction": direction, "theme": D.THEME_OF.get(s),
                       "score": total, "rr": rr, "tier": D.tier_for(total, rr), "entry": e, "stop": stop,
                       "target": target, "pullback": D.pullback_point(f, direction)}
                row.update({x: br[x] for x in FACTOR_KEYS})
                row["regime"] = br["regime"]
                if res is None:
                    row.update({"R": np.nan, "reason": None, "exit_k": None})
                else:
                    c_r = D.cost_r(e, stop, cost_bps)
                    row.update({"R_gross": res[0], "R": res[0] - c_r, "reason": res[1],
                                "exit_k": spy["pos"].get(p["dates"][res[2]], k + HORIZON - 1)})
                row["R_wide"] = (wide[0] - D.cost_r(e, wide_stop, cost_bps)) if wide else np.nan
                rows.append(row)
    df = pd.DataFrame(rows)
    df["R_gross"] = df.get("R_gross", np.nan)
    return df


def verify(P, symbols, n=VERIFY_SAMPLES, seed=3):
    """Recompute random samples with the live desk functions (desk.factors on a bar slice, desk.simulate_path) and
    stop if anything differs. Proves the fast version is the live rules, not a lookalike."""
    rng = random.Random(seed)
    spy = P["SPY"]
    checked = 0
    for _ in range(n * 5):
        if checked >= n:
            break
        s = rng.choice(symbols)
        p = P.get(s)
        if p is None or len(p["dates"]) < D.MIN_BARS + HORIZON + 2:
            continue
        j = rng.randrange(D.MIN_BARS - 1, len(p["dates"]) - HORIZON - 1)
        k = spy["pos"].get(p["dates"][j])
        if k is None:
            continue
        hist = p["df"].iloc[: j + 1]
        spy_hist = spy["df"].iloc[: k + 1]
        live = D.factors(hist, D.ret(spy_hist, 20))
        fast = factors_at(p, j, float(spy["ret20"][k]))
        for key, val in live.items():
            if isinstance(val, bool):
                ok = val == fast[key]
            else:
                ok = math.isclose(val, fast[key], rel_tol=1e-9, abs_tol=1e-9)
            if not ok:
                raise SystemExit(f"SELF-CHECK FAILED: {s} {p['dates'][j]} factor {key}: live {val} vs backtest "
                                 f"{fast[key]}. Do not trust these results; tell Chris.")
        for direction in ("long", "short"):
            e = entry_at_open(p, j + 1, direction)
            a = D.levels(live, e, direction)
            if a != D.levels(fast, e, direction):
                raise SystemExit(f"SELF-CHECK FAILED: {s} {p['dates'][j]} levels differ. Tell Chris.")
            live_res = D.simulate_path(p["df"], direction, e, a[0], a[1], p["dates"][j])
            fast_res = sim(p, j + 1, direction, e, a[0], a[1])
            if (live_res is None) != (fast_res is None) or (live_res and live_res != fast_res[:2]):
                raise SystemExit(f"SELF-CHECK FAILED: {s} {p['dates'][j]} {direction} simulation: live {live_res} vs "
                                 f"backtest {fast_res}. Tell Chris.")
        checked += 1
    return checked


# ---------------------------------------------------------------- portfolio (the live risk engine, replayed)
def run_portfolio(cands, n_days, mode="strategy", seed=0):
    """mode 'strategy': the live plan (best direction per symbol, sorted by score, tiers A/B, quota rule).
    mode 'random': random symbol order and random direction, score ignored, every pick sized like a tier A trade,
    same R:R gate and the same risk limits (the backtest version of the control group)."""
    rng = random.Random(f"backtest|{seed}")
    by_day = {k: g for k, g in cands.groupby("k", sort=True)}
    equity = START_EQUITY
    openpos, trades, curve = [], [], []
    first_k = min(by_day) if by_day else 0
    last_ab = first_k
    for k in range(first_k, n_days):
        still = []
        for p in openpos:
            if p["exit_k"] < k:
                equity += p["pnl"]
            else:
                still.append(p)
        openpos = still
        curve.append(equity)
        g = by_day.get(k)
        if g is None:
            continue
        st = {"n": len(openpos), "risk": sum(p["risk"] for p in openpos),
              "theme": {}, "busy": {p["symbol"] for p in openpos}}
        for p in openpos:
            st["theme"][p["theme"]] = st["theme"].get(p["theme"], 0) + 1

        def check(c, tier):
            if st["n"] >= D.MAX_POSITIONS:
                return "rule2"
            shares = D.size(equity, D.RISK_PCT[tier], c["entry"], c["stop"])
            risk = round(shares * abs(c["entry"] - c["stop"]), 2)
            if st["risk"] + risk > equity * D.MAX_OPEN_RISK_PCT:
                return "rule3"
            if st["theme"].get(c["theme"], 0) >= D.MAX_PER_THEME:
                return "rule4"
            if c["symbol"] in st["busy"]:
                return "rule5"
            if shares < 1:
                return "rule6"
            c["_risk"] = risk
            return None

        def commit(c, tier, quota=False):
            st["n"] += 1
            st["risk"] += c["_risk"]
            st["theme"][c["theme"]] = st["theme"].get(c["theme"], 0) + 1
            st["busy"].add(c["symbol"])
            pnl = c["R"] * c["_risk"]
            openpos.append({"symbol": c["symbol"], "theme": c["theme"], "risk": c["_risk"],
                            "exit_k": c["exit_k"], "pnl": pnl})
            trades.append({"date": str(c["date"]), "symbol": c["symbol"], "direction": c["direction"], "tier": tier,
                           "quota": quota, "score": c["score"], "rr": c["rr"], "R_gross": c["R_gross"], "R": c["R"],
                           "reason": c["reason"], "risk": c["_risk"], "pnl": round(pnl, 2)})

        if mode == "strategy":
            best = {}
            for c in g.to_dict("records"):
                b0 = best.get(c["symbol"])
                if b0 is None or (c["score"], c["rr"]) > (b0["score"], b0["rr"]):
                    best[c["symbol"]] = c
            order = sorted(best.values(), key=lambda c: (c["score"], c["rr"]), reverse=True)
            planned = False
            for c in order:
                if c["tier"] in ("A", "B"):
                    c["_why"] = check(c, c["tier"])
                    if c["_why"] is None:
                        commit(c, c["tier"])
                        planned = True
                else:
                    c["_why"] = "shadow"
            if planned:
                last_ab = k
            elif k - last_ab >= D.QUOTA_DAYS:
                for c in order:
                    if c["score"] >= D.QUOTA_MIN_SCORE and c["rr"] >= D.MIN_RR and c["_why"] in ("shadow", "rule3"):
                        if check(c, "B") is None:
                            commit(c, "B", quota=True)
                            last_ab = k
                            break
        else:
            pairs = {}
            for c in g.to_dict("records"):
                pairs.setdefault(c["symbol"], {})[c["direction"]] = c
            syms = sorted(pairs)
            rng.shuffle(syms)
            for s in syms:
                c = pairs[s].get(rng.choice(["long", "short"]))
                if c is None or c["rr"] < D.MIN_RR:
                    continue
                if check(c, "A") is None:
                    commit(c, "A")
    for p in openpos:
        equity += p["pnl"]
    curve.append(equity)
    return trades, curve


def summarize(trades, curve, years):
    if not trades:
        return {"n": 0}
    R = np.array([t["R"] for t in trades])
    Rg = np.array([t["R_gross"] for t in trades])
    eq = np.array(curve)
    peak = np.maximum.accumulate(eq)
    end = eq[-1]
    return {"n": len(trades), "avg_R": float(R.mean()), "avg_R_gross": float(Rg.mean()), "win": float((R > 0).mean()),
            "total_R": float(R.sum()), "end_equity": float(end),
            "cagr": float((end / START_EQUITY) ** (1 / years) - 1) if years > 0 and end > 0 else float("nan"),
            "max_dd": float(((eq - peak) / peak).min()),
            "targets": sum(t["reason"] == "target" for t in trades), "stops": sum(t["reason"] == "stop" for t in trades),
            "times": sum(t["reason"] == "time" for t in trades)}


# ---------------------------------------------------------------- score study (is a higher score worth more?)
def block_of(d):
    return (d - BLOCK_EPOCH).days // 14


def daily_ic(df, col):
    """Per-day correlation between a score and the net R that followed, across symbols."""
    out = []
    for d, g in df.groupby("date"):
        x, y = g[col].values.astype(float), g["R"].values.astype(float)
        if len(g) >= 5 and x.std() > 0 and y.std() > 0:
            out.append((d, float(np.corrcoef(x, y)[0, 1])))
    return out


def block_test(ic, n_flip=20000, seed=5):
    """Average the daily ICs within fixed fortnights (10-day outcomes overlap, fortnights barely do), then a sign-flip
    test across fortnights. Returns (mean IC, number of blocks, two-sided p)."""
    if not ic:
        return float("nan"), 0, float("nan")
    blocks = {}
    for d, v in ic:
        blocks.setdefault(block_of(d), []).append(v)
    m = np.array([np.mean(v) for v in blocks.values()])
    obs = m.mean()
    rng = np.random.default_rng(seed)
    flips = rng.choice([-1.0, 1.0], size=(n_flip, len(m)))
    null = (flips * m).mean(axis=1)
    p = (np.sum(np.abs(null) >= abs(obs)) + 1) / (n_flip + 1)
    return float(obs), len(m), float(p)


def best_per_symbol(cands):
    c = cands.dropna(subset=["R"]).sort_values(["k", "symbol", "score", "rr"], ascending=[True, True, False, False])
    return c.drop_duplicates(["k", "symbol"], keep="first")


def fmt_r(x):
    return "n/a" if x is None or (isinstance(x, float) and math.isnan(x)) else f"{x:+.3f}R"


def bucket_table(df, col, label):
    L = [f"| {label} | candidates | avg net R | win rate |", "|---|---|---|---|"]
    for v, g in df.groupby(col):
        L.append(f"| {v} | {len(g)} | {g['R'].mean():+.3f} | {(g['R'] > 0).mean():.0%} |")
    return L


# ---------------------------------------------------------------- report
def v1_daily_returns(days, first_k, last_k, curve):
    """v1.0's paper equity as daily returns (the curve has one value per day from first_k, plus a final one)."""
    idx = pd.to_datetime([days[k] for k in range(first_k, last_k + 1)])
    eq = pd.Series(curve[:len(idx)], index=idx)
    return eq.pct_change().dropna()


def trend_section(args, frames, days, first_k, last_k, curve):
    etfs = [s for s in D.ETFS]
    if args.synthetic:
        px = closes_table({s: frames[s] for s in etfs if s in frames})
    else:
        px = fetch_total_return_closes(args.start, etfs, args.refresh)
    if "SPY" not in px:
        return ["## 2b. Comparison: slow trend following", "", "Skipped: no SPY closes.", ""], []
    rows, start, end = TC.compare(px, args.cost_bps, v1_daily_returns(days, first_k, last_k, curve),
                                  px["SPY"].pct_change().dropna())
    return TC.report_lines(rows, start, end, args.cost_bps), rows


def run(args):
    symbols = list(D.ETFS) if args.etfs_only else list(D.UNIVERSE)
    if "SPY" not in symbols:
        symbols.insert(0, "SPY")
    if args.synthetic:
        frames, feed = synthetic_frames(symbols), "synthetic"
    else:
        frames, feed = fetch_frames(args.start, symbols, args.refresh)
    if "SPY" not in frames:
        raise SystemExit("No SPY bars: cannot run. Check Alpaca data access.")
    P = prepare(frames)
    checked = verify(P, [s for s in symbols if s in P], args.verify)
    print(f"Self-check passed: {checked} random samples match the live scoring and simulation code.", flush=True)
    cands = build_candidates(P, symbols, args.cost_bps)
    days = P["SPY"]["dates"]
    last_k = len(days) - HORIZON            # decision days whose full 10-day outcome is known
    cands = cands[(cands["k"] < last_k)].dropna(subset=["R"]).reset_index(drop=True)
    if cands.empty:
        raise SystemExit("Not enough history to backtest.")
    k0, k1 = int(cands["k"].min()), int(cands["k"].max())
    years = (days[k1] - days[k0]).days / 365.25
    print(f"{len(cands):,} candidate trades over {k1 - k0 + 1:,} trading days "
          f"({days[k0]} to {days[k1]}). Running the portfolio...", flush=True)

    strat_trades, strat_curve = run_portfolio(cands, k1 + 1, "strategy")
    S = summarize(strat_trades, strat_curve, years)
    rand = []
    for i in range(args.random):
        t, c = run_portfolio(cands, k1 + 1, "random", seed=i)
        rand.append(summarize(t, c, years))
        if args.random >= 20 and (i + 1) % max(1, args.random // 4) == 0:
            print(f"  random portfolios: {i + 1}/{args.random}", flush=True)
    ravg = np.array([r["avg_R"] for r in rand if r["n"]])
    rcagr = np.array([r["cagr"] for r in rand if r["n"]])
    pct = float((ravg < S["avg_R"]).mean()) if len(ravg) and S["n"] else float("nan")
    p_one = float((np.sum(ravg >= S["avg_R"]) + 1) / (len(ravg) + 1)) if len(ravg) and S["n"] else float("nan")

    spy_c = P["SPY"]["c"]
    spy_ret = float(spy_c[k1] / spy_c[k0] - 1)
    spy_cagr = (1 + spy_ret) ** (1 / years) - 1 if years > 0 else float("nan")

    trend_L, trend_rows = trend_section(args, frames, days, int(cands["k"].min()), k1, strat_curve)

    bp = best_per_symbol(cands)
    bp = bp.assign(score_pullback=bp["score"] - bp["momentum"] + bp["pullback"])
    ic_cur = block_test(daily_ic(bp, "score"))
    ic_alt = block_test(daily_ic(bp, "score_pullback"))
    split_k = k0 + int(0.7 * (k1 - k0))
    early, late = bp[bp["k"] <= split_k], bp[bp["k"] > split_k]
    st_df = pd.DataFrame(strat_trades)

    today = D.today_str()
    tag = "synthetic" if args.synthetic else ("etfs" if args.etfs_only else "all")
    L = [f"# Backtest of rules {D.RULES_VERSION}: {tag}, {days[k0]} to {days[k1]}",
         "",
         f"Run {today}. Data: {feed} daily bars, split-adjusted. {len(symbols)} symbols. Costs {args.cost_bps:g} bps per "
         f"side on top of the live 0.05% entry slip. Regime points fixed at neutral (1), so the top score is 9. "
         f"Self-check: {checked} samples matched the live code exactly.",
         ""]
    if args.synthetic:
        L += ["**Synthetic run: random-walk data with no edge in it. Anything that looks like an edge below is a bug "
              "or luck.**", ""]
    L += ["## 1. The verdict: v1.0 vs random picks under the same rules", "",
          f"- v1.0 portfolio: {S.get('n', 0)} trades, average **{fmt_r(S.get('avg_R'))}** net per trade "
          f"({fmt_r(S.get('avg_R_gross'))} before costs), win rate {S.get('win', 0):.0%}.",
          f"- {len(ravg)} random portfolios (random symbol and direction, same entry, stops, targets, 10-day exit, "
          f"R:R gate and risk limits): median **{fmt_r(float(np.median(ravg)) if len(ravg) else None)}** per trade, "
          f"middle 90% from {fmt_r(float(np.percentile(ravg, 5)) if len(ravg) else None)} to "
          f"{fmt_r(float(np.percentile(ravg, 95)) if len(ravg) else None)}.",
          f"- v1.0 beat {pct:.0%} of random portfolios (one-sided p = {p_one:.3f}).",
          "- Read it as: below about 95% (p above 0.05) means no evidence the score picks better than chance. "
          "Above 95% is evidence for the five mechanical factors only, on this stretch of history.",
          "",
          "## 2. What the money would have looked like (paper, $100,000 start)", "",
          f"- v1.0: ending equity ${S.get('end_equity', START_EQUITY):,.0f}, {S.get('cagr', float('nan')):+.1%} a year, "
          f"worst drawdown {S.get('max_dd', 0):.1%}. Exits: {S.get('targets', 0)} targets, {S.get('stops', 0)} stops, "
          f"{S.get('times', 0)} time stops.",
          f"- Random portfolios: median {float(np.median(rcagr)) if len(rcagr) else float('nan'):+.1%} a year "
          "(every random pick sized like a tier A trade).",
          f"- SPY buy-and-hold over the same days: {spy_ret:+.0%} total, {spy_cagr:+.1%} a year. Not a fair race: the "
          "desk risks under 2.5% of the account at a time and is long and short, so it should be judged on R.",
          ""]
    L += trend_L
    if len(st_df):
        st_df["year"] = st_df["date"].str[:4]
        L += ["## 3. v1.0 trades by year (does it hold up in different markets?)", "",
              "| Year | trades | avg net R | win rate | total R |", "|---|---|---|---|---|"]
        for y, g in st_df.groupby("year"):
            L.append(f"| {y} | {len(g)} | {g['R'].mean():+.3f} | {(g['R'] > 0).mean():.0%} | {g['R'].sum():+.1f} |")
        L += ["", "| Side / tier | trades | avg net R | win rate |", "|---|---|---|---|"]
        for lab, g in list(st_df.groupby("direction")) + list(st_df.groupby("tier")):
            L.append(f"| {lab} | {len(g)} | {g['R'].mean():+.3f} | {(g['R'] > 0).mean():.0%} |")
        L.append("")
    L += ["## 4. Score study: does a higher score lead to better results? (all candidates, best side per symbol)", ""]
    L += bucket_table(bp, "score", "Score")
    L += ["",
          f"- Score vs net R, averaged per day then per fortnight: correlation {ic_cur[0]:+.4f} over {ic_cur[1]} "
          f"fortnights, two-sided p = {ic_cur[2]:.3f}.",
          f"- First 70% of days: avg {fmt_r(early['R'].mean())}, correlation {block_test(daily_ic(early, 'score'))[0]:+.4f}. "
          f"Last 30%: avg {fmt_r(late['R'].mean())}, correlation {block_test(daily_ic(late, 'score'))[0]:+.4f}. "
          "A real edge should show up in both halves.",
          "", "Each factor on its own:", ""]
    for fk in FACTOR_KEYS:
        L += bucket_table(bp, fk, fk)
        L.append("")
    L += ["## 5. The two open questions from review section 5d", "",
          f"- **Momentum vs pullback:** momentum point 1: {fmt_r(bp[bp['momentum'] == 1]['R'].mean())} "
          f"(n={int((bp['momentum'] == 1).sum())}); pullback point 1: {fmt_r(bp[bp['pullback'] == 1]['R'].mean())} "
          f"(n={int((bp['pullback'] == 1).sum())}). Score with pullback instead of momentum: correlation "
          f"{ic_alt[0]:+.4f}, p = {ic_alt[2]:.3f} (current score {ic_cur[0]:+.4f}).",
          f"- **Stops 25% wider:** current stops {fmt_r(bp['R'].mean())} per candidate, wider stops "
          f"{fmt_r(bp['R_wide'].mean())} (each net of costs, measured on its own risk).",
          "",
          "## 6. Caveats (read before trusting any number above)", "",
          "- Socrates' regime points are not tested: every day is scored neutral. This tests the five mechanical "
          "factors only.",
          "- No earnings blackout (past earnings dates aren't available here), no shortable check, no daily halt. "
          "`--etfs-only` removes the earnings problem.",
          "- The 31 symbols were chosen in 2026. Stocks like NVDA and AVGO are in the list because they won, which "
          "flatters longs in the all-symbol run (survivorship bias). The ETF-only run is the fairer one.",
          "- Entry is the day's opening price plus the live 0.05% slip; the live desk enters around 10:15.",
          "- Bars are split-adjusted, not dividend-adjusted (same as live): a dividend shows up as a price drop, which "
          "flatters shorts on TLT, IEF, XLU and other dividend payers slightly.",
          "- Same-day stop and target counts as a stop; a gap through the stop fills at the open.",
          "- This is one stretch of history. Edges fade, and past results do not promise future ones. A pass here "
          "makes the live test worth continuing; it doesn't replace it.",
          ""]
    out = D.REPORTS / f"backtest_{today}_{tag}.md"
    D.REPORTS.mkdir(parents=True, exist_ok=True)
    D.atomic_write(out, "\n".join(L) + "\n")
    if len(st_df):
        st_df.drop(columns=["year"]).to_csv(D.REPORTS / f"backtest_{today}_{tag}_trades.csv", index=False)
    print("\n".join(L[:16]))
    for r in trend_rows:
        if r["key"] in ("tsmom12", "blend", "long12", "v1", "spy"):
            print(f"  {r['label']:<45s} Sharpe {r['sharpe']:+.2f}  {r['cagr']:+.1%} a year  worst drawdown {r['maxdd']:.0%}")
    print(f"\nFull report: {out.relative_to(D.ROOT)}")
    return {"strategy": S, "random_avg": ravg, "pct": pct, "p": p_one, "ic": ic_cur, "ic_alt": ic_alt,
            "cands": cands, "report": out}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Historical backtest of rules v1.0 (measurement only, never trades).")
    ap.add_argument("--start", default="2016-01-01", help="first date of data to download (default 2016-01-01)")
    ap.add_argument("--cost-bps", type=float, default=DEFAULT_COST_BPS, help="cost per side in basis points (default 5)")
    ap.add_argument("--etfs-only", action="store_true", help="only the 21 ETFs")
    ap.add_argument("--random", type=int, default=DEFAULT_RANDOM, help="random portfolios to compare against (default 200)")
    ap.add_argument("--synthetic", action="store_true", help="offline random data; should show no edge")
    ap.add_argument("--refresh", action="store_true", help="download the bars again instead of using the cache")
    ap.add_argument("--verify", type=int, default=VERIFY_SAMPLES, help="samples checked against the live code")
    return run(ap.parse_args(argv))


if __name__ == "__main__":
    main()
