"""Comparison only: trend following done the way the research does it, on the desk's 21 ETFs.

This never trades and is not part of the rules. backtest.py runs it next to v1.0 to answer one question: does a slow
trend strategy (monthly rebalance, no stops, every ETF sized to the same risk) beat v1.0's 10-day version of trend?

Rules come straight from the papers, with no tuning on this data:
- 12-month time series momentum: long if the past 12 months were up, short if down, each ETF sized to 40% annual
  volatility (exponentially weighted, centre of mass 60 days), equal weight across ETFs, rebalanced at each month end.
  Moskowitz, Ooi & Pedersen (2012).
- 1/3/12-month blend: the average of the three signals. Hurst, Ooi & Pedersen (2017), "A Century of Evidence on
  Trend-Following Investing".
- Long only: the 12-month signal, but cash instead of a short.
Long/short versions are capped at 2x gross exposure (an overnight margin account), long only at 1x. Costs are charged
on every dollar traded. Prices include dividends, because these positions are held for months.
"""
import numpy as np
import pandas as pd

INST_VOL = 0.40
VOL_COM = 60
VOL_PPY = 261
MAX_GROSS = {"tsmom12": 2.0, "blend": 2.0, "long12": 1.0}
LABELS = {
    "tsmom12": "Trend 12m, long and short (Moskowitz 2012)",
    "blend": "Trend 1/3/12m blend (Hurst 2017)",
    "long12": "Trend 12m, long only (cash when down)",
    "ew": "Buy and hold, 21 ETFs equal weight",
}


def ewm_vol(rets):
    """Annualised volatility known at each close (uses that day's return and earlier)."""
    return np.sqrt(rets.ewm(com=VOL_COM, min_periods=VOL_COM).var(bias=True) * VOL_PPY)


def month_end_rows(index):
    """Row numbers of the last trading day of each month (a month counts only once the next month has started)."""
    idx = pd.DatetimeIndex(index)
    return [i for i in range(len(idx) - 1) if idx[i].month != idx[i + 1].month]


def past_return(px, i, months):
    """Return of each column from the last close on or before (date i - months) to the close on day i."""
    idx = px.index
    ref = idx[i] - pd.DateOffset(months=months)
    j = idx.searchsorted(ref, side="right") - 1
    if j < 0:
        return pd.Series(np.nan, index=px.columns)
    return px.iloc[i] / px.iloc[j] - 1.0


def targets(px, kind):
    """{row: weights} decided at each month-end close, using only prices up to and including that close."""
    rets = px.pct_change()
    vol = ewm_vol(rets)
    out = {}
    for i in month_end_rows(px.index):
        r12 = past_return(px, i, 12)
        if kind == "tsmom12":
            sig = np.sign(r12)
        elif kind == "blend":
            sig = (np.sign(past_return(px, i, 1)) + np.sign(past_return(px, i, 3)) + np.sign(r12)) / 3.0
            sig[r12.isna()] = np.nan
        elif kind == "long12":
            sig = (r12 > 0).astype(float)
            sig[r12.isna()] = np.nan
        elif kind == "ew":
            sig = pd.Series(1.0, index=px.columns)
            sig[px.iloc[i].isna()] = np.nan
        else:
            raise ValueError(kind)
        if kind == "ew":
            w = sig
        else:
            w = sig * (INST_VOL / vol.iloc[i])
        w = w.replace([np.inf, -np.inf], np.nan)
        n = int(w.notna().sum())
        if n == 0:
            continue
        w = (w / n).fillna(0.0)
        gross = float(w.abs().sum())
        cap = MAX_GROSS.get(kind, 1.0)
        if gross > cap:
            w = w * (cap / gross)
        out[i] = w.values.astype(float)
    return out


def run_weights(px, tg, cost_bps):
    """Hold each month's weights (letting them drift with prices) and charge cost_bps per unit traded.
    Returns (daily net returns from the first rebalance on, average annual turnover, average gross exposure)."""
    R = px.pct_change().fillna(0.0).values
    n = len(px)
    w = np.zeros(px.shape[1])
    out = np.zeros(n)
    traded, gross = 0.0, []
    cost = cost_bps / 1e4
    for i in range(n):
        if i in tg:
            new = tg[i]
            t = float(np.abs(new - w).sum())
            traded += t
            out[i] -= t * cost
            w = new.copy()
        gross.append(float(np.abs(w).sum()))
        if i + 1 < n:
            r = R[i + 1]
            pr = float(w @ r)
            out[i + 1] += pr
            if 1 + pr > 1e-9:
                w = w * (1 + r) / (1 + pr)
    if not tg:
        return pd.Series(dtype=float), float("nan"), float("nan")
    first = min(tg)
    ser = pd.Series(out, index=px.index).iloc[first:]
    years = max(len(ser) / 252, 1e-9)
    return ser, traded / years, float(np.mean(gross[first:]))


