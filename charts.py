"""Draw the README charts."""
import numpy as np

from study import main
from style import BLUE, INK, MUTED, ORANGE, figure, save

gap, out = main()
SOURCE = "Data: Yahoo Finance (SPY, MDY, IWM). Launch dates: Cboe."

rows = [("All Tuesdays and Thursdays", out["main"], BLUE)] + [(k, v, BLUE) for k, v in out["launches"].items()]
fig, ax = figure("Four launches, and no visible jump in volatility after any of them", "Change in the S&P 500's daily range on the new expiry days, against the other days of the same week")
fig.subplots_adjust(left=0.3)
for i, (label, v, color) in enumerate(rows):
    ax.plot([v["low"], v["high"]], [-i, -i], color=color, lw=2, solid_capstyle="round")
    ax.plot(v["change_pct"], -i, "o", ms=11, color=color, mec="white", mew=2)
    ax.text(v["change_pct"], -i + 0.22, f"{v['change_pct']:+.1f}%", ha="center", fontweight="bold")
ax.axvline(0, color=MUTED, lw=1.5, ls=(0, (6, 4)))
ax.set_yticks([-i for i in range(len(rows))], [r[0] for r in rows])
ax.tick_params(axis="y", labelcolor=INK)
ax.set_ylim(-4.6, 0.7)
ax.set_xlim(-15, 15)
ax.set_xticks(range(-15, 16, 5), [f"{x:+d}%" if x else "0" for x in range(-15, 16, 5)])
ax.grid(axis="x")
ax.set_xlabel("Lines show the 95% range")
save(fig, "launches", SOURCE + " Mid-cap stocks (MDY) as control.")

p = out["placebo"]
values, real = np.array(list(p["values"].values())), p["real_same_window"]["change_pct"]
fig, ax = figure(f"{round(p['share_at_least_as_big'] * 100)}% of fake launches moved as much as the real one", "The same test on 72 made-up launch dates, 2000 to 2017. The real result is within the normal noise.")
ax.hist(values, bins=np.arange(-5, 5.1, 0.5), color=BLUE, rwidth=0.9)
ax.axvline(real, color=ORANGE, lw=3)
ax.text(real + 0.12, ax.get_ylim()[1] * 0.97, f"Real launch\n{real:+.1f}%", va="top", fontweight="bold")
ax.set_xticks(range(-5, 6), [f"{x:+d}%" if x else "0" for x in range(-5, 6)])
ax.set_ylabel("Fake launches")
ax.grid(axis="y")
save(fig, "placebo", SOURCE + " Each test uses four years either side.")

yearly = gap.loc["2012":].groupby(gap.loc["2012":].index.year).agg(["mean", "sem"]) * 100
fig, ax = figure("Tuesdays and Thursdays never broke away from the rest of the week", "Tuesday and Thursday range minus the other days, S&P 500 against mid caps, yearly average in %")
for part, color, name in ((yearly.loc[:2021], BLUE, "Before the 2022 launch"), (yearly.loc[2022:], ORANGE, "2022 and after")):
    ax.errorbar(part.index, part["mean"], yerr=1.96 * part["sem"], fmt="o", ms=9, color=color, mec="white", mew=1.5, elinewidth=2, label=name)
ax.axhline(0, color=MUTED, lw=1)
ax.set_xticks(yearly.index)
ax.grid(axis="y")
ax.legend(frameon=False, loc="lower left", ncols=2)
save(fig, "by_year", SOURCE + " Lines show the 95% range.")
