"""Results figures from report.md, formatted for ACL (*ACL / ARR two-column template).

Set REPORT and OUT below, then run this file (e.g. the Run button in PyCharm).

What makes these ACL-ready:
  * Each figure is drawn at its final printed width: one column (7.7 cm) or the full
    text width (16 cm), so text prints at its true size. Include them with
    width=\\columnwidth or width=\\textwidth (see captions.tex) and do not rescale.
  * Times-style serif text at 7-8 pt to match the paper body, with TrueType (Type 42)
    fonts embedded in the PDFs; the ACL/ARR checks reject Type 3 fonts.
  * No "Figure N." titles or footnotes inside the images: those go in the LaTeX
    caption (ready-made captions are in captions.tex).
  * Colour-blind-safe persona colours, each with its own marker shape, so the plots
    still read in greyscale.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

sys.path.insert(0, str(Path(__file__).resolve().parent))
from parse_report import tables

# ---------------------------------------------------------------- settings
HERE = Path(__file__).resolve().parent
REPORT = HERE / "report.md"   # the report.md written by the pipeline's analysis stage
OUT = HERE / "figures"        # output folder (created if missing)
OUT.mkdir(parents=True, exist_ok=True)

# Optional shorter display names for models, e.g. {"nemotron-3.5-lightning:30b": "Nemotron 3.5 L."}.
# Anything not listed is shown as it appears in report.md.
SHORT = {}

# ---------------------------------------------------------------- ACL page geometry
COL = 7.7 / 2.54     # \columnwidth  = 7.7 cm  (3.03 in)
FULL = 16.0 / 2.54   # \textwidth    = 16 cm   (6.30 in)

# ---------------------------------------------------------------- style
INK, INK2, GRID, AXIS = "#191919", "#4d4d4d", "#e7e7e7", "#9e9e9e"
TYPE_COL = {"generative": "#4a6688", "decision": "#a8784a"}   # muted slate blue / muted tan
TYPE_LBL = {"generative": "Generative", "decision": "Decision"}
DIVERGING = LinearSegmentedColormap.from_list("div", ["#e8590c", "#f4f4f4", "#1c7ed6"])
SEQ = LinearSegmentedColormap.from_list("seq", ["#f7f7f7", "#b9d7f6", "#4a90d9", "#123f78"])
PERSONAS = ["none", "self", "economist", "conservative_economist", "business_person",
            "healthcare_provider"]
P_LBL = {"none": "No persona", "self": "Self", "economist": "Economist",
         "conservative_economist": "Conservative\neconomist", "business_person": "Business\nperson",
         "healthcare_provider": "Healthcare\nprovider"}
P_LBL1 = {k: v.replace("\n", " ") for k, v in P_LBL.items()}
# Muted, neutral persona colours; each also has its own marker shape, so personas
# stay distinguishable in greyscale and for colour-blind readers.
P_STYLE = {"self": ("#4e79a7", "o"), "economist": ("#c9a24a", "s"),
           "conservative_economist": ("#9c6b86", "D"), "business_person": ("#6e6e6e", "^"),
           "healthcare_provider": ("#b0673f", "v")}

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Times", "Liberation Serif", "Nimbus Roman",
                   "Nimbus Roman No9 L", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "pdf.fonttype": 42, "ps.fonttype": 42,          # embed TrueType, not Type 3
    "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 7, "ytick.labelsize": 7,
    "legend.fontsize": 7, "axes.titlesize": 8, "axes.titleweight": "normal",
    "axes.titlelocation": "left", "axes.titlepad": 4,
    "axes.edgecolor": AXIS, "axes.linewidth": 0.6, "axes.labelcolor": INK,
    "xtick.color": INK2, "ytick.color": INK2, "xtick.major.width": 0.6,
    "ytick.major.width": 0.6, "xtick.major.size": 2.5, "ytick.major.size": 2.5,
    "axes.titlecolor": INK, "legend.frameon": False, "legend.handletextpad": 0.3,
    "legend.columnspacing": 1.0, "lines.markersize": 4,
    "figure.constrained_layout.use": True,
    "figure.constrained_layout.h_pad": 0.02, "figure.constrained_layout.w_pad": 0.02,
    "savefig.dpi": 300,
})


def lbl(m):
    return SHORT.get(m, m)


def style(ax, grid="y"):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    if grid:
        getattr(ax, f"{grid}axis").grid(True, color=GRID, lw=0.5)
    ax.set_axisbelow(True)


def color_ticks(labels):
    for t in labels:
        t.set_color(TYPE_COL[mtype[NAME[t.get_text()]]])


def save(fig, name):
    # No bbox_inches="tight": the page keeps its exact width so fonts print at true size.
    fig.savefig(OUT / f"{name}.pdf")
    fig.savefig(OUT / f"{name}.png")
    plt.close(fig)
    print("saved", name)


T = {h: d for h, d in tables(REPORT) if not h.startswith("RQ3")}
rq3 = [d for h, d in tables(REPORT) if h.startswith("RQ3")]
rq1 = T["RQ1 - Consistency per model and persona"]
rq2 = T["RQ2 - Does a persona stabilise or amplify sensitivity?"]
pa = T["Cross-model pairwise agreement (PA)"]
types_cmp, type_test = rq3[0], rq3[1]

mtype = rq1.drop_duplicates("model").set_index("model").model_type
NAME = {lbl(m): m for m in mtype.index}          # display name -> model
base = rq1[rq1.persona == "none"].set_index("model")
# order: generative block then decision block, each sorted by baseline CR
order = (base.reset_index().sort_values(["model_type", "CR_mean"], ascending=[False, True])
         .model.tolist())   # generative first (g > d alphabetically), ascending CR
ypos = {m: i for i, m in enumerate(order)}
n_gen = int((mtype[order] == "generative").sum())
pers5 = PERSONAS[1:]
rng_ = np.random.default_rng(3)
type_handles = [plt.Line2D([], [], color=TYPE_COL[t], marker="o", ls="", label=TYPE_LBL[t])
                for t in ["generative", "decision"]]
none_handle = plt.Line2D([], [], marker="o", ls="", ms=5, mfc="white", mec=INK, mew=1.1,
                         label="No persona")
persona_handles = [plt.Line2D([], [], marker=mk, ls="", color=c, ms=4, label=P_LBL1[p])
                   for p, (c, mk) in P_STYLE.items()]

# ============================================================ Fig 1  RQ1  (one column)
fig, ax = plt.subplots(figsize=(COL, 3.0))
for m in order:
    y, t, b = ypos[m], mtype[m], base.loc[m]
    ax.errorbar(b.CR_mean, y, xerr=[[b.CR_mean - b.CR_ci_low], [b.CR_ci_high - b.CR_mean]],
                fmt="o", color=TYPE_COL[t], ms=3.5, capsize=1.5, lw=0.9, capthick=0.9, zorder=3)
ax.axhline(n_gen - 0.5, color=AXIS, lw=0.6, ls="--")
handles = []
for t, (lo, hi) in {"generative": (0, n_gen), "decision": (n_gen, len(order))}.items():
    mean = base.loc[order[lo:hi], "CR_mean"].mean()
    ax.plot([mean, mean], [lo - 0.45, hi - 0.55], color=TYPE_COL[t], lw=0.9, ls=":")
    handles.append(plt.Line2D([], [], color=TYPE_COL[t], marker="o", ms=3.5, lw=0.9, ls=":",
                              label=f"{TYPE_LBL[t]} (mean {mean:.3f})"))
ax.set_yticks(range(len(order)), [lbl(m) for m in order])
color_ticks(ax.get_yticklabels())
ax.set_xlim(0.75, 0.95)
ax.set_xlabel("Consistency rate (CR)")
ax.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.4, 1.0), ncol=1,
          borderaxespad=0.2)
style(ax, "x")
save(fig, "fig1_rq1_consistency_per_model")

# ============================================================ Fig 2  RQ2 persona spread  (one column)
fig, ax = plt.subplots(figsize=(COL, 3.55))
for m in order:
    y = ypos[m]
    v = rq1[rq1.model == m].set_index("persona").CR_mean
    ax.plot([v.min(), v.max()], [y, y], color="#dcdcdc", lw=4.5, solid_capstyle="round", zorder=1)
    b = base.loc[m]
    ax.plot([b.CR_ci_low, b.CR_ci_high], [y, y], color=INK2, lw=0.7, zorder=2)
    for e in (b.CR_ci_low, b.CR_ci_high):
        ax.plot([e, e], [y - 0.2, y + 0.2], color=INK2, lw=0.7, zorder=2)
    ax.plot(b.CR_mean, y, "o", ms=5, mfc="white", mec=INK, mew=1.1, zorder=4)
    for p, (c, mk) in P_STYLE.items():
        ax.plot(v[p], y, mk, color=c, ms=3.4, mec="white", mew=0.3, zorder=3)
ax.axhline(n_gen - 0.5, color=AXIS, lw=0.6, ls="--")
ax.set_yticks(range(len(order)), [lbl(m) for m in order])
color_ticks(ax.get_yticklabels())
ax.set_xlim(0.76, 0.95)
ax.set_xlabel("Consistency rate (CR)")
none_ci = plt.Line2D([], [], marker="o", ls="-", lw=0.7, color=INK2, ms=5, mfc="white",
                     mec=INK, mew=1.1, label="No persona (95% CI)")
ax.legend(handles=[none_ci] + persona_handles, loc="upper center",
          bbox_to_anchor=(0.4, -0.13), ncol=2)
style(ax, "x")
save(fig, "fig2_rq2_persona_spread")

# ============================================================ Fig 3  RQ2 delta heatmap  (one column)
d = rq2.copy()
d["sig"] = (d.delta_CR_ci_low > 0) | (d.delta_CR_ci_high < 0)
piv = d.pivot(index="model", columns="persona", values="delta_CR").reindex(index=order[::-1],
                                                                         columns=pers5)
sig = d.pivot(index="model", columns="persona", values="sig").reindex(index=order[::-1],
                                                                    columns=pers5)
fig, ax = plt.subplots(figsize=(COL, 3.8))
lim = 0.08
im = ax.imshow(piv.values, cmap=DIVERGING, vmin=-lim, vmax=lim, aspect="auto")
for (i, j), v in np.ndenumerate(piv.values):
    s = bool(sig.values[i, j])
    txt = f"{v:+.3f}".replace("0.", ".", 1) + ("*" if s else "")
    ax.text(j, i, txt, ha="center", va="center", fontsize=5.5, color=INK,
            fontweight="bold" if s else "normal")
    if s:
        ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False, ec=INK, lw=0.8))
ax.set_xticks(range(len(pers5)), [P_LBL[p] for p in pers5], fontsize=6.5, rotation=40,
              ha="right", rotation_mode="anchor")
ax.set_yticks(range(len(piv)), [lbl(m) for m in piv.index], fontsize=6.5)
ax.tick_params(length=0)
color_ticks(ax.get_yticklabels())
ax.axhline(len(order) - n_gen - 0.5, color=INK, lw=0.8)
for s_ in ax.spines.values():
    s_.set_visible(False)
cb = fig.colorbar(im, ax=ax, fraction=0.05, pad=0.02, aspect=30)
cb.set_label("ΔCR vs. no persona", fontsize=7)
cb.ax.tick_params(labelsize=6, length=2)
cb.outline.set_visible(False)
save(fig, "fig3_rq2_delta_cr_heatmap")

# ============================================================ Fig 4  answer shift vs ΔCR  (full width)
fig, axes = plt.subplots(1, 2, figsize=(FULL, 2.2))
for ax, col, ttl, ylab in [
        (axes[0], "answer_shift_rate", "(a) Change in the answer", "Answer-shift rate"),
        (axes[1], "delta_CR", "(b) Change in consistency", "ΔCR vs. no persona")]:
    for k, t in enumerate(["generative", "decision"]):
        for j, p in enumerate(pers5):
            v = rq2[(rq2.model_type == t) & (rq2.persona == p)][col].values
            x = j + (k - 0.5) * 0.32
            ax.scatter(x + rng_.uniform(-0.07, 0.07, len(v)), v, s=7, color=TYPE_COL[t],
                       alpha=0.5, lw=0, zorder=2)
            ax.plot([x - 0.12, x + 0.12], [v.mean()] * 2, color=TYPE_COL[t], lw=1.6, zorder=3)
    ax.set_xticks(range(len(pers5)), [P_LBL[p] for p in pers5])
    ax.set_title(ttl)
    ax.set_ylabel(ylab)
    style(ax)
axes[1].axhline(0, color=INK2, lw=0.6)
axes[0].set_ylim(0, 0.6)
mean_handles = [plt.Line2D([], [], color=TYPE_COL[t], marker="o", ms=3, lw=1.6,
                           label=f"{TYPE_LBL[t]} models") for t in ["generative", "decision"]]
fig.legend(handles=mean_handles, loc="outside upper right", ncol=2)
save(fig, "fig4_rq2_answer_shift_vs_delta_cr")

# ============================================================ Fig 5  RQ3 dumbbell  (one column)
# One row per persona: the generative and decision means (95% CI over models) joined by a
# line whose length is the gap; ticks are individual models; the side table gives the test.
tt = type_test.set_index("persona")
fig, ax = plt.subplots(figsize=(COL, 2.7))
side = matplotlib.transforms.blended_transform_factory(ax.transAxes, ax.transData)
off = {"generative": -0.13, "decision": 0.13}
for i, p in enumerate(PERSONAS):
    means = {}
    for t in ["generative", "decision"]:
        r = types_cmp[(types_cmp.model_type == t) & (types_cmp.persona == p)].iloc[0]
        means[t] = r.CR_mean
        v = rq1[(rq1.model_type == t) & (rq1.persona == p)].CR_mean.values
        ax.plot(v, np.full(len(v), i + off[t]), "|", color=TYPE_COL[t], ms=4, mew=0.7,
                alpha=0.45, zorder=2)
        ax.errorbar(r.CR_mean, i + off[t], xerr=[[r.CR_mean - r.CR_ci_low],
                                                 [r.CR_ci_high - r.CR_mean]],
                    fmt="o", color=TYPE_COL[t], ms=4, capsize=1.8, lw=1.0, capthick=1.0,
                    zorder=4, label=f"{TYPE_LBL[t]} (n = {int(r.n_models)})" if i == 0 else None)
    ax.plot([means["generative"], means["decision"]], [i + off["generative"], i + off["decision"]],
            color="#bdbdbd", lw=1.4, zorder=1, solid_capstyle="round")
    r = tt.loc[p]
    w = "bold" if r.mannwhitney_p_holm < 0.05 else "normal"
    ax.text(1.10, i, f"{r.difference:+.3f}".replace("0.", ".", 1), transform=side,
            ha="center", va="center", fontsize=7, color=INK, fontweight=w)
    ax.text(1.27, i, f"{r.mannwhitney_p_holm:.2f}", transform=side, ha="center",
            va="center", fontsize=7, color=INK, fontweight=w)
ax.text(1.10, -0.6, "Δ", transform=side, ha="center", va="bottom", fontsize=7, color=INK2)
ax.text(1.27, -0.6, "$p_{\\mathrm{Holm}}$", transform=side, ha="center", va="bottom",
        fontsize=7, color=INK2)
ax.set_yticks(range(len(PERSONAS)), [P_LBL[p] for p in PERSONAS])
ax.set_ylim(len(PERSONAS) - 0.5, -0.5)
ax.tick_params(axis="y", length=0)
ax.set_xlim(0.76, 0.94)
ax.set_xlabel("Consistency rate (CR)")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2, borderaxespad=0)
style(ax, "x")
save(fig, "fig5_rq3_decision_vs_generative")

# ============================================================ Fig 6  cross-model agreement  (full width)
pers = "none"
M = pd.DataFrame(np.nan, index=order, columns=order)
for r in pa.itertuples(index=False):
    a, b, v = r.model_1, r.model_2, getattr(r, pers)
    if a in M.index and b in M.index:
        M.loc[a, b] = M.loc[b, a] = v
for m_ in order:
    M.loc[m_, m_] = 1.0
fig, ax = plt.subplots(figsize=(FULL, 4.3))
mask = np.triu(np.ones_like(M.values, dtype=bool), k=1)
im = ax.imshow(np.where(mask, np.nan, M.values), cmap=SEQ, vmin=0.2, vmax=0.9)
for (i, j), v in np.ndenumerate(M.values):
    if i > j:
        ax.text(j, i, f"{v:.2f}".lstrip("0"), ha="center", va="center", fontsize=6,
                color="white" if v > 0.7 else INK)
ax.set_xticks(range(len(order)), [lbl(m) for m in order], rotation=50, ha="right",
              rotation_mode="anchor")
ax.set_yticks(range(len(order)), [lbl(m) for m in order])
ax.tick_params(length=0)
color_ticks(ax.get_xticklabels() + ax.get_yticklabels())
ax.plot([-0.5, n_gen - 0.5], [n_gen - 0.5] * 2, color=INK, lw=0.6)
ax.plot([n_gen - 0.5] * 2, [n_gen - 0.5, len(order) - 0.5], color=INK, lw=0.6)
for s_ in ax.spines.values():
    s_.set_visible(False)
cb = fig.colorbar(im, ax=ax, fraction=0.035, pad=0.02, aspect=30)
cb.set_label("Share of prompts answered identically")
cb.ax.tick_params(labelsize=7, length=2)
cb.outline.set_visible(False)
save(fig, "fig6_cross_model_agreement")

# ============================================================ Fig A1  JSD, decision models  (one column)
dec = rq1[rq1.model_type == "decision"]
dorder = dec[dec.persona == "none"].sort_values("JSD").model.tolist()
fig, ax = plt.subplots(figsize=(COL, 2.6))
for i, m in enumerate(dorder):
    v = dec[dec.model == m].set_index("persona").JSD
    ax.plot([v.min(), v.max()], [i, i], color="#dcdcdc", lw=4.5, solid_capstyle="round", zorder=1)
    ax.plot(v["none"], i, "o", ms=5, mfc="white", mec=INK, mew=1.1, zorder=4)
    for p, (c, mk) in P_STYLE.items():
        ax.plot(v[p], i, mk, color=c, ms=3.4, mec="white", mew=0.3, zorder=3)
ax.set_yticks(range(len(dorder)), [lbl(m) for m in dorder])
ax.set_xlabel("Mean JSD between paraphrases")
ax.set_xlim(0, 0.06)
ax.legend(handles=[none_handle] + persona_handles, loc="upper center",
          bbox_to_anchor=(0.4, -0.2), ncol=2)
style(ax, "x")
save(fig, "figA1_decision_jsd")

# ============================================================ Fig A2  invalid rate  (one column)
inv = rq1.pivot(index="model", columns="persona", values="invalid_rate").reindex(
    index=order[::-1], columns=PERSONAS)
inv = inv[(inv > 0.005).any(axis=1)]
fig, ax = plt.subplots(figsize=(COL, 0.24 * len(inv) + 1.0))
im = ax.imshow(inv.values * 100, cmap=LinearSegmentedColormap.from_list(
    "r", ["#f7f7f7", "#f6b98c", "#c4420a"]), vmin=0, vmax=40, aspect="auto")
for (i, j), v in np.ndenumerate(inv.values):
    ax.text(j, i, f"{v * 100:.1f}", ha="center", va="center", fontsize=6,
            color="white" if v > 0.25 else INK)
ax.set_xticks(range(len(PERSONAS)), [P_LBL[p] for p in PERSONAS], fontsize=6.5, rotation=40,
              ha="right", rotation_mode="anchor")
ax.set_yticks(range(len(inv)), [lbl(m) for m in inv.index], fontsize=6.5)
ax.tick_params(length=0)
for s_ in ax.spines.values():
    s_.set_visible(False)
save(fig, "figA2_invalid_rates")