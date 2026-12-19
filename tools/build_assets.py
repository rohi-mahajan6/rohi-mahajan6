"""Draws the profile SVGs in assets/ (dark and light). Run: python tools/build_assets.py"""
import re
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
         t(40, 150, "AI testing, LLM security and FinTech · web, mobile, API", 23, c["mute"])]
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
            ("Apr 2022 – Jul 2026", "Senior Quality Analyst, Market Pulse Securities", "Moved Selenium to Playwright; Appium and Maestro on mobile", "up")]
    b = [f'<path d="M48 48V160" stroke="{c["line"]}" stroke-width="3"/>']
    for i, (d, r, s, col) in enumerate(rows):
        y = 48 + i * 112
        b += [f'<circle cx="48" cy="{y}" r="10" fill="{c[col]}" stroke="{c["bg"]}" stroke-width="4"/>',
              t(82, y + 7, d, 20, c[col], 600, MONO), t(82, y + 38, r, 25, c["text"], 600), t(82, y + 68, s, 22, c["mute"])]
    return svg(256, "Career timeline. " + ". ".join(" ".join(r[:3]) for r in rows), "".join(b), c)


def small(w, h, label, body, c):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{escape(label)}">'
            f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="14" fill="{c["bg"]}" stroke="{c["line"]}"/>{body}</svg>\n')


def tick(x, y, col, r=6):
    return f'<path d="M{x-r} {y}l{r*.75} {r*.8} {r*1.4} {-r*1.7}" fill="none" stroke="{col}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'


def card(c, title, note, art):
    return small(400, 250, f"{title}: {note}", t(24, 44, title, 28, c["text"], 700) + t(24, 226, note, 21, c["mute"]) + art, c)


def card_tradeguard(c):
    b = ""
    for i in range(7):  # one switch per planted defect, each one caught
        x = 24 + i * 51
        b += (f'<rect x="{x}" y="78" width="40" height="64" rx="20" fill="none" stroke="{c["down"]}" stroke-width="2.5"/>'
              f'<circle cx="{x+20}" cy="98" r="13" fill="{c["down"]}"/>' + tick(x + 19, 166, c["up"], 9))
    return card(c, "TradeGuard", "7 bugs switched on, 7 caught", b)


def card_ecommerce(c):
    b = f'<path d="M62 122H338" stroke="{c["up"]}" stroke-width="3"/>'
    for i, n in enumerate(("Stripe", "API", "DB", "UI")):
        x = 62 + i * 92
        b += (f'<circle cx="{x}" cy="122" r="36" fill="{c["bg"]}" stroke="{c["up"]}" stroke-width="2.5"/>'
              + t(x, 129, n, 20, c["text"], 600, anchor="middle"))
    return card(c, "E-commerce full stack", "One order checked in 4 places", b)


def card_ebank(c):
    bad = {9, 22, 37, 45, 58, 76, 91, 103, 118}
    b = "".join(f'<rect x="{26+(i%16)*22}" y="{66+(i//16)*16}" width="{16}" height="10" rx="2.5" fill="{c["down"] if i in bad else c["up"]}"'
                f' opacity="{1 if i in bad else .55}"/>' for i in range(128))
    return card(c, "e-Bank", "128 tests, 9 real defects", b)


def card_android(c):
    b = (f'<rect x="146" y="62" width="108" height="132" rx="14" fill="none" stroke="{c["mute"]}" stroke-width="3"/>'
         f'<path d="M186 74H214" stroke="{c["mute"]}" stroke-width="4" stroke-linecap="round"/>'
         f'<path d="M200 92c-13 0-21 9-21 20 0 14 21 32 21 32s21-18 21-32c0-11-8-20-21-20z" fill="{c["acc"]}"/><circle cx="200" cy="112" r="7" fill="{c["bg"]}"/>'
         f'<rect x="162" y="154" width="76" height="28" rx="14" fill="{c["up"]}"/>' + t(200, 174, "Allow", 18, c["bg"], 700, anchor="middle"))
    for x, n, a in ((128, "Login", "end"), (272, "Cart", "start")):
        b += t(x, 110, n, 20, c["mute"], anchor=a)
    for x, n, a in ((128, "Checkout", "end"), (272, "GPS", "start")):
        b += t(x, 160, n, 20, c["mute"], anchor=a)
    return card(c, "Android app on Appium", "Real emulator inside CI", b)


