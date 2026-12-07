"""Generate animated SVG cards (dark and light) for the research notes, and the light variant of the banner.

Usage: python make_cards.py   -> ../assets/cards/<slug>-{dark,light}.svg, ../assets/banner-light.svg
Each card: a small physics animation on the left (SMIL, renders in GitHub images), title and one line on the right.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "cards"

THEME = {
    "dark": dict(bg0="#0b1220", bg1="#121a2b", stroke="#263247", title="#e6edf3", text="#9fb0c6",
                 a="#58a6ff", b="#a371f7", c="#ff7b72", d="#3fd18b", e="#f2c14e", faint="#33415a"),
    "light": dict(bg0="#f6f8fb", bg1="#eef2f8", stroke="#d5dce6", title="#1f2328", text="#57606a",
                  a="#0969da", b="#8250df", c="#cf222e", d="#1a7f37", e="#bf8700", faint="#c9d3e0"),
}

W, H = 440, 132


def card(slug, title, line, motif, theme):
    t = THEME[theme]
    art = motif(t)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{title}">
  <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg0']}"/><stop offset="1" stop-color="{t['bg1']}"/></linearGradient></defs>
  <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="url(#g)" stroke="{t['stroke']}"/>
  <g transform="translate(14,14)">{art}</g>
  <text x="150" y="52" font-family="Segoe UI,Helvetica Neue,Arial,sans-serif" font-size="16" font-weight="600" fill="{t['title']}">{title}</text>
  <text x="150" y="78" font-family="Segoe UI,Helvetica Neue,Arial,sans-serif" font-size="12.5" fill="{t['text']}">{line[0]}</text>
  <text x="150" y="96" font-family="Segoe UI,Helvetica Neue,Arial,sans-serif" font-size="12.5" fill="{t['text']}">{line[1]}</text>
</svg>
"""


# ------------------------------------------------------------------ motifs (draw in a 120 x 104 box)
def m_bounce(t):   # scale factor a(t): contraction, bounce, expansion; a dot rides the curve
    path = "M4,14 C30,40 44,86 60,86 C76,86 90,40 116,14"
    return f"""<path d="M4,96 H116" stroke="{t['faint']}"/><path d="{path}" fill="none" stroke="{t['a']}" stroke-width="2.2"/>
<circle r="4.5" fill="{t['e']}"><animateMotion dur="4s" repeatCount="indefinite" path="{path}"/></circle>
<text x="56" y="102" font-size="9" fill="{t['text']}" font-family="Georgia,serif" font-style="italic">t</text>"""


def m_vlasov(t):   # two counter-streaming beams rolling into a phase-space vortex
    dots = []
    for i in range(10):
        y = 30 if i % 2 == 0 else 74
        col = t["a"] if y == 30 else t["c"]
        dx = "0;120" if y == 30 else "120;0"
        dots.append(f'<circle r="3" cy="{y}" fill="{col}"><animate attributeName="cx" values="{dx}" dur="4s" begin="{-0.4*i}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="cy" values="{y};52;{y}" dur="4s" begin="{-0.4*i}s" repeatCount="indefinite"/></circle>')
    return f'<ellipse cx="60" cy="52" rx="42" ry="20" fill="none" stroke="{t["faint"]}" stroke-dasharray="3 3"/>' + "".join(dots)


def m_shear(t):    # Kelvin-Helmholtz interface rolling up
    a = "M0,52 C20,40 40,40 60,52 S100,64 120,52"
    b = "M0,52 C20,24 40,30 60,52 S100,80 120,52"
    return f"""<path d="M0,20 H120" stroke="{t['a']}" stroke-width="1.2" marker-end=""/><path d="M120,86 H0" stroke="{t['c']}" stroke-width="1.2"/>
<path fill="none" stroke="{t['b']}" stroke-width="2.4"><animate attributeName="d" values="{a};{b};{a}" dur="3.5s" repeatCount="indefinite"/></path>
<text x="2" y="14" font-size="9" fill="{t['text']}">U</text><text x="2" y="100" font-size="9" fill="{t['text']}">−U</text>"""


