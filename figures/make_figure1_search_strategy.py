import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams.update({"font.family": "DejaVu Sans"})
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7.6),
                               gridspec_kw={"width_ratios": [1.08, 1.0]})

# ---------- Panel (a): bar chart ----------
labels = ['"Parkinson\'s disease and tdcs"',
          '"Parkinson\'s disease tdcs"',
          '"Parkinson disease tdcs"',
          '"Parkinson\'s disease" + tdcs (interv.)',
          '"Parkinson disease" + tdcs (interv.)']
values = [30, 55, 62, 64, 72]
y = list(range(len(values)))
ax1.barh(y, values, color="#d2691e", edgecolor="black", linewidth=0.9, height=0.62)
ax1.set_yticks(y); ax1.set_yticklabels(labels, fontsize=13)
ax1.invert_yaxis()
ax1.set_xlim(0, 80); ax1.set_xticks(range(0, 81, 10))
ax1.tick_params(axis="x", labelsize=13)
ax1.set_xlabel("Studies returned", fontsize=16)
for yi, v in zip(y, values):
    ax1.text(v + 1.3, yi, str(v), va="center", ha="left", fontweight="bold", fontsize=17)
ax1.set_title("(a) Web Interface Variability\n(identical clinical query, 19–20 July 2025)",
              fontsize=16, fontweight="bold")
for sp in ("top", "right"):
    ax1.spines[sp].set_visible(False)

# ---------- Panel (b): flowchart ----------
ax2.set_xlim(0, 10); ax2.set_ylim(0, 10); ax2.axis("off")
ax2.set_title("(b) Systematic API Pipeline\n(ClinicalTrials.gov API v2, 5 July 2025)",
              fontsize=16, fontweight="bold")

def box(cx, cy, w, h, text, fc, ec="black", fs=14, bold=True):
    ax2.add_patch(FancyBboxPatch((cx - w/2, cy - h/2), w, h,
                  boxstyle="round,pad=0.12,rounding_size=0.22",
                  facecolor=fc, edgecolor=ec, linewidth=1.8))
    ax2.text(cx, cy, text, ha="center", va="center", fontsize=fs,
             fontweight="bold" if bold else "normal")

def arrow(x1, y1, x2, y2, color="black"):
    ax2.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>",
                  mutation_scale=26, lw=2.2, color=color))

blue, green, red = "#dbe8f7", "#d7ead1", "#f9cfcb"
box(3.1, 8.3, 4.4, 1.7, "4201 Parkinson's trials\nretrieved (API v2)", blue)
box(3.1, 5.0, 4.4, 1.7, 'Regex filter "tdcs"\n→ 71 candidates', blue)
box(3.1, 1.7, 4.4, 1.7, "67 tDCS trials\nanalyzed", green)
box(7.7, 5.0, 4.2, 2.6,
    "Excluded 4 non-tDCS trials:\nNCT02349789\nNCT07010328\nNCT03217110\nNCT03221413",
    red, ec="#cc0000", fs=12, bold=False)
arrow(3.1, 7.45, 3.1, 5.9)
arrow(3.1, 4.15, 3.1, 2.6)
arrow(5.3, 5.0, 5.6, 5.0, color="#cc0000")

plt.tight_layout()
out = "figure1_search_strategy.png"
fig.savefig(out, dpi=300, bbox_inches="tight", facecolor="white")
print("saved", out)
