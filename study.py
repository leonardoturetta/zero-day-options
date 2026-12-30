"""Did daily-expiring S&P 500 options make the market swing more?

Cboe filled the S&P 500 options week in steps, so each launch is a natural
experiment: some weekdays gained same-day-expiry options, others did not.
    Wednesday  first listed 23 Feb 2016
    Monday     first listed 15 Aug 2016
    Tuesday    first listed 18 Apr 2022
    Thursday   first listed 11 May 2022
The test compares the weekdays inside the same week, before and after, and
takes away what mid-cap stocks (MDY) did on the same days.
"""
import json

import numpy as np
import pandas as pd

from yahoo import load

LAST_DAY = "2026-12-29"
MON, TUE, WED, THU = 0, 1, 2, 3


def log_range(name):
    """Log of the day's high-to-low range, a standard daily volatility measure."""
    d = load(name).loc[:LAST_DAY]
    return np.log(np.log(d.high / d.low).clip(lower=1e-5))


def weekly_gap(series, treated, drop=()):
    """Treated weekdays minus the other weekdays, one number per week."""
    d = series[~series.index.day_of_week.isin(drop)]
    group = np.where(d.index.day_of_week.isin(treated), "treated", "other")
    table = d.groupby([d.index.to_period("W"), group]).mean().unstack().dropna()
    gap = table["treated"] - table["other"]
    gap.index = gap.index.start_time
    return gap


def compare(gap, launch, start, end, skip_weeks=4):
    """Average gap after the launch minus before, leaving out the weeks around it."""
    launch, skip = pd.Timestamp(launch), pd.Timedelta(weeks=skip_weeks)
    before, after = gap.loc[start:launch - skip], gap.loc[launch + skip:end]
    change = after.mean() - before.mean()
    se = (before.var() / len(before) + after.var() / len(after)) ** 0.5
    pct = lambda x: round((float(np.exp(x)) - 1) * 100, 1)
    return {"change_pct": pct(change), "low": pct(change - 1.96 * se), "high": pct(change + 1.96 * se), "t": round(float(change / se), 2),
            "smallest_findable_pct": pct(2.8 * se), "weeks_before": len(before), "weeks_after": len(after)}


def placebos(gap, years=4):
    """The same test on made-up launch dates, all ending before any real launch of Tuesday or Thursday."""
    span = pd.DateOffset(years=years)
    dates = pd.date_range("2000-01-01", "2017-12-01", freq="3MS")
    return {str(d.date()): compare(gap, d, d - span, d + span)["change_pct"] for d in dates}


def main():
    spy, mid, small = log_range("SPY"), log_range("MDY"), log_range("IWM")
    versus_mid = (spy - mid).dropna()
    gap = weekly_gap(versus_mid, [TUE, THU])
    whole = versus_mid.groupby(versus_mid.index.to_period("W")).transform("count") == 5
    window = ("2017-09-01", LAST_DAY)
    out = {
        "last_day": str(spy.index[-1].date()),
        "main": compare(gap, "2022-05-01", *window),
        "checks": {
            "No control group": compare(weekly_gap(spy, [TUE, THU]), "2022-05-01", *window),
            "Small caps as control": compare(weekly_gap((spy - small).dropna(), [TUE, THU]), "2022-05-01", *window),
            "Five-day weeks only": compare(weekly_gap(versus_mid[whole], [TUE, THU]), "2022-05-01", *window),
        },
        "launches": {
            "Wednesday, Feb 2016": compare(weekly_gap(versus_mid, [WED], drop=[MON]), "2016-02-23", "2011-01-01", "2020-01-31"),
            "Monday, Aug 2016": compare(weekly_gap(versus_mid, [MON], drop=[WED]), "2016-08-15", "2011-01-01", "2020-01-31"),
            "Tuesday, Apr 2022": compare(weekly_gap(versus_mid, [TUE], drop=[THU]), "2022-04-18", *window),
            "Thursday, May 2022": compare(weekly_gap(versus_mid, [THU], drop=[TUE]), "2022-05-11", *window),
        },
    }
    fake = placebos(gap)
    real = compare(gap, "2022-05-01", "2018-05-01", "2026-05-01")
    values = np.array(list(fake.values()))
    out["placebo"] = {"real_same_window": real, "tests": len(values), "spread": round(float(values.std()), 1),
                      "share_at_least_as_big": round(float(np.mean(np.abs(values) >= abs(real["change_pct"]))), 2), "values": fake}
    json.dump(out, open("results.json", "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != "placebo"}, indent=1), {k: v for k, v in out["placebo"].items() if k != "values"})
    return gap, out


if __name__ == "__main__":
    main()
