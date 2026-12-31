"""Draw the README images from the engine. Run `python src/figures.py`.

These are drawings made with matplotlib, not screenshots of the Tkinter window.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Patch

from engine import AI, HUMAN, best_ai_move
from node_count import first_reply_counts, move_scores

ASSETS = Path(__file__).resolve().parent.parent / "assets"

# X holds two opposite corners and it is the AI's turn
MID_GAME = [HUMAN, "", "", "", AI, "", "", "", HUMAN]

# Same colours as the Tkinter window in main.py
BG = "#14213D"
PANEL = "#19263a"
X_COLOR = "#69b8ff"
O_COLOR = "#ffbb79"

TEAL = "#0f766e"
AMBER = "#f59e0b"
RED = "#ef4444"
SLATE = "#64748b"
INK = "#1e293b"


def cell_box(ax, row, col, face, edge, width=1.0) -> None:
    ax.add_patch(FancyBboxPatch((col + 0.06, row + 0.06), 0.88, 0.88, linewidth=width,
                                boxstyle="round,pad=0,rounding_size=0.06",
                                facecolor=face, edgecolor=edge))


def ai_choice_figure(folder: Path = ASSETS) -> Path:
    """Left: a mid-game board. Right: the minimax score of every move the AI can make."""
    scores, _ = move_scores(MID_GAME)
    choice = best_ai_move(MID_GAME)

    fig, axes = plt.subplots(1, 2, figsize=(11, 6.2))
    for index in range(9):
        row, col = divmod(index, 3)
        mark = MID_GAME[index]
        mark_color = X_COLOR if mark == HUMAN else O_COLOR
        cell_box(axes[0], row, col, PANEL, "#2b3f59")
        cell_box(axes[1], row, col, PANEL if mark else "white", SLATE)
        for ax in axes:
            ax.text(col + 0.5, row + 0.52, mark, ha="center", va="center", fontsize=44,
                    fontweight="bold", color=mark_color)
        if index in scores:
            score = scores[index]
            color = TEAL if index == choice else (RED if score < 0 else SLATE)
            if index == choice:
                cell_box(axes[1], row, col, "#ccfbf1", TEAL, 4)
            label = "AI plays here" if index == choice else ("AI loses" if score < 0 else "draw")
            axes[1].text(col + 0.5, row + 0.44, f"{score:g}", ha="center", va="center",
                         fontsize=30, fontweight="bold", color=color)
            axes[1].text(col + 0.5, row + 0.76, label, ha="center", va="center",
                         fontsize=11, color=INK)

    axes[0].add_patch(FancyBboxPatch((0, 0), 3, 3, boxstyle="square,pad=0.08",
                                     facecolor=BG, edgecolor="none", zorder=0))
    axes[0].set_title("The board: AI (O) to move", fontsize=14, color=INK, pad=10)
    axes[1].set_title("Minimax score of each possible move", fontsize=14, color=INK, pad=10)
    for ax in axes:
        ax.set_xlim(-0.1, 3.1)
        ax.set_ylim(3.1, -0.1)
        ax.set_aspect("equal")
        ax.axis("off")
    fig.text(0.5, 0.03, "Rendering drawn from the game engine, not a screenshot of the window",
             ha="center", fontsize=10, color=SLATE)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.9, bottom=0.08, wspace=0.04)
    out = folder / "ai_choice.png"
    fig.savefig(out, dpi=150, facecolor="white")
    plt.close(fig)
    return out


def node_figure(folder: Path = ASSETS) -> Path:
    """Bars: boards searched for the first AI reply, with and without pruning."""
    rows = first_reply_counts()
    fig, ax = plt.subplots(figsize=(10, 4.6))
    for i, (_, pruned, plain) in enumerate(rows):
        ax.bar(i - 0.2, plain, width=0.36, color=AMBER)
        ax.bar(i + 0.2, pruned, width=0.36, color=TEAL)
        ax.text(i - 0.2, plain + 900, f"{plain / 1000:.1f}k", ha="center", fontsize=9, color=INK)
        ax.text(i + 0.2, pruned + 900, f"{pruned / 1000:.1f}k", ha="center", fontsize=9, color=INK)
    ax.set_xticks(range(9), [str(row[0]) for row in rows])
    ax.set_xlabel("Cell where X opens (1 to 9, row by row)", color=INK)
    ax.set_ylabel("Boards searched", color=INK)
    ax.set_yticks(range(0, 70001, 20000), ["0", "20k", "40k", "60k"])
    ax.set_ylim(0, 72000)
    ax.set_title("Boards searched to choose the first AI reply", fontsize=13, color=INK, loc="left",
                 pad=30)
    ax.grid(axis="y", color="#e2e8f0", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, colors=INK)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.legend(handles=[Patch(color=AMBER, label="Plain minimax"),
                       Patch(color=TEAL, label="With alpha-beta pruning")],
              loc="lower left", bbox_to_anchor=(-0.01, 1.0), ncol=2, frameon=False, fontsize=10)
    fig.tight_layout()
    out = folder / "nodes_searched.png"
    fig.savefig(out, dpi=150, facecolor="white")
    plt.close(fig)
    return out


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    print("Saved", ai_choice_figure())
    print("Saved", node_figure())
