import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter


def attribution(rows):
    worst = min(rows, key=lambda r: r.net)
    print(
        "Worst month",
        worst.date,
        "Exceptions",
        sum(r.exception or 0 for r in rows),
        "of",
        len(rows) - 60,
    )
    fig, ax = plt.subplots(figsize=(9, 4.9))
    fig.subplots_adjust(left=0.21, right=0.93, top=0.76, bottom=0.22)
    values = [v / 3 for v in worst[1:4]] + [worst.short, worst.cost, worst.net]
    draw_bars(ax, values)
    label_month(fig, worst)
    fig.savefig("attribution.png", dpi=160)
    plt.close(fig)


def draw_bars(ax, values):
    ax.barh(
        range(6),
        values,
        color=["#257875", "#257875", "#257875", "#cb592e", "#cb592e", "#152e46"],
        height=0.58,
    )
    ax.set_yticks(
        range(6), ["Apple", "Microsoft", "Adobe", "Index hedge", "Cost", "Net return"]
    )
    ax.invert_yaxis()
    ax.axvline(0, color="#82919e", lw=0.8)
    for i, v in enumerate(values):
        ax.text(
            v + (0.004 if v >= 0 else -0.004),
            i,
            f"{v:+.4%}" if i == 4 else f"{v:+.2%}",
            ha="left" if v >= 0 else "right",
            va="center",
        )
    ax.set_xlim(-0.29, 0.065)
    ax.xaxis.set_major_formatter(PercentFormatter(1, 0))
    ax.spines[:].set_visible(False)


def label_month(fig, worst):
    fig.text(
        0.055,
        0.89,
        "Why did the hedge add to the loss?",
        fontsize=19,
        weight="bold",
        color="#152e46",
    )
    fig.text(
        0.055,
        0.818,
        f"{worst.date}   /   Contributions as % of long capital     •     Equal-weight basket {worst.basket:.2%}     •     S&P 500 {worst.market:+.2%}",
    )
    fig.text(
        0.055,
        0.065,
        "Matplotlib Stocks.csv (Yahoo Finance)   /   Worst hedged month, Feb 1995 – May 2022\nSimulated short index exposure. Costs cover hedge turnover only.",
        fontsize=9,
        color="#475c6c",
    )


def exceptions(rows):
    fig, ax = plt.subplots(figsize=(9, 4.6))
    fig.subplots_adjust(left=0.10, right=0.96, top=0.76, bottom=0.24)
    sample = rows[60:]
    ax.plot([r.loss for r in sample], lw=0.85, color="#94abba")
    ax.plot([r.var for r in sample], lw=1.6, color="#136761")
    points = [i for i, r in enumerate(sample) if r.exception]
    ax.scatter(points, [sample[i].loss for i in points], s=20, color="#c44e23", zorder=4)
    ax.set_xticks(range(0, len(sample), 48), [r.date[:4] for r in sample[::48]])
    ax.yaxis.set_major_formatter(PercentFormatter(1, 0))
    ax.spines[:].set_visible(False)
    label_exceptions(fig, points, sample)
    fig.savefig("exceptions.png", dpi=160)
    plt.close(fig)


def label_exceptions(fig, points, sample):
    fig.text(
        0.055,
        0.89,
        f"Losses crossed the VaR estimate in {len(points)} of {len(sample)} months",
        fontsize=18,
        weight="bold",
        color="#152e46",
    )
    fig.text(
        0.055,
        0.81,
        "Monthly loss (% of long capital, grey)    /    Prior 60-month 95% VaR (teal)    /    Exceptions (orange)",
    )
    fig.text(
        0.055,
        0.055,
        "Feb 2000 – May 2022   /   Matplotlib Stocks.csv (Yahoo Finance)   /   Rolling index hedge after costs\nA 5% reference rate is a benchmark. Overlapping estimation windows limit inference.",
        fontsize=9,
        color="#475c6c",
    )
