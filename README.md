# Did same-day options make the S&P 500 swing more?

By Leonardo Turetta

Options that expire the same day (0DTE) are often blamed for wilder markets. Before and after is a weak test, because 2022 was wild for other reasons too. But Cboe added these options one weekday at a time, which makes a natural experiment: compare the weekdays that got them with the weekdays that didn't, inside the same week.

**Result: no visible change. Tuesdays and Thursdays moved +0.5% against the other days after the 2022 launch (95% range: -4.6% to +6.0%).**

![Change after each launch](charts/launches.png)

## How it works

1. Measure each day's swing as its high-to-low range.
2. Subtract what mid-cap stocks (MDY) did that day, to remove market-wide news.
3. In each week, take the new expiry days minus the other days.
4. Compare that gap before and after the launch.

I ran it on all four launches: Wednesday and Monday in 2016, Tuesday and Thursday in 2022.

## Trying to break it

**Fake launches.** I ran the same test on 72 made-up launch dates. One in ten moved at least as much as the real one.

![Real launch against fake launches](charts/placebo.png)

**Other choices.** The answer stays between +0.2% and +0.9% with small caps as the control, with no control at all, and with five-day weeks only.

**Planted effects.** The tests add a fake 10% jump to random data and check that the method finds it, then check that it stays quiet when nothing is there.

![Tuesday and Thursday gap by year](charts/by_year.png)

## What to be careful about

- **Small effects would slip through.** This test can reliably find changes of about 8% or more. A 2026 paper by Adams and co-authors finds that these options slightly *lower* volatility. An effect that small is inside my range, so I can't confirm it or rule it out.
- I don't know who holds the options. That needs paid data, so I can't say anything about dealers' hedging.
- Mondays, Wednesdays and Fridays already had same-day options by 2022. If those options changed the whole week equally, this method would miss it.
- Using the daily range misses swings that reverse within minutes.

## Run it

```bash
pip install -r requirements.txt
python fetch.py    # download prices
python charts.py   # run the study, save results.json and the charts
pytest             # 4 tests
```

Launch dates: [Cboe](https://ir.cboe.com/news/news-details/2022/Cboe-to-Add-Tuesday-and-Thursday-Expirations-for-SPX-Weeklys-Options-04-13-2022/default.aspx). Paper: Adams, Dim, Eraker, Fontaine, Ornthanalai and Vilkov, *Do S&P 500 Options Increase Market Volatility? Evidence from 0DTEs*, 2026.
