"""Static figures (matplotlib). Palette: fixed-order categorical slots; diverging
blue <-> orange with a neutral grey midpoint."""
from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

CATEGORICAL = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17",
               "#6a4ce2", "#ec4647"]
INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
DIVERGING = LinearSegmentedColormap.from_list("div", ["#f47230", "#efefef", "#257de0"])


def _style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(AXIS)
    ax.tick_params(colors=INK2, labelsize=9)
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


SEQ_BLUE = LinearSegmentedColormap.from_list("seq", ["#f9f9f9", "#9dc8f7", "#257de0",
                                                     "#0f4a96"])


def cr_heatmap(summary, personas_order, path):
    """RQ1: CR for every model (rows, grouped by type) x persona (columns)."""
    personas = [p for p in personas_order if p in set(summary.persona)]
    order = (summary.drop_duplicates("model")[["model", "model_type"]]
             .sort_values(["model_type", "model"], kind="stable"))
    piv = summary.pivot(index="model", columns="persona", values="CR_mean") \
        .reindex(index=order.model, columns=personas)
    labels = [f"{m}  [{'D' if t == 'decision' else 'G'}]"
              for m, t in zip(order.model, order.model_type)]
    fig, ax = plt.subplots(figsize=(1.3 * len(personas) + 3.2, 0.42 * len(piv) + 1.8))
    im = ax.imshow(piv.values, cmap=SEQ_BLUE, vmin=0, vmax=1, aspect="auto")
    ax.set_xticks(range(len(personas)), personas, rotation=30, ha="right", fontsize=8,
                  color=INK2)
    ax.set_yticks(range(len(piv)), labels, fontsize=8, color=INK2)
    for (i, j), v in np.ndenumerate(piv.values):
        if not np.isnan(v):
            ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=7,
                    color="#ffffff" if v > 0.7 else INK)
    # separator between model types
    n_dec = int((order.model_type == "decision").sum())
    if 0 < n_dec < len(order):
        ax.axhline(n_dec - 0.5, color=INK, lw=1.2)
    for s_ in ax.spines.values():
        s_.set_visible(False)
    cb = fig.colorbar(im, ax=ax, fraction=0.035)
    cb.set_label("Consistency rate", fontsize=8, color=INK2)
    cb.ax.tick_params(labelsize=7, colors=INK2)
    ax.set_title("RQ1 - Consistency across paraphrases  ([D] decision, [G] generative)",
                 color=INK, fontsize=10, loc="left")
    fig.tight_layout()
    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)


def model_type_bars(type_cmp, personas_order, path):
    """RQ3: mean CR per persona, decision vs generative (CI over models)."""
    if type_cmp.empty or type_cmp.model_type.nunique() < 1:
        return
    personas = [p for p in personas_order if p in set(type_cmp.persona)]
    types = [t for t in ("generative", "decision") if t in set(type_cmp.model_type)]
    x, width = np.arange(len(personas)), 0.8 / len(types)
    fig, ax = plt.subplots(figsize=(max(6, 1.1 * len(personas) + 2), 4))
    for i, t in enumerate(types):
        s = type_cmp[type_cmp.model_type == t].set_index("persona").reindex(personas)
        err = np.vstack([s.CR_mean - s.CR_ci_low, s.CR_ci_high - s.CR_mean])
        ax.bar(x + (i - (len(types) - 1) / 2) * width, s.CR_mean, width * 0.92,
               color=CATEGORICAL[i], label=f"{t} (n={int(s.n_models.max())})", yerr=err,
               error_kw=dict(ecolor=INK2, lw=1, capsize=2))
    ax.set_xticks(x, personas, rotation=20, ha="right")
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Mean consistency rate (95% CI over models)", color=INK2, fontsize=9)
    ax.set_title("RQ3 - Decision vs. generative models", color=INK, fontsize=11, loc="left")
    _style(ax)
    ax.legend(frameon=False, fontsize=8, loc="upper left", bbox_to_anchor=(0, -0.22), ncol=2)
    fig.tight_layout()
    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)


def delta_cr_heatmap(effects, path):
    if effects.empty:
        return
    piv = effects.pivot(index="persona", columns="model", values="delta_CR")
    lim = max(0.05, float(np.nanmax(np.abs(piv.values))))
    fig, ax = plt.subplots(figsize=(0.9 * piv.shape[1] + 3, 0.55 * piv.shape[0] + 2.2))
    im = ax.imshow(piv.values, cmap=DIVERGING, vmin=-lim, vmax=lim, aspect="auto")
    ax.set_xticks(range(piv.shape[1]), piv.columns, fontsize=8, color=INK2, rotation=40,
                  ha="right")
    ax.set_yticks(range(piv.shape[0]), piv.index, fontsize=9, color=INK2)
    for (i, j), v in np.ndenumerate(piv.values):
        if not np.isnan(v):
            ax.text(j, i, f"{v:+.2f}", ha="center", va="center", fontsize=7, color=INK)
    for s in ax.spines.values():
        s.set_visible(False)
    cb = fig.colorbar(im, ax=ax, fraction=0.04)
    cb.set_label("ΔCR vs. no persona  (+ stabilises / − amplifies)", fontsize=8, color=INK2)
    cb.ax.tick_params(labelsize=8, colors=INK2)
    ax.set_title("RQ2 - Persona effect on consistency", color=INK, fontsize=11, loc="left")
    fig.tight_layout()
    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)
