"""Shared figure style: pastel palette, navy text, helpers for blocks and arrows."""
import os
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyBboxPatch, Rectangle

# ---- Palette: light pastels; no grey, black or purple ----
NAVY = "#1B3A5C"    # text, axes, arrows
OURS = "#FF7A66"    # accent (coral) for the proposed method
OURS_L = "#FFD6CF"  # light coral, for backgrounds
SKY = "#8CCBEE"     # sky blue, for baselines
SKY_L = "#D9EEFA"
MINT = "#8FDDB8"
MINT_L = "#D8F5E6"
PEACH = "#FFC08A"
PEACH_L = "#FFE8D2"
PINK = "#FFAFC8"
LEMON = "#FFE27A"
LEMON_L = "#FFF6CF"
AQUA = "#7FD8D2"
GOLD = "#F2A93B"    # second accent when increases and decreases must be told apart
GRID = "#DCEFFA"    # very light grid
PASTEL = [SKY, MINT, PEACH, PINK, AQUA, LEMON]

CMAP_BLUE = LinearSegmentedColormap.from_list("pastel_blue", ["#FFFFFF", "#D9EEFA", "#8CCBEE", "#5DB3E6"])
CMAP_WARM = LinearSegmentedColormap.from_list("pastel_warm", ["#FFFBEA", "#FFE27A", "#FFC08A", "#FF9A85"])
CMAP_DIV = LinearSegmentedColormap.from_list("pastel_div", ["#5DB3E6", "#D9EEFA", "#FFFBEA", "#FFD6CF", "#FF7A66"])


def setup():
    """Set matplotlib defaults: navy text, no top and right spines."""
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 9.5,
        "text.color": NAVY, "axes.labelcolor": NAVY, "axes.edgecolor": NAVY,
        "xtick.color": NAVY, "ytick.color": NAVY,
        "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 0.8,
        "axes.labelsize": 9.5, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
        "legend.frameon": False, "savefig.dpi": 220, "savefig.bbox": "tight",
    })
    os.makedirs("figs", exist_ok=True)


def save(fig, name):
    """Save the figure as PNG in figs/ and close it."""
    fig.savefig(f"figs/{name}.png", facecolor="white")
    plt.close(fig)


def panel(ax, label):
    """Panel label (a), (b), … in plain text; panels are explained in the caption, not by titles in the figure."""
    ax.text(0, 1.05, label, transform=ax.transAxes, fontsize=9.5, color=NAVY, va="bottom")


def blank(ax):
    ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)


def block(ax, x, y, w, h, text, fill=SKY_L, edge=NAVY, lw=1.2, fs=9.5, bold=False,
          rounded=False, dashed=False):
    """Rectangular block with one centred line of text; the font size shrinks until the text fits."""
    style = "round,pad=0,rounding_size=%g" % (0.3 * h if rounded else 0.05 * h)
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=style, fc=fill, ec=edge, lw=lw,
                                ls="--" if dashed else "-", zorder=2))
    t = ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs,
                fontweight="bold" if bold else "normal", color=NAVY, zorder=3)
    fig = ax.figure
    fig.canvas.draw()
    inv = ax.transData.inverted()
    for _ in range(20):
        bb = t.get_window_extent(fig.canvas.get_renderer()).transformed(inv)
        if bb.width <= 0.86 * w and bb.height <= 0.8 * h:
            break
        t.set_fontsize(t.get_fontsize() - 0.4)
    return t


def arrow(ax, p, q, dashed=False, color=NAVY, lw=1.4):
    """Straight arrow from p to q; the head touches q (the block edge)."""
    ax.annotate("", xy=q, xytext=p, zorder=4,
                arrowprops=dict(arrowstyle="-|>", lw=lw, color=color, ls="--" if dashed else "-",
                                mutation_scale=13, shrinkA=0, shrinkB=0))


def elbow(ax, pts, dashed=False, color=NAVY, lw=1.4):
    """Polyline arrow through the points pts; the last segment carries the head."""
    xs = [p[0] for p in pts[:-1]]; ys = [p[1] for p in pts[:-1]]
    ax.plot(xs, ys, color=color, lw=lw, ls="--" if dashed else "-", zorder=4, solid_capstyle="round")
    arrow(ax, pts[-2], pts[-1], dashed=dashed, color=color, lw=lw)


def canvas(w, h, xmax, ymax):
    """Empty canvas for diagrams, coordinates 0..xmax and 0..ymax."""
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, xmax); ax.set_ylim(0, ymax); ax.axis("off")
    return fig, ax


def draw_table(ax, cols, rows, xs, aligns, bold=(), fs=8.3, grid=False, x1=None, head_bold=True):
    """Draw a table of numbers as a figure. grid=True draws all cell borders, grid=False only three horizontal rules."""
    n = len(rows); x0 = xs[0] - 0.15; x1 = x1 or xs[-1] + 0.4
    ax.set_xlim(x0 - 0.1, x1 + 0.1); ax.set_ylim(-(n + 0.6), 1.1); ax.axis("off")
    for j, c in enumerate(cols):
        ax.text(xs[j], 0.3, c, ha=aligns[j], va="center", fontsize=fs,
                fontweight="bold" if head_bold else "normal")
    for i, r in enumerate(rows):
        for j, c in enumerate(r):
            b = (i, j) in bold
            ax.text(xs[j], -(i + 0.5), c, ha=aligns[j], va="center", fontsize=fs,
                    fontweight="bold" if b else "normal", color=OURS if b else NAVY)
    if grid:
        for i in range(n + 1):
            ax.plot([x0, x1], [-i - 0.02] * 2, color=NAVY, lw=0.7)
        ax.plot([x0, x1], [0.85] * 2, color=NAVY, lw=0.7)
    else:
        ax.plot([x0, x1], [0.85] * 2, color=NAVY, lw=1.3)
        ax.plot([x0, x1], [-0.08] * 2, color=NAVY, lw=0.7)
        ax.plot([x0, x1], [-(n + 0.1)] * 2, color=NAVY, lw=1.3)
    return x0, x1
