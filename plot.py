"""Redraw the comparison figure with the optional matplotlib dependency."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

from extraction import INTERFACES


def main() -> None:
    ink = "#152c45"
    muted = "#47617a"
    styles = (("#99461d", (0, (3, 2))), ("#285db4", (0, (6, 2))), ("#007568", "-"))
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.55), facecolor="white")
    fig.subplots_adjust(left=0.084, right=0.962, bottom=0.22, top=0.69, wspace=0.30)
    fig.text(0.035, 0.90, "What escapes a deep-UV LED?", color=ink,
             fontsize=21, weight="bold")
    fig.text(0.035, 0.822, "With a 50/50 source and a thin bond, TM accounts for "
             "17.6% of the light that escapes.", fontsize=13, color=muted)

    source = [i / 500 for i in range(501)]
    for index, (ax, title, ymax) in enumerate(zip(
        axes, ("Total light extracted", "TM share of extracted light"), (0.10, 1.0)
    )):
        ax.set_title(title, fontsize=13, weight="bold", loc="left", pad=13, color=ink)
        ax.set_xlim(0, 1)
        ax.set_xticks([0, 0.25, 0.5, 0.75, 1])
        ax.set_ylim(0, ymax)
        ax.set_yticks([ymax * i / 5 for i in range(6)])
        ax.set_xlabel("TM share at the source", fontsize=11, color=muted, labelpad=8)
        ax.xaxis.set_major_formatter(PercentFormatter(1, decimals=0))
        ax.yaxis.set_major_formatter(PercentFormatter(1, decimals=0))
        ax.tick_params(colors=muted, labelsize=10, length=0, pad=6)
        ax.spines[:].set_visible(False)
        ax.grid(axis="y", color="#dfe7ed")
        ax.axvline(0.5, color="#8b9bad", linestyle=":", linewidth=1.5)
        for lens, (color, style) in zip(INTERFACES, styles):
            values = [lens.output(p)[index] for p in source]
            ax.plot(source, values, label=lens.name, color=color, linestyle=style, lw=2.5)
        value = INTERFACES[-1].output(0.5)[index]
        ax.plot(0.5, value, "o", color=styles[-1][0], ms=8, mec="white", zorder=5)
        ax.annotate(format(value, ".3%" if index == 0 else ".1%"), xy=(0.5, value),
                    xytext=(8, 10) if index == 0 else (-8, 15),
                    textcoords="offset points", ha="left" if index == 0 else "right",
                    fontsize=12, weight="bold", color=styles[-1][0])
    axes[1].axhline(0.5, color="#8b9bad", ls=":", lw=1.2)
    axes[1].text(0.0, 0.53, "Equal TE and TM output", fontsize=10, color=muted)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles[::-1], labels[::-1], loc="lower center", ncol=3,
               frameon=False, fontsize=11, labelcolor=ink, handlelength=3,
               bbox_to_anchor=(0.5, 0.005))
    fig.savefig(Path(__file__).with_name("extraction.png"), dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    main()