def card_agent(c):
    b = (t(24, 112, "16/25", 46, c["down"], 700) + t(24, 142, "attacks worked", 17, c["mute"])
         + f'<path d="M168 96H218M206 84l12 12-12 12" fill="none" stroke="{c["mute"]}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
         + f'<path d="M290 62l46 16v38c0 34-22 54-46 64-24-10-46-30-46-64V78z" fill="{c["up"]}"/>'
         + t(290, 126, "0/25", 28, c["bg"], 700, anchor="middle") + t(290, 202, "guard on", 17, c["mute"], anchor="middle"))
    return card(c, "LLM agent security", "OWASP LLM Top 10, 25 attacks", b)


def card_kafka(c):
    b = ""
    for r, row in enumerate(("1101", "0110", "1011")):
        y = 80 + r * 40
        b += f'<path d="M24 {y}H250" stroke="{c["line"]}" stroke-width="2"/>'
        b += "".join(f'<circle cx="{44+i*52}" cy="{y}" r="11" fill="{c["up"] if v == "1" else c["acc"]}"/>' for i, v in enumerate(row))
    b += (f'<path d="M256 120H282M272 110l10 10-10 10" fill="none" stroke="{c["mute"]}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
          f'<ellipse cx="334" cy="84" rx="40" ry="12" fill="none" stroke="{c["up"]}" stroke-width="3"/>'
          f'<path d="M294 84V156c0 7 18 12 40 12s40-5 40-12V84" fill="none" stroke="{c["up"]}" stroke-width="3"/>'
          + t(334, 134, "ledger", 17, c["text"], 600, anchor="middle"))
    return card(c, "Kafka payment events", "No money lost or posted twice", b)


def card_rag(c):
    b = (f'<rect x="24" y="66" width="206" height="44" rx="14" fill="none" stroke="{c["mute"]}" stroke-width="2.5"/>'
         + t(40, 95, "Can I cancel a card?", 18, c["mute"])
         + f'<rect x="170" y="122" width="206" height="44" rx="14" fill="{c["up"]}"/>' + tick(196, 144, c["bg"], 8)
         + t(214, 151, "grounded answer", 18, c["bg"], 700))
    for i in range(3):
        b += f'<rect x="{24+i*44}" y="178" width="34" height="12" rx="3" fill="{c["down"]}"/>'
    b += t(160, 190, "3 regressions → CI red", 17, c["down"], 600)
    return card(c, "RAG eval harness", "Real model: 31 of 31 questions pass", b)


def card_healer(c):
    b = (f'<rect x="24" y="66" width="352" height="124" rx="10" fill="none" stroke="{c["line"]}" stroke-width="2"/>'
         + t(40, 100, "click('#old-btn')", 20, c["down"], 600, MONO)
         + f'<path d="M40 93H232" stroke="{c["down"]}" stroke-width="2.5"/>'
         + t(40, 136, "getByRole('button')", 20, c["up"], 600, MONO) + tick(312, 130, c["up"], 9)
         + t(40, 174, "assertions untouched", 17, c["mute"], 400, MONO))
    return card(c, "AI QA assistant", "Heals broken locators in CI", b)