def m_symplectic(t):  # orbit with a phase-space trajectory that stays on its torus
    return f"""<ellipse cx="60" cy="52" rx="48" ry="30" fill="none" stroke="{t['faint']}"/>
<ellipse cx="60" cy="52" rx="32" ry="18" fill="none" stroke="{t['faint']}"/>
<circle r="4" fill="{t['a']}"><animateMotion dur="5s" repeatCount="indefinite" path="M108,52 A48,30 0 1,1 12,52 A48,30 0 1,1 108,52"/></circle>
<circle r="3" fill="{t['e']}"><animateMotion dur="3.2s" repeatCount="indefinite" path="M92,52 A32,18 0 1,0 28,52 A32,18 0 1,0 92,52"/></circle>"""


def m_fourier(t):  # grating with diffracted orders pulsing out
    teeth = "".join(f'<rect x="{8+i*14}" y="78" width="7" height="10" fill="{t["a"]}"/>' for i in range(8))
    rays = ""
    for k, ang in enumerate((-40, -20, 0, 20, 40)):
        rays += (f'<line x1="60" y1="76" x2="{60+60*__import__("math").sin(ang*3.14159/180):.1f}" y2="{76-60*__import__("math").cos(ang*3.14159/180):.1f}" '
                 f'stroke="{t["b"]}" stroke-width="1.6"><animate attributeName="stroke-opacity" values="0.1;1;0.1" dur="2.4s" begin="{0.25*k}s" repeatCount="indefinite"/></line>')
    return f'<path d="M0,88 H120" stroke="{t["faint"]}"/>' + teeth + rays


def m_conservation(t):  # a smooth wave steepening into a shock
    a = "M0,70 C30,70 40,30 60,30 C80,30 90,70 120,70"
    b = "M0,70 C30,70 52,30 60,30 C60,30 62,70 120,70"
    return f"""<path d="M0,90 H120" stroke="{t['faint']}"/>
<path fill="none" stroke="{t['c']}" stroke-width="2.4"><animate attributeName="d" values="{a};{b};{b};{a}" keyTimes="0;0.6;0.85;1" dur="4s" repeatCount="indefinite"/></path>"""


def m_turbulence(t):  # cascade: eddies splitting into smaller eddies
    out = ""
    for k, (cx, cy, r) in enumerate([(32, 52, 26), (78, 34, 13), (78, 70, 13), (104, 26, 6), (104, 44, 6), (104, 62, 6), (104, 80, 6)]):
        out += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{t["a"] if r > 20 else t["b"] if r > 10 else t["d"]}" stroke-width="1.8" stroke-dasharray="{r*1.2:.0f} {r*0.6:.0f}">'
                f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="{2+r/8:.1f}s" repeatCount="indefinite"/></circle>')
    return out


def m_nonholo(t):  # a disk rolling without slipping
    return f"""<path d="M0,92 H120" stroke="{t['faint']}"/>
<g><animateTransform attributeName="transform" type="translate" values="0,0;76,0;0,0" dur="5s" repeatCount="indefinite"/>
<g><animateTransform attributeName="transform" type="rotate" values="0 22 70;360 22 70;0 22 70" dur="5s" repeatCount="indefinite"/>
<circle cx="22" cy="70" r="22" fill="none" stroke="{t['a']}" stroke-width="2.2"/><line x1="22" y1="70" x2="22" y2="48" stroke="{t['e']}" stroke-width="2.2"/></g></g>"""


