import numpy as np
import pandas as pd

from study import MON, THU, TUE, compare, weekly_gap


def made_up(effect=0.0, noise=0.3, seed=3):
    """Ten years of fake volatility with an effect planted on Tuesdays and Thursdays from 2020."""
    index = pd.bdate_range("2015-01-05", "2024-12-27")
    values = pd.Series(np.random.default_rng(seed).normal(0, noise, len(index)), index)
    values[index.day_of_week.isin([TUE, THU]) & (index >= "2020-01-01")] += effect
    return values


def test_finds_a_planted_effect():
    r = compare(weekly_gap(made_up(np.log(1.10)), [TUE, THU]), "2020-01-01", "2015-01-01", "2024-12-31")
    assert r["low"] < 10 < r["high"] and r["t"] > 3


def test_finds_nothing_when_nothing_is_there():
    ts = [compare(weekly_gap(made_up(seed=s), [TUE, THU]), "2020-01-01", "2015-01-01", "2024-12-31")["t"] for s in range(60)]
    assert np.mean(np.abs(ts) > 1.96) <= 0.15


def test_a_market_wide_change_cancels_out():
    calm = made_up()
    wild = calm + np.where(calm.index >= "2020-01-01", 0.8, 0)
    a, b = (compare(weekly_gap(x, [TUE, THU]), "2020-01-01", "2015-01-01", "2024-12-31") for x in (calm, wild))
    assert a == b


def test_dropped_weekdays_do_not_count():
    s = made_up()
    s2 = s.copy()
    s2[s2.index.day_of_week == MON] = 99
    assert weekly_gap(s, [TUE], drop=[MON]).equals(weekly_gap(s2, [TUE], drop=[MON]))
