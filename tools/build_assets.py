"""Draws the profile SVGs in assets/ (dark and light). Run: python tools/build_assets.py"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
FONT = "'Segoe UI',-apple-system,Roboto,'Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,Consolas,'SF Mono',Menlo,monospace"
THEMES = {
    "dark": dict(bg="#101a2b", line="#2a3a55", text="#eef3fb", mute="#a3b3cc", up="#3fb8a5", down="#ff7a66", acc="#f3bd5b"),
    "light": dict(bg="#f3f7fc", line="#ccd8e8", text="#12203a", mute="#4b5d7a", up="#12806f", down="#c8402c", acc="#8f5c00"),
}
W = 840


def t(x, y, s, size, fill, weight=400, font=FONT, anchor="start"):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>'


def svg(h, label, body, c, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-label="{escape(label)}">'
            f'<style>{css}</style><rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="14" fill="{c["bg"]}" stroke="{c["line"]}"/>{body}</svg>\n')


def hero(c):
    b = [t(40, 74, "Rohit Mahajan", 50, c["text"], 700),
         t(40, 114, "Senior QA Automation Engineer / SDET", 27, c["text"], 500),
         t(40, 150, "FinTech and trading platforms · web, mobile, API", 23, c["mute"])]
    # decorative candles: (open, close, low, high), larger = higher price
    k = [(20,34,14,40),(34,28,22,42),(28,46,24,52),(46,58,40,62),(58,52,46,66),(52,70,48,76),(70,82,64,88),(82,40,30,86),
         (40,56,36,62),(56,72,50,78),(72,66,60,80),(66,86,62,92),(86,98,80,104),(98,92,86,108),(92,112,88,118),(112,124,106,130)]
    base, step, x0 = 318, 47.5, 46
    for i, (o, cl, lo, hi) in enumerate(k):
        bad = i == 7
        col = c["down"] if bad else (c["up"] if cl > o else c["mute"])
        x = x0 + i * step
        b.append(f'<g class="k" style="animation-delay:{i*70}ms"><path d="M{x+11} {base-hi}V{base-lo}" stroke="{col}" stroke-width="2.5"/>'
                 f'<rect x="{x}" y="{base-max(o,cl)}" width="22" height="{abs(o-cl)}" rx="2" fill="{col}"/></g>')
    x = x0 + 7 * step + 11
    b.append(f'<g class="f"><path d="M{x} {base-26}V{base+4}" stroke="{c["down"]}" stroke-width="2" stroke-dasharray="4 4"/>'
             + t(x, base + 28, "defect found, pinned by a test", 22, c["down"], 600, anchor="middle") + '</g>')
    css = ("@media (prefers-reduced-motion:no-preference){.k{animation:r .5s ease-out both}.f{animation:a .6s 1.3s ease-out both}}"
           "@keyframes r{from{opacity:0;transform:translateY(14px)}}@keyframes a{from{opacity:0}}")
    return svg(370, "Rohit Mahajan, Senior QA Automation Engineer / SDET, FinTech and trading platforms", "".join(b), c, css)


def impact(c):
    cells = [("6+", "years in software testing", "text"), ("511", "tests in 3 largest projects", "up"), ("42", "tests pinning real defects", "down"),
             ("7 / 7", "planted bugs caught", "up"), ("192", "rows in API access matrix", "text"), ("3", "browsers in E2E runs", "text")]
    b = [f'<path d="M272 28V240M552 28V240M28 134H812" stroke="{c["line"]}"/>']
    for i, (n, l, col) in enumerate(cells):
        x, y = 28 + (i % 3) * 280 - (0 if i % 3 == 0 else 4), 74 + (i // 3) * 114
        b += [t(x, y, n, 44, c[col], 700), t(x, y + 34, l, 19, c["mute"])]
    return svg(268, "; ".join(f"{n} {l}" for n, l, _ in cells), "".join(b), c)


def timeline(c):
    rows = [("Nov 2019 – Apr 2022", "Software Test Engineer, Codevizor Technologies", "Manual and end-to-end testing of enterprise web apps, UAT", "mute"),
            ("Apr 2022 – Jul 2026", "Senior Quality Analyst, Market Pulse Securities", "Moved Selenium to Playwright; Appium and Maestro on mobile", "up"),
            ("Aug 2026 – now", "Building public QA automation projects", "Trading, banking and e-commerce suites that run in CI", "acc")]
    b = [f'<path d="M48 48V272" stroke="{c["line"]}" stroke-width="3"/>']
    for i, (d, r, s, col) in enumerate(rows):
        y = 48 + i * 112
        b += [f'<circle cx="48" cy="{y}" r="10" fill="{c[col]}" stroke="{c["bg"]}" stroke-width="4"/>',
              t(82, y + 7, d, 20, c[col], 600, MONO), t(82, y + 38, r, 25, c["text"], 600), t(82, y + 68, s, 22, c["mute"])]
    return svg(368, "Career timeline. " + ". ".join(" ".join(r[:3]) for r in rows), "".join(b), c)


OUT.mkdir(exist_ok=True)
for name, c in THEMES.items():
    for fn in (hero, impact, timeline):
        (OUT / f"{fn.__name__}-{name}.svg").write_text(fn(c), encoding="utf-8")
