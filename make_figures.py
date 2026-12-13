"""Results figures from report.md.

Set REPORT and OUT below, then run this file (e.g. the Run button in PyCharm).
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

# ---------------------------------------------------------------- style
INK, INK2, GRID, AXIS = "#191919", "#5c5c5c", "#e7e7e7", "#bdbdbd"
TYPE_COL = {"generative": "#6a4ce2", "decision": "#00a383"}
TYPE_LBL = {"generative": "Generative (tool/thinking)", "decision": "Decision"}
DIVERGING = LinearSegmentedColormap.from_list("div", ["#e8590c", "#f4f4f4", "#1c7ed6"])
SEQ = LinearSegmentedColormap.from_list("seq", ["#f7f7f7", "#b9d7f6", "#4a90d9", "#123f78"])
PERSONAS = ["none", "self", "economist", "conservative_economist", "business_person",
            "healthcare_provider"]
P_LBL = {"none": "No persona", "self": "Self", "economist": "Economist",
         "conservative_economist": "Conservative\neconomist", "business_person": "Business\nperson",
         "healthcare_provider": "Healthcare\nprovider"}
P_LBL1 = {k: v.replace("\n", " ") for k, v in P_LBL.items()}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": AXIS,
                     "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.titlecolor": INK, "axes.titlesize": 10.5, "axes.titleweight": "bold",
                     "axes.titlelocation": "left", "legend.frameon": False})


def style(ax, grid="y"):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    if grid:
        getattr(ax, f"{grid}axis").grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=300, bbox_inches="tight")
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight")
    plt.close(fig)
    print("saved", name)


T = {h: d for h, d in tables(REPORT) if not h.startswith("RQ3")}
rq3 = [d for h, d in tables(REPORT) if h.startswith("RQ3")]
rq1 = T["RQ1 - Consistency per model and persona"]
rq2 = T["RQ2 - Does a persona stabilise or amplify sensitivity?"]
pa = T["Cross-model pairwise agreement (PA)"]
types_cmp, type_test = rq3[0], rq3[1]

mtype = rq1.drop_duplicates("model").set_index("model").model_type
base = rq1[rq1.persona == "none"].set_index("model")
# order: generative block then decision block, each sorted by baseline CR
order = (base.reset_index().sort_values(["model_type", "CR_mean"], ascending=[False, True])
         .model.tolist())   # generative first (g > d alphabetically), ascending CR

# ============================================================ Fig 1  RQ1
fig, ax = plt.subplots(figsize=(7.2, 6.2))
ypos = {m: i for i, m in enumerate(order)}
rng = rq1.groupby("model").CR_mean.agg(["min", "max"])
for m in order:
    y, t = ypos[m], mtype[m]
    b = base.loc[m]
    ax.errorbar(b.CR_mean, y, xerr=[[b.CR_mean - b.CR_ci_low], [b.CR_ci_high - b.CR_mean]],
                fmt="o", color=TYPE_COL[t], ms=6, capsize=2.5, lw=1.2, zorder=3)
n_gen = int((mtype[order] == "generative").sum())
ax.axhline(n_gen - 0.5, color=AXIS, lw=0.8, ls="--")
for t, (lo, hi) in {"generative": (0, n_gen), "decision": (n_gen, len(order))}.items():
    mean = base.loc[order[lo:hi], "CR_mean"].mean()
    ax.plot([mean, mean], [lo - 0.45, hi - 0.55], color=TYPE_COL[t], lw=1, ls=":")
    ax.text(0.953, (lo + hi - 1) / 2, f"{TYPE_LBL[t].replace(' (', chr(10) + '(')}\nmean CR = {mean:.3f}",
            va="center", ha="left", fontsize=8.5, color=TYPE_COL[t], fontweight="bold",
            clip_on=False)
ax.set_yticks(range(len(order)), order)
ax.set_xlim(0.75, 0.95)
ax.set_xlabel("Consistency rate (CR) across the original and 3 human paraphrases")
#ax.set_title("Figure 1. Paraphrase consistency per model (no persona)")
style(ax, "x")
fig.text(0.01, -0.02, "Dot = consistency rate with no persona; line = 95% bootstrap CI over "
         "100 questions; dotted line = group mean.", fontsize=7.5, color=INK2)
save(fig, "fig1_rq1_consistency_per_model")

# ============================================================ Fig 3  RQ2 persona spread
P_STYLE = {"self": ("#257de0", "o"), "economist": ("#f2a600", "s"),
           "conservative_economist": ("#d6336c", "D"), "business_person": ("#495057", "^"),
           "healthcare_provider": ("#f76707", "v")}
fig, ax = plt.subplots(figsize=(7.6, 6.6))
for m in order:
    y = ypos[m]
    v = rq1[rq1.model == m].set_index("persona").CR_mean
    ax.plot([v.min(), v.max()], [y, y], color="#d9d9d9", lw=7, solid_capstyle="round", zorder=1)
    b = base.loc[m]
    ax.plot([b.CR_ci_low, b.CR_ci_high], [y, y], color=INK2, lw=1, zorder=2)
    for e in (b.CR_ci_low, b.CR_ci_high):
        ax.plot([e, e], [y - 0.18, y + 0.18], color=INK2, lw=1, zorder=2)
    ax.plot(b.CR_mean, y, "o", ms=7.5, mfc="white", mec=INK, mew=1.6, zorder=4)
    for p, (c, mk) in P_STYLE.items():
        ax.plot(v[p], y, mk, color=c, ms=5.2, mec="white", mew=0.5, alpha=0.95, zorder=3)
ax.axhline(n_gen - 0.5, color=AXIS, lw=0.8, ls="--")
ax.set_yticks(range(len(order)), order)
for lbl in ax.get_yticklabels():
    lbl.set_color(TYPE_COL[mtype[lbl.get_text()]])
ax.set_xlim(0.76, 0.95)
ax.set_xlabel("Consistency rate (CR)")
#ax.set_title("Figure 2. Where each persona puts each model's consistency")
style(ax, "x")
handles = [plt.Line2D([], [], marker="o", ls="", ms=7.5, mfc="white", mec=INK, mew=1.6,
                      label="No persona (95% CI)")]
handles += [plt.Line2D([], [], marker=mk, ls="", color=c, ms=6, label=P_LBL1[p])
            for p, (c, mk) in P_STYLE.items()]
ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.45, -0.08), ncol=3,
          fontsize=8)
fig.text(0.01, -0.12, "Grey bar = range across all 6 conditions. A persona marker outside the "
         "no-persona CI suggests a change;\nthe paired test is in Figure 3. "
         "Model names: purple = generative, green = decision.", fontsize=7.5, color=INK2)
save(fig, "fig2_rq2_persona_spread")

# ============================================================ Fig 3  RQ2 delta heatmap
pers5 = PERSONAS[1:]
d = rq2.copy()
d["sig"] = (d.delta_CR_ci_low > 0) | (d.delta_CR_ci_high < 0)
piv = d.pivot(index="model", columns="persona", values="delta_CR").reindex(index=order[::-1],
                                                                         columns=pers5)
sig = d.pivot(index="model", columns="persona", values="sig").reindex(index=order[::-1],
                                                                    columns=pers5)
fig, ax = plt.subplots(figsize=(6.6, 6.4))
lim = 0.08
im = ax.imshow(piv.values, cmap=DIVERGING, vmin=-lim, vmax=lim, aspect="auto")
for (i, j), v in np.ndenumerate(piv.values):
    s = bool(sig.values[i, j])
    ax.text(j, i, f"{v:+.3f}" + ("*" if s else ""), ha="center", va="center",
            fontsize=7.5, color=INK, fontweight="bold" if s else "normal")
    if s:
        ax.add_patch(plt.Rectangle((j - 0.5, i - 0.5), 1, 1, fill=False, ec=INK, lw=1.2))
ax.set_xticks(range(len(pers5)), [P_LBL[p] for p in pers5], fontsize=8)
ax.set_yticks(range(len(piv)), piv.index, fontsize=8)
for lbl in ax.get_yticklabels():
    lbl.set_color(TYPE_COL[mtype[lbl.get_text()]])
ax.axhline(len(order) - n_gen - 0.5, color=INK, lw=1.2)
for s_ in ax.spines.values():
    s_.set_visible(False)
cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02)
cb.set_label("ΔCR vs. no persona  (− amplifies · + stabilises)")
cb.outline.set_visible(False)
#ax.set_title("Figure 3. Change in consistency with each persona (ΔCR)")
fig.text(0.01, -0.02, "* boxed: 95% bootstrap CI excludes 0 (none survive Holm-corrected "
         "Wilcoxon tests). Model names: purple = generative, green = decision.",
         fontsize=7.5, color=INK2)
save(fig, "fig3_rq2_delta_cr_heatmap")

# ============================================================ Fig 4  persona steers answers, not stability
fig, axes = plt.subplots(1, 2, figsize=(9.2, 3.8), sharey=False)
rng_ = np.random.default_rng(3)
for ax, col, ttl, ylab in [
        (axes[0], "answer_shift_rate", "(a) How much the persona changes the answer",
         "Answer-shift rate vs. no persona"),
        (axes[1], "delta_CR", "(b) How much it changes consistency",
         "ΔCR vs. no persona")]:
    for k, t in enumerate(["generative", "decision"]):
        for j, p in enumerate(pers5):
            v = rq2[(rq2.model_type == t) & (rq2.persona == p)][col].values
            x = j + (k - 0.5) * 0.32
            ax.scatter(x + rng_.uniform(-0.07, 0.07, len(v)), v, s=14, color=TYPE_COL[t],
                       alpha=0.45, lw=0, zorder=2)
            ax.plot([x - 0.12, x + 0.12], [v.mean()] * 2, color=TYPE_COL[t], lw=2.2, zorder=3)
    ax.set_xticks(range(len(pers5)), [P_LBL[p] for p in pers5], fontsize=8)
    #ax.set_title(ttl, fontsize=9.5)
    ax.set_ylabel(ylab)
    style(ax)
axes[1].axhline(0, color=INK2, lw=0.8)
axes[0].set_ylim(0, 0.6)
handles = [plt.Line2D([], [], color=TYPE_COL[t], marker="o", lw=2.2, ms=5, label=TYPE_LBL[t])
           for t in ["generative", "decision"]]
fig.legend(handles=handles, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.04))
fig.suptitle("Figure 4. Personas change what models answer, not how consistently they answer",
             x=0.01, ha="left", y=1.1, fontsize=10.5, fontweight="bold", color=INK)
fig.text(0.01, -0.06, "Dots = individual models; bars = mean per model type.", fontsize=7.5,
         color=INK2)
fig.tight_layout()
save(fig, "fig4_rq2_answer_shift_vs_delta_cr")

# ============================================================ Fig 5  RQ3
fig, ax = plt.subplots(figsize=(8.2, 3.9))
tt = type_test.set_index("persona")
for k, t in enumerate(["generative", "decision"]):
    for j, p in enumerate(PERSONAS):
        v = rq1[(rq1.model_type == t) & (rq1.persona == p)].CR_mean.values
        x = j + (k - 0.5) * 0.34
        ax.scatter(x + rng_.uniform(-0.07, 0.07, len(v)), v, s=16, color=TYPE_COL[t],
                   alpha=0.4, lw=0, zorder=2)
        r = types_cmp[(types_cmp.model_type == t) & (types_cmp.persona == p)].iloc[0]
        ax.errorbar(x, r.CR_mean, yerr=[[r.CR_mean - r.CR_ci_low], [r.CR_ci_high - r.CR_mean]],
                    fmt="o", color=TYPE_COL[t], ms=6, capsize=3, lw=1.4, zorder=3,
                    label=f"{TYPE_LBL[t]} (n={int(r.n_models)})" if j == 0 else None)
for j, p in enumerate(PERSONAS):
    r = tt.loc[p]
    ax.text(j, 0.928, f"Δ={r.difference:+.3f}\np={r.mannwhitney_p:.3f}\n"
            f"p_Holm={r.mannwhitney_p_holm:.2f}", ha="center", va="bottom", fontsize=7,
            color=INK2)
ax.set_xticks(range(len(PERSONAS)), [P_LBL[p] for p in PERSONAS], fontsize=8)
ax.set_ylim(0.76, 0.965)
ax.set_ylabel("Consistency rate (CR)")
#ax.set_title("Figure 5. Decision vs. generative models", pad=34)
ax.legend(loc="lower left", fontsize=8, ncol=2)
style(ax)
fig.text(0.01, -0.03, "Dots = individual models; marker = mean over models with 95% bootstrap "
         "CI over models. Δ = decision − generative; Mann–Whitney U.", fontsize=7.5, color=INK2)
save(fig, "fig5_rq3_decision_vs_generative")

# ============================================================ Fig 6  cross-model agreement
pers = "none"
M = pd.DataFrame(np.nan, index=order, columns=order)
for r in pa.itertuples(index=False):
    a, b, v = r.model_1, r.model_2, getattr(r, pers)
    if a in M.index and b in M.index:
        M.loc[a, b] = M.loc[b, a] = v
for m_ in order:
    M.loc[m_, m_] = 1.0
fig, ax = plt.subplots(figsize=(7.4, 6.6))
mask = np.triu(np.ones_like(M.values, dtype=bool), k=1)
im = ax.imshow(np.where(mask, np.nan, M.values), cmap=SEQ, vmin=0.2, vmax=0.9)
for (i, j), v in np.ndenumerate(M.values):
    if i > j:
        ax.text(j, i, f"{v:.2f}".lstrip("0"), ha="center", va="center", fontsize=5.6,
                color="white" if v > 0.7 else INK)
ax.set_xticks(range(len(order)), order, rotation=60, ha="right", fontsize=7)
ax.set_yticks(range(len(order)), order, fontsize=7)
for lbl in ax.get_xticklabels() + ax.get_yticklabels():
    lbl.set_color(TYPE_COL[mtype[lbl.get_text()]])
for v in (n_gen - 0.5,):
    ax.axhline(v, color=INK, lw=0.8)
    ax.axvline(v, color=INK, lw=0.8)
for s_ in ax.spines.values():
    s_.set_visible(False)
cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02)
cb.set_label("Share of identical prompts answered identically")
cb.outline.set_visible(False)
#ax.set_title("Figure 6. Cross-model agreement (no persona)")
save(fig, "fig6_cross_model_agreement")

# ============================================================ Fig A1  JSD (decision only)
dec = rq1[rq1.model_type == "decision"]
dorder = dec[dec.persona == "none"].sort_values("JSD").model.tolist()
fig, ax = plt.subplots(figsize=(6.8, 4.4))
for i, m in enumerate(dorder):
    v = dec[dec.model == m].set_index("persona").JSD
    ax.plot([v.min(), v.max()], [i, i], color="#d9d9d9", lw=7, solid_capstyle="round", zorder=1)
    ax.plot(v["none"], i, "o", ms=7.5, mfc="white", mec=INK, mew=1.6, zorder=4)
    for p, (c, mk) in P_STYLE.items():
        ax.plot(v[p], i, mk, color=c, ms=5.2, mec="white", mew=0.5, alpha=0.95, zorder=3)
ax.set_yticks(range(len(dorder)), dorder, fontsize=8)
ax.set_xlabel("Mean Jensen–Shannon divergence between paraphrases (0 = identical; lower = more stable)")
ax.set_xlim(0, 0.06)
#ax.set_title("Figure A1. Shift in decision models' option probabilities")
style(ax, "x")
handles = [plt.Line2D([], [], marker="o", ls="", ms=7.5, mfc="white", mec=INK, mew=1.6,
                      label="No persona")]
handles += [plt.Line2D([], [], marker=mk, ls="", color=c, ms=6, label=P_LBL1[p])
            for p, (c, mk) in P_STYLE.items()]
ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.45, -0.14), ncol=3, fontsize=8)
fig.text(0.01, -0.2, "Grey bar = range across all 6 conditions. Markers further right = "
         "probabilities shift more between wordings.", fontsize=7.5, color=INK2)
save(fig, "figA1_decision_jsd")

# ============================================================ Fig A2  invalid rate
inv = rq1.pivot(index="model", columns="persona", values="invalid_rate").reindex(
    index=order[::-1], columns=PERSONAS)
inv = inv[(inv > 0.005).any(axis=1)]
fig, ax = plt.subplots(figsize=(6.6, 0.42 * len(inv) + 1.5))
im = ax.imshow(inv.values * 100, cmap=LinearSegmentedColormap.from_list(
    "r", ["#f7f7f7", "#f6b98c", "#c4420a"]), vmin=0, vmax=40, aspect="auto")
for (i, j), v in np.ndenumerate(inv.values):
    ax.text(j, i, f"{v * 100:.1f}%", ha="center", va="center", fontsize=7.5,
            color="white" if v > 0.25 else INK)
ax.set_xticks(range(len(PERSONAS)), [P_LBL[p] for p in PERSONAS], fontsize=8)
ax.set_yticks(range(len(inv)), inv.index, fontsize=8)
for s_ in ax.spines.values():
    s_.set_visible(False)
#ax.set_title("Figure A2. Invalid or refused answers (models above 0.5%)")
fig.text(0.01, -0.06, "All decision models: 0%. Invalid answers count as their own "
         "category in CR.", fontsize=7.5, color=INK2)
save(fig, "figA2_invalid_rates")