def perf(daily):
    """CAGR, volatility, Sharpe and worst drawdown, from month-end equity (so a curve that books trades when they
    close compares fairly with one marked every day). Sharpe uses a zero cash rate."""
    d = pd.Series(daily).dropna()
    if len(d) < 60:
        return {"cagr": float("nan"), "vol": float("nan"), "sharpe": float("nan"), "maxdd": float("nan")}
    eq = (1 + d).cumprod()
    m = eq.groupby([eq.index.year, eq.index.month]).last()
    mr = m.pct_change().dropna()
    years = (d.index[-1] - d.index[0]).days / 365.25
    sd = float(mr.std())
    dd = float((eq / eq.cummax() - 1).min())
    return {"cagr": float(eq.iloc[-1] ** (1 / years) - 1) if years > 0 else float("nan"),
            "vol": sd * np.sqrt(12), "sharpe": float(mr.mean() / sd * np.sqrt(12)) if sd > 0 else float("nan"),
            "maxdd": dd}


def yearly(daily):
    d = pd.Series(daily).dropna()
    return (1 + d).groupby(d.index.year).prod() - 1


def compare(px, cost_bps, v1_daily, spy_daily):
    """px: total-return closes (DatetimeIndex rows, one column per ETF). v1_daily / spy_daily: daily returns.
    Every line is measured on the same window: from the first month the 12-month signal exists."""
    lines = {}
    for kind in ("tsmom12", "blend", "long12", "ew"):
        ser, turn, gross = run_weights(px, targets(px, kind), cost_bps)
        lines[kind] = {"daily": ser, "turnover": turn, "gross": gross}
    start = lines["tsmom12"]["daily"].index[0] if len(lines["tsmom12"]["daily"]) else None
    end = min(s.index[-1] for s in [v["daily"] for v in lines.values()] + [v1_daily, spy_daily] if len(s))
    rows = []
    def clip(s):
        return s[(s.index > start) & (s.index <= end)] if start is not None else s.iloc[0:0]
    for kind, v in lines.items():
        s = clip(v["daily"])
        rows.append({"key": kind, "label": LABELS[kind], "daily": s, "turnover": v["turnover"], "gross": v["gross"],
                     **perf(s)})
    for key, label, s in (("v1", "Rules v1.0 (this backtest)", v1_daily), ("spy", "SPY buy and hold", spy_daily)):
        s = clip(s)
        rows.append({"key": key, "label": label, "daily": s, "turnover": float("nan"), "gross": float("nan"), **perf(s)})
    return rows, start, end


def report_lines(rows, start, end, cost_bps):
    def pc(x, sign=True):
        return "n/a" if x is None or x != x else (f"{x:+.1%}" if sign else f"{x:.1%}")
    def num(x, f="{:.2f}"):
        return "n/a" if x is None or x != x else f.format(x)
    if start is None:
        return ["## 2b. Comparison: slow trend following on the same 21 ETFs", "",
                "Not enough history for a 12-month signal, so this comparison was skipped.", ""]
    L = ["## 2b. Comparison: slow trend following on the same 21 ETFs (never trades)", "",
         "Trend was the one v1.0 factor that held up, but the research behind it holds positions for months, with no "
         "tight stops. These lines run that version, rules taken straight from the papers with nothing tuned on this "
         f"data, at the same cost ({cost_bps:g} bps per side on every dollar traded). Prices include dividends here. "
         f"Window: {start.date()} to {end.date()} (the 12-month signal needs a year of history first), the same for "
         "every line.", "",
         "| Strategy | per year (CAGR) | volatility | Sharpe | worst drawdown | traded / yr | avg exposure |",
         "|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['label']} | {pc(r['cagr'])} | {pc(r['vol'], False)} | {num(r['sharpe'])} | {pc(r['maxdd'])} | "
                 f"{num(r['turnover'], '{:.1f}x')} | {num(r['gross'], '{:.2f}x')} |")
    years = sorted(set().union(*[set(yearly(r["daily"]).index) for r in rows if len(r["daily"])]))
    keys = [r for r in rows if r["key"] in ("tsmom12", "blend", "long12", "v1", "spy")]
    L += ["", "By year:", "", "| Year | " + " | ".join(r["label"].split(" (")[0] for r in keys) + " |",
          "|---" * (len(keys) + 1) + "|"]
    ys = {r["key"]: yearly(r["daily"]) for r in keys}
    for y in years:
        L.append(f"| {y} | " + " | ".join(pc(ys[r['key']].get(y)) for r in keys) + " |")
    L += ["",
          "- Compare on Sharpe (return per unit of risk) more than on yearly return: the lines carry very different "
          "amounts of risk. A Sharpe of 0.5 or more held for a decade is good for a single strategy.",
          "- Long/short trend is capped at 2x exposure (what a margin account allows overnight), long only at 1x. "
          "Cash earns nothing here; real cash earns T-bill interest, so long only is understated.",
          "- v1.0's equity books each trade when it closes and uses split-adjusted prices, same as section 2.",
          "- This is a benchmark, not a proposal. Switching the desk to it would be a new experiment with its own "
          "frozen rules and its own live test.",
          ""]
    return L