def m_lbm(t):  # D2Q9 lattice velocities pulsing
    out = f'<circle cx="60" cy="52" r="4" fill="{t["e"]}"/>'
    for k, (dx, dy) in enumerate([(1, 0), (0, 1), (-1, 0), (0, -1), (1, 1), (-1, 1), (-1, -1), (1, -1)]):
        L = 36 if k < 4 else 30
        out += (f'<line x1="60" y1="52" x2="{60+L*dx}" y2="{52+L*dy}" stroke="{t["a"] if k < 4 else t["b"]}" stroke-width="2">'
                f'<animate attributeName="stroke-opacity" values="0.15;1;0.15" dur="2s" begin="{0.25*k}s" repeatCount="indefinite"/></line>')
    return out


def m_visco(t):  # a film retracting into a growing rim
    return f"""<rect x="10" y="48" width="110" height="8" fill="{t['faint']}"/>
<circle cy="52" fill="{t['c']}"><animate attributeName="cx" values="110;20" dur="4s" repeatCount="indefinite"/>
<animate attributeName="r" values="5;14" dur="4s" repeatCount="indefinite"/></circle>
<rect y="48" height="8" fill="{t['bg1']}"><animate attributeName="x" values="110;20" dur="4s" repeatCount="indefinite"/>
<animate attributeName="width" values="10;100" dur="4s" repeatCount="indefinite"/></rect>"""


CARDS = [
    ("bounce", "Cosmological bounce", ("Non-singular bounce with string (α′)", "corrections and duality thresholds"), m_bounce),
    ("vlasov", "Vlasov–Poisson two-stream", ("Penrose criterion, Landau response,", "particle-in-cell verification"), m_vlasov),
    ("shear", "Inviscid shear-flow instability", ("Exact theorems and", "Kelvin–Helmholtz modes"), m_shear),
    ("symplectic", "Symplectic integration", ("Modified Hamiltonian, KAM tori,", "long-time accuracy"), m_symplectic),
    ("fourier", "Fourier modal method", ("Diffraction gratings and", "Li's factorization rules"), m_fourier),
    ("conservation", "Hyperbolic conservation laws", ("Weak solutions, shocks", "and entropy conditions"), m_conservation),
    ("turbulence", "Turbulence", ("The four-fifths law and", "anomalous scaling exponents"), m_turbulence),
    ("nonholonomic", "Nonholonomic mechanics", ("Rolling constraints, holonomy", "and attractors"), m_nonholo),
    ("boltzmann", "Boltzmann to Navier–Stokes", ("Chapman–Enskog expansion", "and lattice Boltzmann"), m_lbm),
    ("viscoelastic", "Viscoelastic film retraction", ("Taylor–Culick dynamics,", "Oldroyd-B and FENE-P"), m_visco),
]


def light_banner():
    s = (ROOT / "assets" / "banner.svg").read_text(encoding="utf-8")
    rep = {'stop-color="#070b14"': 'stop-color="#f4f7fc"', 'stop-color="#0d1b2e"': 'stop-color="#e8eff9"',
           'stop-color="#131026"': 'stop-color="#efeaf9"', 'stop-color="#f0f6fc"': 'stop-color="#0d1b2e"',
           'stop-color="#c9d7ea"': 'stop-color="#2e4a6e"', "fill: #8b9bb4": "fill: #6b7c96",
           "fill: #9fb3cf": "fill: #3b4f6b", "fill: #c9a86a": "fill: #9a6b16", 'fill="#58a6ff"': 'fill="#0969da"',
           'stroke="#8b949e" stroke-opacity="0.07"': 'stroke="#1f2328" stroke-opacity="0.06"'}
    for k, v in rep.items():
        s = s.replace(k, v)
    (ROOT / "assets" / "banner-light.svg").write_text(s, encoding="utf-8")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for slug, title, line, motif in CARDS:
        for theme in ("dark",):    # one self-contained dark tile reads well on both GitHub themes
            (OUT / f"{slug}-{theme}.svg").write_text(card(slug, title, line, motif, theme), encoding="utf-8")
    print("cards:", len(list(OUT.glob("*.svg"))))
