"""Profile figure: simulated spreading of a blood drop (D = 2 mm, U = 4 m/s; Basilisk, 256 cells per diameter),
Newtonian vs shear-thinning blood models, rendered in dark and light themes with a transparent background.
Data: the run logs of the scoping campaign (contact-line radius r_cl, main-body radius for the eta_0 bound)."""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

RUNS = pathlib.Path(r"C:\Users\Koussay\ResearchLab\orchestration\campaigns"
                    r"\20261122-154140-blood-free-surface-scoping\experiments\runs")
OUT = pathlib.Path(__file__).resolve().parents[1] / "assets"

THEMES = {"dark": dict(ink="#e6edf3", ink2="#9198a1", grid="#262c36",
                       c=["#58a6ff", "#ff8a5c", "#3fd18b", "#f2c14e"]),
          "light": dict(ink="#1f2328", ink2="#59636e", grid="#e1e4e8",
                        c=["#0969da", "#e16f24", "#1a7f37", "#bf8700"]),
          "neutral": dict(ink="#768390", ink2="#768390", grid="#76839033",
                          c=["#3b82f6", "#f0883e", "#2ea043", "#d29922"])}
CASES = [("N_L10", "rcl", "Newtonian, high-shear viscosity", "-"),
         ("CY_L10", "rcl", "Carreau–Yasuda blood", (0, (5, 2))),
         ("SK_L10", "rcl", "Sisko blood (Laan et al. 2014 fit)", (0, (1.5, 1.5))),
         ("N0c_L10", "rmax_main", "Newtonian, zero-shear viscosity", (0, (6, 2, 1, 2)))]


def load(tag, col):
    d = np.genfromtxt(RUNS / tag / "log.csv", delimiter=",", names=True)
    return d["t"], 2.0 * d[col]          # diameter / D


for theme, t in THEMES.items():
    plt.rcParams.update({"font.size": 9, "text.color": t["ink"], "axes.labelcolor": t["ink"],
                         "xtick.color": t["ink2"], "ytick.color": t["ink2"], "axes.edgecolor": t["ink2"],
                         "font.family": "DejaVu Sans"})
    fig, ax = plt.subplots(figsize=(5.2, 3.3))
    for (tag, col, lab, ls), c in zip(CASES, t["c"]):
        tt, dd = load(tag, col)
        ax.plot(tt, dd, color=c, ls=ls, lw=2.0, label=lab)
    ax.axhline(3.59, color=t["ink2"], lw=0.9, ls=(0, (3, 3)))
    ax.text(0.05, 3.66, "Laan et al. (2014) correlation", color=t["ink2"], fontsize=8)
    ax.set_xlabel("time after contact,  t U / D")
    ax.set_ylabel("spreading diameter / D")
    ax.set_xlim(0, 4.3)
    ax.set_ylim(0, 4.3)
    ax.grid(color=t["grid"], lw=0.6)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(frameon=False, fontsize=7.6, loc="lower right")
    fig.tight_layout()
    out = OUT / f"blood-drop-spreading-{theme}.png"
    fig.savefig(out, dpi=220, transparent=True)
    plt.close(fig)
    print("wrote", out)
