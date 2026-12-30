"""One look for every chart."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

BLUE, ORANGE, INK, MUTED, GRID = "#257de0", "#f47230", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Helvetica Neue", "Arial", "DejaVu Sans"],
    "font.size": 12, "text.color": INK, "axes.labelcolor": MUTED, "xtick.color": MUTED,
    "ytick.color": MUTED, "axes.edgecolor": GRID, "axes.spines.top": False,
    "axes.spines.right": False, "axes.spines.left": False, "grid.color": GRID,
    "grid.linewidth": 1, "axes.axisbelow": True, "xtick.major.size": 0, "ytick.major.size": 0,
})


def figure(title, subtitle, height=5.4):
    fig, ax = plt.subplots(figsize=(10, height), dpi=160)
    fig.subplots_adjust(left=0.09, right=0.95, top=1 - 1.12 / height, bottom=0.95 / height)
    fig.text(0.04, 1 - 0.42 / height, title, fontsize=17, fontweight="bold")
    fig.text(0.04, 1 - 0.76 / height, subtitle, fontsize=12, color=MUTED)
    return fig, ax


def save(fig, name, source):
    fig.text(0.04, 0.02, source, fontsize=9.5, color=MUTED)
    fig.savefig(f"charts/{name}.png", facecolor="white")
    plt.close(fig)