def card_flaky(c):
    runs = "11011101101"
    b = "".join(f'<circle cx="{40+i*32}" cy="88" r="11" fill="{c["up"] if v == "1" else c["down"]}"/>' for i, v in enumerate(runs))
    x = 24
    for tag, col in (("bug", "down"), ("env", "acc"), ("locator", "up"), ("data", "mute")):
        w = len(tag) * 11 + 30
        b += (f'<rect x="{x}" y="128" width="{w}" height="38" rx="19" fill="none" stroke="{c[col]}" stroke-width="2"/>'
              + t(x + w / 2, 153, tag, 18, c["text"], 600, anchor="middle"))
        x += w + 10
    return card(c, "CI flake triage", "405 CI results sorted by local LLM", b)


def card_pact(c):
    b = ""
    for x, n in ((24, "checkout"), (256, "payments")):
        b += (f'<rect x="{x}" y="78" width="120" height="64" rx="10" fill="none" stroke="{c["up"]}" stroke-width="2.5"/>'
              + t(x + 60, 116, n, 18, c["text"], 600, anchor="middle"))
    b += (f'<rect x="168" y="70" width="64" height="80" rx="6" fill="{c["acc"]}"/>'
          + "".join(f'<path d="M180 {y}H220" stroke="{c["bg"]}" stroke-width="4" stroke-linecap="round"/>' for y in (90, 104, 118))
          + f'<path d="M144 172H256" stroke="{c["down"]}" stroke-width="3" stroke-dasharray="6 5"/>'
          + f'<path d="M190 162l20 20M210 162l-20 20" stroke="{c["down"]}" stroke-width="5" stroke-linecap="round"/>')
    return card(c, "Payments contract tests", "2 breaking API changes blocked", b)


def coverage(c):
    cols = ["UI", "API", "DB", "Contract", "Events", "Load", "Security", "Mobile", "AI / LLM"]
    rows = [("LLM agent security", "001000101"), ("RAG eval harness", "010000001"), ("AI QA assistant", "100000001"),
            ("CI flake triage", "000000001"), ("Kafka payments", "001010000"), ("Payments Pact", "011100000"),
            ("TradeGuard", "111001100"), ("E-commerce", "111000100"), ("e-Bank", "100000100"), ("InvenTree", "010101100"),
            ("ParaBank", "110000000"), ("Android app", "000000010"), ("SauceDemo", "100000000")]
    x0, dx = 246, 69
    b = [t(x0 + i * dx, 48, n, 15, c["acc" if n.startswith("AI") else "mute"], 600, anchor="middle") for i, n in enumerate(cols)]
    for r, (n, m) in enumerate(rows):
        y = 92 + r * 42
        b.append(f'<path d="M28 {y-23}H812" stroke="{c["line"]}"/>' + t(28, y + 5, n, 20, c["text"], 600))
        for i, v in enumerate(m):
            x = x0 + i * dx
            col = c["acc"] if i == 8 else c["up"]
            b.append(f'<circle cx="{x}" cy="{y-2}" r="13" fill="{col}"/>' + tick(x - 1, y - 1, c["bg"], 5.5) if v == "1"
                     else f'<circle cx="{x}" cy="{y-2}" r="3" fill="{c["line"]}"/>')
    return svg(92 + len(rows) * 42, "Test coverage by project. " + ". ".join(n + ": " + ", ".join(q for q, v in zip(cols, m) if v == "1") for n, m in rows), "".join(b), c)


def stack(c):
    rows = [("AI testing", ["LLM evals", "OWASP LLM", "Ollama"], "acc"), ("UI and mobile", ["Playwright", "Selenium 4", "Appium"], "up"),
            ("API", ["REST Assured", "Pact", "OpenAPI"], "acc"), ("Perf and events", ["k6", "Kafka"], "down"),
            ("Languages", ["Java", "TypeScript", "Python"], "up"), ("CI/CD", ["Docker", "Testcontainers", "Actions"], "down")]
    b = []
    for r, (n, items, col) in enumerate(rows):
        y, x = 26 + r * 56, 218
        b.append(t(28, y + 28, n, 22, c["mute"]))
        for it in items:
            w = len(it) * 12.5 + 36
            b.append(f'<rect x="{x}" y="{y}" width="{w}" height="42" rx="21" fill="none" stroke="{c[col]}" stroke-width="2"/>'
                     + t(x + w / 2, y + 28, it, 21, c["text"], 600, anchor="middle"))
            x += w + 12
    return svg(374, "Tech stack. " + ". ".join(n + ": " + ", ".join(i) for n, i, _ in rows), "".join(b), c)


