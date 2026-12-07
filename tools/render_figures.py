"""Re-render the profile figures from the manuscript figure scripts in two themes (dark, light), with transparent
backgrounds, so they blend into GitHub's page in either colour mode.

Usage:  python render_figures.py   (writes ../assets/<name>-dark.png and ../assets/<name>-light.png)
The plotted numbers are read by the original scripts from the primary records; nothing is retyped here.
"""
import pathlib
import sys
import types

SCRIPTS = pathlib.Path(r"C:\Users\Koussay\these\paper\manuscript\figures\scripts")
OUT = pathlib.Path(__file__).resolve().parents[1] / "assets"
sys.path.insert(0, str(SCRIPTS))

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import _figstyle as S  # noqa: E402

THEMES = {
    # GitHub dark (#0d1117) / light (#ffffff) page colours
    "dark": dict(INK="#e6edf3", INK2="#9198a1", MUTED="#6e7681", GRID="#262c36", PAGE="#0d1117",
                 SLOT={1: "#58a6ff", 2: "#ff8a5c", 3: "#3fd18b", 4: "#f2c14e"},
                 FILLS=('"#5c4a1c"', '"#17324f"', '"#2a2e35"')),
    "light": dict(INK="#1f2328", INK2="#59636e", MUTED="#818b98", GRID="#e1e4e8", PAGE="#ffffff",
                  SLOT={1: "#0969da", 2: "#e16f24", 3: "#1a7f37", 4: "#bf8700"},
                  FILLS=('"#f3dc9b"', '"#d6e6f8"', '"#e6e5df"')),
    # one variant readable on both page colours (GitHub's <picture> switch follows the OS, not the GitHub theme)
    "neutral": dict(INK="#768390", INK2="#768390", MUTED="#768390", GRID="#76839033", PAGE="none",
                    SLOT={1: "#3b82f6", 2: "#f0883e", 3: "#2ea043", 4: "#d29922"},
                    FILLS=('"#b07d12"', '"#2f63a8"', '"#5b6675"')),
}

JOBS = [("fig1_taumem_mesh.py", "phonon-memory-time"), ("fig4_fdtr_stack.py", "fdtr-setup")]


def patch(theme):
    t = THEMES[theme]
    S.INK, S.INK2, S.MUTED, S.GRID = t["INK"], t["INK2"], t["MUTED"], t["GRID"]
    for k, v in t["SLOT"].items():
        S.SLOT[k] = v
    S.COL_L.update({30: t["SLOT"][1], 100: t["SLOT"][2], 300: t["SLOT"][3], 500: t["SLOT"][4]})
    base = S.apply_style

    def apply_style():
        base()
        plt.rcParams.update({"figure.facecolor": "none", "axes.facecolor": "none", "savefig.facecolor": "none",
                             "axes.edgecolor": t["INK2"], "axes.labelcolor": t["INK"], "xtick.color": t["INK2"],
                             "ytick.color": t["INK2"], "text.color": t["INK"], "grid.color": t["GRID"]})
    S.apply_style = apply_style
    return t


def run(script, name, theme):
    t = patch(theme)
    out = OUT / f"{name}-{theme}.png"

    def save(fig, _name, _record):
        fig.savefig(out, dpi=220, transparent=True)
        print("wrote", out)
    S.save = save
    src = (SCRIPTS / script).read_text(encoding="utf-8")
    src = src.replace('"white"', f'"{t["PAGE"]}"')
    if theme != "light":
        src = src.replace('C_AU, C_ALN, C_SAP = "#f3dc9b", "#d6e6f8", "#e6e5df"',
                          "C_AU, C_ALN, C_SAP = " + ", ".join(t["FILLS"]))
    if theme == "neutral":                  # white labels on the solid layer fills
        for a, b in [('"Au transducer", fontsize=7,', '"Au transducer", color="white", fontsize=7,'),
                     ('"AlN film", fontsize=7.5,', '"AlN film", color="white", fontsize=7.5,'),
                     ('"sapphire substrate", fontsize=7,', '"sapphire substrate", color="white", fontsize=7,'),
                     ('$z$", fontsize=6.5, va="center", color=S.INK2)', '$z$", fontsize=6.5, va="center", color="#dfe5ec")'),
                     ('"semi-infinite", fontsize=6.5, va="center", color=S.INK2)',
                      '"semi-infinite", fontsize=6.5, va="center", color="#dfe5ec")'),
                     ('f"${THICK}$", fontsize=8,', 'f"${THICK}$", color="white", fontsize=8,')]:
            src = src.replace(a, b)
    mod = types.ModuleType("__main__")
    mod.__file__ = str(SCRIPTS / script)
    exec(compile(src, str(SCRIPTS / script), "exec"), mod.__dict__)
    plt.close("all")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for theme in (sys.argv[1:] or THEMES):
        for script, name in JOBS:
            run(script, name, theme)
