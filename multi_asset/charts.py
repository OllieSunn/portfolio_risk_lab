import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from risk import measures


def chart(losses, label):
    var, _, es = measures(losses)
    fig, ax = plt.subplots(figsize=(9, 4.7))
    fig.subplots_adjust(top=0.76, bottom=0.24)
    ax.hist(losses / 1000, bins=70, color="#86adba")
    ax.axvline(var / 1000, color="#10685f", lw=2, label=f"95% VaR   ${var:,.0f}")
    ax.axvline(es / 1000, color="#be4d27", lw=2, label=f"97.5% ES   ${es:,.0f}")
    ax.legend(frameon=False)
    ax.set_xlabel("One-day loss ($ thousands)  /  negative values are gains")
    ax.set_ylabel("Draws")
    ax.spines[:].set_visible(False)
    label_chart(fig, label)
    fig.savefig("tail.png", dpi=160)
    plt.close(fig)


def label_chart(fig, label):
    fig.text(
        0.055,
        0.89,
        "How large are the losses in the tail?",
        fontsize=18,
        weight="bold",
        color="#152e46",
    )
    fig.text(
        0.055, 0.81, label + "  /  $1m equal-weight portfolio  /  final 252 daily returns"
    )
    fig.text(
        0.055,
        0.045,
        "10,000 Gaussian draws, zero drift. The tail mean uses the worst 250 draws. No liquidity adjustment.",
        fontsize=9,
    )