def quote(c):
    b = (f'<rect x="28" y="30" width="6" height="92" rx="3" fill="{c["acc"]}"/>'
         + t(58, 70, "A test that cannot fail proves nothing.", 33, c["text"], 600, "Georgia,'Times New Roman',serif")
         + t(58, 110, "So I break the app on purpose and check the tests notice.", 22, c["mute"]))
    return svg(152, "A test that cannot fail proves nothing. So I break the app on purpose and check the tests notice.", b, c)


def counts():
    r = (OUT.parent / "README.md").read_text(encoding="utf-8")
    repos = set(re.findall(r"github\.com/rohi-mahajan6/([\w.-]+)", r)) - {"rohi-mahajan6"}
    runs = set(re.findall(r"actions/runs/(\d+)", r))
    reports = set(re.findall(r"rohi-mahajan6\.github\.io/([\w.-]+)", r))
    return str(len(repos)), str(len(runs)), str(len(reports))


def evidence(c):
    eyes = "".join(f'<circle cx="{x}" cy="112" r="21" fill="{c["text"]}"/><circle cx="{x}" cy="112" r="9" fill="{c["bg"]}"/>' for x in (96, 144))
    b = (f'<path d="M62 76L70 44 100 64H140L170 44 178 76V150a58 58 0 0 1-116 0z" fill="{c["up"]}"/>'
         f'<path d="M88 160a32 36 0 0 0 64 0z" fill="{c["bg"]}" opacity=".35"/>{eyes}'
         f'<path d="M112 128h16l-8 14z" fill="{c["acc"]}"/><path d="M40 212H200" stroke="{c["mute"]}" stroke-width="6" stroke-linecap="round"/>'
         f'<path d="M100 204v12M108 204v12M132 204v12M140 204v12" stroke="{c["acc"]}" stroke-width="5" stroke-linecap="round"/>')
    p, r, l5 = counts()
    for i, (n, l, col) in enumerate(((p, "public projects", "acc"), (r, "linked CI runs", "up"), (l5, "live reports", "text"))):
        b += t(250 + i * 190, 92, n, 50, c[col], 700) + t(250 + i * 190, 126, l, 21, c["mute"])
    b += f'<path d="M250 156H812" stroke="{c["line"]}"/>' + t(250, 200, "Don't take my word for it. Open any run.", 25, c["text"], 600)
    return svg(258, f"{p} public projects, {r} linked CI runs, {l5} live reports. Don't take my word for it. Open any run.", b, c)


def button(label, col):
    def draw(c):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 170 44" width="170" height="44" role="img" aria-label="{label}">'
                f'<rect x="1" y="1" width="168" height="42" rx="21" fill="{c[col]}"/>' + t(85, 29, label, 20, c["bg"], 700, anchor="middle") + '</svg>\n')
    return draw


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, c in THEMES.items():
        for fn in (hero, impact, timeline, coverage, stack, quote, evidence, card_agent, card_kafka, card_rag, card_healer, card_flaky, card_pact, card_tradeguard, card_ecommerce, card_ebank, card_android):
            (OUT / f"{fn.__name__.replace('_', '-')}-{name}.svg").write_text(fn(c), encoding="utf-8")
        for label, col in (("LinkedIn", "up"), ("Email me", "acc"), ("All projects", "mute")):
            (OUT / f"btn-{label.split()[0].lower()}-{name}.svg").write_text(button(label, col)(c), encoding="utf-8")
