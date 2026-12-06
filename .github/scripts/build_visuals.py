#!/usr/bin/env python3
"""Builds every SVG used by the profile README into assets/.
Pure standard library.  Run from the repo root:  python .github/scripts/build_visuals.py
To restyle everything, edit the PALETTE block below and run it again.
"""
import math, os
from xml.sax.saxutils import escape as esc

W = 880
SERIF = "Georgia,'Times New Roman',serif"
SANS = "'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

# ------------------------------------------------------------------ PALETTE (edit me)
PALETTE = {
    "dark": dict(bg1="#17122E", bg2="#0C1A33", ink="#F6F2FF", mut="#ABA5C9", panel="#FFFFFF", pop=".075",
                 line="#FFFFFF", lop=".16", shadow="#000000", shop=".42", bar="#FFFFFF", barop=".06",
                 coral="#FF7B8C", apricot="#FFB46B", mint="#4EDDB2", peri="#93A4FF", rose="#FF7CC0", win="#241E48"),
    "light": dict(bg1="#FFF4F1", bg2="#ECF0FF", ink="#1E1838", mut="#675F88", panel="#FFFFFF", pop=".80",
                  line="#1E1838", lop=".10", shadow="#5A4B8A", shop=".25", bar="#1E1838", barop=".05",
                  coral="#E5445A", apricot="#E08418", mint="#0C9F78", peri="#4B5FE0", rose="#D6368F", win="#FFFFFF"),
}
CSS = ("@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}"
       "@keyframes fade{from{opacity:0}to{opacity:1}}"
       "@keyframes fl{from{transform:translateY(-4px)}to{transform:translateY(5px)}}"
       ".ln{stroke-dasharray:1;animation:draw 1.8s cubic-bezier(.35,.7,.2,1) .4s both}"
       ".fd{animation:fade 1.2s ease 1.2s both}"
       ".fl{animation:fl 6s ease-in-out infinite alternate}"
       "@media (prefers-reduced-motion:reduce){.ln,.fd,.fl{animation:none}}")


# ------------------------------------------------------------------ helpers
def wrap(w, h, title, desc, body, css=CSS):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">'
            f'<title id="t">{esc(title)}</title><desc id="d">{esc(desc)}</desc><style>{css}</style>{body}</svg>')


def txt(x, y, s, size=14, wt=400, fill="#000", anchor="start", fam=SANS, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{wt}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{esc(s)}</text>')


def defs(p, uid=""):
    return (f'<defs><linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{p["bg1"]}"/><stop offset="1" stop-color="{p["bg2"]}"/></linearGradient>'
            + "".join(f'<radialGradient id="g{n}{uid}"><stop offset="0" stop-color="{p[c]}" stop-opacity=".5"/><stop offset="1" stop-color="{p[c]}" stop-opacity="0"/></radialGradient>'
                      for n, c in (("A", "coral"), ("B", "mint"), ("C", "peri")))
            + f'<filter id="sh{uid}" x="-25%" y="-25%" width="150%" height="160%"><feDropShadow dx="0" dy="12" stdDeviation="14" flood-color="{p["shadow"]}" flood-opacity="{p["shop"]}"/></filter>'
            f'<filter id="ss{uid}" x="-25%" y="-25%" width="150%" height="170%"><feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="{p["shadow"]}" flood-opacity="{float(p["shop"])*.8:.2f}"/></filter></defs>')


def backdrop(p, w, h, rx=30, glows=True, uid=""):
    s = f'<clipPath id="cp{uid}"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath><rect width="{w}" height="{h}" rx="{rx}" fill="url(#bg{uid})"/>'
    if glows:
        s += (f'<g clip-path="url(#cp{uid})"><circle cx="90" cy="40" r="300" fill="url(#gA{uid})"/><circle cx="{w-60}" cy="{h+30}" r="330" fill="url(#gB{uid})"/>'
              f'<circle cx="{w-30}" cy="20" r="240" fill="url(#gC{uid})"/></g>')
    return s + f'<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="{rx-.75}" fill="none" stroke="{p["line"]}" stroke-opacity="{p["lop"]}" stroke-width="1.5"/>'


def glass(p, x, y, w, h, rx=16, shadow="sh", uid=""):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{p["panel"]}" fill-opacity="{p["pop"]}" filter="url(#{shadow}{uid})"/>'
            f'<rect x="{x+.5}" y="{y+.5}" width="{w-1}" height="{h-1}" rx="{rx-.5}" fill="none" stroke="{p["line"]}" stroke-opacity="{p["lop"]}"/>')


def window(p, x, y, w, h, title, body, rot=0, dur=6, delay=0, uid=""):
    cx, cy = x + w / 2, y + h / 2
    b = f'<g transform="rotate({rot} {cx} {cy})"><g class="fl" style="animation-duration:{dur}s;animation-delay:{delay}s">'
    b += (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="{p["win"]}" filter="url(#sh{uid})"/>'
          f'<rect x="{x+.5}" y="{y+.5}" width="{w-1}" height="{h-1}" rx="15.5" fill="none" stroke="{p["line"]}" stroke-opacity="{p["lop"]}"/>')
    b += f'<path d="M{x} {y+30}V{y+16}a16 16 0 0 1 16 -16H{x+w-16}a16 16 0 0 1 16 16V{y+30}Z" fill="{p["bar"]}" fill-opacity="{p["barop"]}"/>'
    for i, c in enumerate(("#FF5F57", "#FEBC2E", "#28C840")):
        b += f'<circle cx="{x+16+i*14}" cy="{y+15}" r="4.2" fill="{c}"/>'
    b += txt(x + 68, y + 19, title, 11, 600, p["mut"])
    b += f'<g transform="translate({x} {y})">{body}</g></g></g>'
    return b


def smooth(pts):
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(len(pts) - 1):
        p0 = pts[max(i - 1, 0)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(i + 2, len(pts) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d


def series(n, x0, x1, y0, y1, a=0, b=None):
    """Seasonal-looking demo series mapped to pixel space (higher value = higher on screen)."""
    b = n if b is None else b
    pts = []
    for i in range(a, b):
        v = .46 + .13 * math.sin(i * .62) + .011 * i + .035 * math.sin(i * 1.7)
        pts.append((x0 + (x1 - x0) * i / (n - 1), y1 - (y1 - y0) * min(v, 1)))
    return pts


def chip(p, x, y, label, color, size=13):
    w = len(label) * size * .56 + 38
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="32" rx="16" fill="{p["panel"]}" fill-opacity="{float(p["pop"])*1.1:.2f}"/>'
            f'<rect x="{x+.5}" y="{y+.5}" width="{w-1:.0f}" height="31" rx="15.5" fill="none" stroke="{p["line"]}" stroke-opacity="{p["lop"]}"/>'
            f'<circle cx="{x+17}" cy="{y+16}" r="4.5" fill="{color}"/>' + txt(x + 29, y + 21, label, size, 600, p["ink"])), w


def write(name, svg):
    os.makedirs("assets", exist_ok=True)
    with open(f"assets/{name}.svg", "w", encoding="utf-8") as f:
        f.write(svg)


# ------------------------------------------------------------------ HERO
def sql_lines(p):
    K, F, N, M = p["coral"], p["apricot"], p["mint"], p["mut"]
    I = p["ink"]
    return [
        [("SELECT", K), (" card_id, amount,", I)],
        [("  ", I), ("LAG", F), ("(amount) ", I), ("OVER", K), (" (", I)],
        [("    ", I), ("PARTITION BY", K), (" card_id", I)],
        [("    ", I), ("ORDER BY", K), (" ts", I)],
        [("  ) ", I), ("AS", K), (" prev_amount", I)],
        [("FROM", K), (" transactions", I)],
        [("WHERE", K), (" amount > ", I), ("5", N), (" * prev_amount;", I)],
    ]


def hero(theme):
    p = PALETTE[theme]
    H = 480
    b = defs(p) + backdrop(p, W, H)
    # left column
    b += (f'<path d="M62 84a6 6 0 1 1 12 0c0 5-6 11-6 11s-6-6-6-11z" fill="{p["coral"]}"/><circle cx="68" cy="84" r="2.2" fill="{p["bg1"]}"/>'
          + txt(84, 90, "THRISSUR, KERALA", 12, 700, p["apricot"], extra='letter-spacing="2.6"'))
    b += txt(60, 166, "Parvathy M", 64, 700, p["ink"], fam=SERIF, extra='letter-spacing="-1.5"')
    b += txt(62, 214, "I turn messy data into clear,", 25, 400, p["ink"], fam=SERIF, extra='font-style="italic"')
    b += txt(62, 246, "useful answers.", 25, 400, p["apricot"], fam=SERIF, extra='font-style="italic"')
    cols = [p["coral"], p["peri"], p["mint"], p["apricot"], p["rose"], p["mint"]]
    rows = [["Data Analytics", "Machine Learning", "NLP"], ["SQL", "Forecasting", "Dashboards"]]
    k = 0
    for r, row in enumerate(rows):
        x = 60
        for lab in row:
            c, w_ = chip(p, x, 296 + r * 44, lab, cols[k], 12.5); b += c; x += w_ + 8; k += 1
    b += txt(62, 418, "Fraud detection, forecasting, NLP and dashboards.", 13.5, 400, p["mut"])
    # --- window A: forecast chart
    wa, ha = 372, 200
    act = series(36, 24, wa - 24, 84, ha - 22, 0, 24)
    fc = series(36, 24, wa - 24, 84, ha - 22, 23, 36)
    band = "".join(f"{x:.1f},{y-6-(i*1.6):.1f} " for i, (x, y) in enumerate(fc)) + "".join(f"{x:.1f},{y+6+(i*1.6):.1f} " for i, (x, y) in reversed(list(enumerate(fc))))
    ca = "".join(f'<line x1="24" y1="{74+i*30}" x2="{wa-24}" y2="{74+i*30}" stroke="{p["line"]}" stroke-opacity=".09"/>' for i in range(4))
    ca += f'<line x1="{fc[0][0]:.1f}" y1="68" x2="{fc[0][0]:.1f}" y2="{ha-14}" stroke="{p["line"]}" stroke-opacity=".22" stroke-dasharray="3 4"/>'
    ca += f'<polygon class="fd" points="{band}" fill="{p["apricot"]}" fill-opacity=".22"/>'
    ca += f'<path class="ln" pathLength="1" d="{smooth(act)}" fill="none" stroke="{p["peri"]}" stroke-width="3" stroke-linecap="round"/>'
    ca += f'<path class="fd" d="{smooth(fc)}" fill="none" stroke="{p["apricot"]}" stroke-width="3" stroke-dasharray="1 7" stroke-linecap="round"/>'
    ca += f'<circle class="fd" cx="{fc[0][0]:.1f}" cy="{fc[0][1]:.1f}" r="5" fill="{p["win"]}" stroke="{p["peri"]}" stroke-width="3"/>'
    ca += f'<circle cx="28" cy="50" r="4" fill="{p["peri"]}"/>' + txt(38, 54, "Actual", 11.5, 600, p["ink"]) + f'<circle cx="86" cy="50" r="4" fill="{p["apricot"]}"/>' + txt(96, 54, "Forecast", 11.5, 600, p["ink"])
    ca += txt(wa - 24, ha - 10, "6 months ahead", 11.5, 400, p["mut"], "end")
    b += window(p, 466, 70, wa, ha, "sales_forecast", ca, -1.5, 7, 0)
    # --- window B: SQL
    wb, hb = 268, 166
    cb = ""
    for i, segs in enumerate(sql_lines(p)):
        ts = "".join(f'<tspan fill="{c}">{esc(s)}</tspan>' for s, c in segs)
        cb += f'<text x="16" y="{52+i*16}" font-family="{MONO}" font-size="11.5" xml:space="preserve">{ts}</text>'
    b += window(p, 448, 262, wb, hb, "fraud_rules.sql", cb, -2.5, 6, .8)
    # --- window C: neural net
    wc, hc = 176, 168
    layers = [3, 4, 2]
    xs = [32, wc / 2, wc - 32]
    pos = [[(xs[i], 56 + (n_ - 1) * -0 + (k - (n_ - 1) / 2) * 24 + 22) for k in range(n_)] for i, n_ in enumerate(layers)]
    cc = ""
    for i in range(2):
        for a in pos[i]:
            for c_ in pos[i + 1]:
                cc += f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{c_[0]:.0f}" y2="{c_[1]:.0f}" stroke="{p["line"]}" stroke-opacity=".16"/>'
    hl = [pos[0][1], pos[1][2], pos[2][0]]
    cc += f'<polyline points="{" ".join(f"{x:.0f},{y:.0f}" for x, y in hl)}" fill="none" stroke="{p["mint"]}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
    for i, L in enumerate(pos):
        for (x, y) in L:
            on = (x, y) in hl
            cc += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="6.5" fill="{p["mint"] if on else p["bg1"]}" stroke="{p["mint"] if on else p["peri"]}" stroke-width="2.2"/>'
    cc += txt(wc / 2, hc - 30, "Random Forest", 12.5, 700, p["ink"], "middle") + txt(wc / 2, hc - 13, "98.41% accuracy", 12, 600, p["mint"], "middle")
    b += window(p, 696, 268, wc, hc, "classifier", cc, 3, 8, 1.4)
    # --- window D: NLP
    wd, hd = 176, 96
    cd = (f'<rect x="10" y="39" width="49" height="21" rx="6" fill="{p["coral"]}" fill-opacity=".30"/><rect x="92" y="39" width="56" height="21" rx="6" fill="{p["coral"]}" fill-opacity=".30"/>'
          + txt(14, 54, "Verify", 12, 700, p["ink"]) + txt(64, 54, "your", 12, 400, p["mut"]) + txt(96, 54, "account", 12, 700, p["ink"]) + txt(153, 54, "now", 12, 400, p["mut"])
          + f'<rect x="10" y="68" width="78" height="20" rx="10" fill="{p["coral"]}"/>' + txt(49, 82, "PHISHING", 10.5, 800, "#FFFFFF", "middle", extra='letter-spacing="1"'))
    b += window(p, 700, 22, wd, hd, "email_scan", cd, 3, 5, .4)
    return wrap(W, H, "Parvathy M, data analytics, machine learning and NLP",
                "Portrait banner: the name Parvathy M with the line I turn messy data into clear, useful answers, field tags for Data Analytics, Machine Learning, NLP, SQL, Forecasting and Dashboards, and floating windows showing a sales forecast chart, a SQL fraud rule, a neural-network classifier and a phishing-email scan.", b)



# ------------------------------------------------------------------ glyphs and icon tiles
def glyph(name, c="#FFFFFF"):
    st = f'fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
    if name == "chart":
        return (f'<rect x="-15" y="-14" width="30" height="28" rx="5" {st}/><path d="M-15 -6H15" {st}/>'
                f'<rect x="-9" y="1" width="4.5" height="7" rx="1" fill="{c}"/><rect x="-2.2" y="-3" width="4.5" height="11" rx="1" fill="{c}"/><rect x="4.5" y="-7" width="4.5" height="15" rx="1" fill="{c}"/>')
    if name == "sparkle":
        sp = "M0 -14C1.5 -5 5 -1.5 14 0C5 1.5 1.5 5 0 14C-1.5 5 -5 1.5 -14 0C-5 -1.5 -1.5 -5 0 -14Z"
        return f'<path d="{sp}" fill="{c}"/><path d="{sp}" transform="translate(11 -11) scale(.38)" fill="{c}"/>'
    if name == "cap":
        return (f'<path d="M0 -13L17 -5L0 3L-17 -5Z" fill="{c}"/><path d="M-10 1V9C-5 14 5 14 10 9V1" {st}/><path d="M17 -5V8" {st}/>')
    if name == "mail":
        return f'<rect x="-15" y="-11" width="30" height="22" rx="5" {st}/><path d="M-14 -8L0 3L14 -8" {st}/>'
    if name == "fork":
        return (f'<path d="M0 15V3M0 3L-11 -7M0 3V-11M0 3L11 -7" {st}/>'
                f'<circle cx="-11" cy="-9" r="3.2" fill="{c}"/><circle cx="0" cy="-13" r="3.2" fill="{c}"/><circle cx="11" cy="-9" r="3.2" fill="{c}"/>')
    if name == "check":
        return f'<circle cx="-2" cy="-2" r="10" {st}/><path d="M5.5 5.5L14 14" {st}/><path d="M-7 -2L-3 2L3 -6" {st}/>'
    if name == "compare":
        return (f'<path d="M-15 14H15" {st}/><rect x="-12" y="-2" width="9" height="12" rx="2" fill="{c}" fill-opacity=".45" stroke="{c}" stroke-width="2.4"/>'
                f'<rect x="3" y="-13" width="9" height="23" rx="2" fill="{c}"/>')
    if name == "globe":
        return (f'<circle r="14" {st}/><ellipse rx="5.5" ry="14" {st}/><path d="M-14 0H14" {st}/>')
    if name == "in":
        return f'<text x="0" y="9" font-family="{SANS}" font-size="25" font-weight="800" fill="{c}" text-anchor="middle">in</text>'
    return ""


def icon_tile(p, x, y, size, g1, g2, name, uid, shid="ss"):
    r = size * .30
    gid = f"ig{uid}"
    s = (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{g1}"/><stop offset="1" stop-color="{g2}"/></linearGradient>'
         f'<clipPath id="ic{uid}"><rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{r}"/></clipPath></defs>')
    s += f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{r}" fill="url(#{gid})" filter="url(#{shid})"/>'
    s += (f'<g clip-path="url(#ic{uid})"><ellipse cx="{x+size/2}" cy="{y-size*.1}" rx="{size*.75}" ry="{size*.55}" fill="#FFFFFF" fill-opacity=".22"/></g>'
          f'<rect x="{x+.5}" y="{y+.5}" width="{size-1}" height="{size-1}" rx="{r}" fill="none" stroke="#FFFFFF" stroke-opacity=".35"/>')
    sc = size / 68
    s += f'<g transform="translate({x+size/2} {y+size/2}) scale({sc:.3f})">{glyph(name)}</g>'
    return s


NAV = [("projects", "Projects", "coral", "apricot", "chart"), ("skills", "Skills", "mint", "peri", "sparkle"),
       ("training", "Education", "peri", "rose", "cap"), ("contact", "Contact", "rose", "coral", "mail")]


def nav(theme, i):
    p = PALETTE[theme]
    slug, label, a, b_, g = NAV[i]
    body = defs(p) + icon_tile(p, 66, 14, 68, p[a], p[b_], g, "n")
    body += txt(100, 118, label, 16, 700, p["ink"], "middle")
    return wrap(200, 132, f"Go to {label}", f"Icon button that jumps to the {label} section.", body, "")


def divider(theme):
    p = PALETTE[theme]
    b = (f'<defs><linearGradient id="dg" x1="0" x2="1"><stop offset="0" stop-color="{p["coral"]}" stop-opacity="0"/><stop offset=".25" stop-color="{p["coral"]}"/>'
         f'<stop offset=".5" stop-color="{p["apricot"]}"/><stop offset=".75" stop-color="{p["mint"]}"/><stop offset="1" stop-color="{p["mint"]}" stop-opacity="0"/></linearGradient></defs>'
         f'<rect x="0" y="11" width="{W}" height="2.5" rx="1.25" fill="url(#dg)"/>'
         f'<path d="M{W/2} 2l9 10.2-9 10.2-9-10.2z" fill="{p["apricot"]}"/><path d="M{W/2} 6.5l5 5.7-5 5.7-5-5.7z" fill="{p["bg1"]}"/>')
    return wrap(W, 24, "Section divider", "A thin gradient line with a diamond in the middle.", b, "")


# ------------------------------------------------------------------ project cards
CARDS = [
    ("redflag", "RedFlag", "Fraud detection in pure SQL", "12", "fraud patterns", "MySQL, window functions", "coral", "https://github.com/ParvathyM155/redflag-sql"),
    ("sales", "Sales forecasting", "Retail analytics across 8 stores", "73K", "transactions cleaned", "Pandas, Streamlit", "mint", "https://github.com/ParvathyM155/retail-sales-forecasting"),
    ("phishing", "Phishing detection", "NLP classification of emails", "98.41%", "accuracy", "TF-IDF, Random Forest", "peri", "https://github.com/ParvathyM155/phishing-email-detection"),
    ("reviewer", "Project Reviewer", "Recruiter-style README scoring", "3", "scores per README", "NLP, GitHub API", "apricot", "https://github.com/ParvathyM155/AI-Github-Project-Reviewer"),
]
CW, CH = 436, 318


def vis_redflag(p):
    nodes = [(54, 118), (110, 60), (110, 150), (176, 100), (236, 52), (250, 140), (312, 96), (366, 58), (372, 138), (170, 28), (300, 28)]
    edges = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (3, 5), (5, 6), (4, 6), (6, 7), (6, 8), (1, 9), (4, 10)]
    chain = [(0, 1), (1, 3), (3, 5), (5, 6), (6, 8)]
    s = "".join(f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]+12}" x2="{nodes[b][0]}" y2="{nodes[b][1]+12}" stroke="{p["line"]}" stroke-opacity=".2" stroke-width="1.6"/>' for a, b in edges)
    s += "".join(f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]+12}" x2="{nodes[b][0]}" y2="{nodes[b][1]+12}" stroke="{p["coral"]}" stroke-width="3.4" stroke-linecap="round"/>' for a, b in chain)
    for i, (x, y) in enumerate(nodes):
        hot = any(i in e for e in chain)
        if hot:
            s += f'<circle cx="{x}" cy="{y+12}" r="15" fill="{p["coral"]}" fill-opacity=".2"/>'
        s += f'<circle cx="{x}" cy="{y+12}" r="{8 if hot else 6}" fill="{p["coral"] if hot else p["win"]}" stroke="{p["coral"] if hot else p["mut"]}" stroke-width="2.2"/>'
    s += txt(400, 20, "money-mule chain", 11, 600, p["coral"], "end")
    return s


def vis_sales(p):
    w, h = 412, 176
    act = series(40, 22, w - 22, 36, h - 32, 0, 27)
    fc = series(40, 22, w - 22, 36, h - 32, 26, 40)
    band = "".join(f"{x:.1f},{y-6-(i*1.5):.1f} " for i, (x, y) in enumerate(fc)) + "".join(f"{x:.1f},{y+6+(i*1.5):.1f} " for i, (x, y) in reversed(list(enumerate(fc))))
    s = "".join(f'<line x1="22" y1="{34+i*35}" x2="{w-22}" y2="{34+i*35}" stroke="{p["line"]}" stroke-opacity=".09"/>' for i in range(4))
    s += f'<line x1="{fc[0][0]:.1f}" y1="22" x2="{fc[0][0]:.1f}" y2="{h-18}" stroke="{p["line"]}" stroke-opacity=".22" stroke-dasharray="3 4"/>'
    s += f'<polygon points="{band}" fill="{p["apricot"]}" fill-opacity=".22"/>'
    s += f'<path d="{smooth(act)}" fill="none" stroke="{p["mint"]}" stroke-width="3.2" stroke-linecap="round"/>'
    s += f'<path d="{smooth(fc)}" fill="none" stroke="{p["apricot"]}" stroke-width="3.2" stroke-dasharray="1 7" stroke-linecap="round"/>'
    s += f'<circle cx="{fc[0][0]:.1f}" cy="{fc[0][1]:.1f}" r="5" fill="{p["win"]}" stroke="{p["mint"]}" stroke-width="3"/>'
    s += txt(22, 18, "Actual", 11, 600, p["mint"]) + txt(70, 18, "Forecast", 11, 600, p["apricot"]) + txt(w - 22, h - 6, "Holt-Winters vs seasonal-naive baseline", 11, 400, p["mut"], "end")
    return s


def vis_phishing(p):
    s = f'<g transform="rotate(-5 90 90)"><rect x="26" y="34" width="150" height="104" rx="10" fill="{p["win"]}" stroke="{p["line"]}" stroke-opacity=".25" filter="url(#ss)"/>'
    s += f'<rect x="40" y="48" width="64" height="8" rx="4" fill="{p["peri"]}" fill-opacity=".6"/>'
    s += "".join(f'<rect x="40" y="{66+i*14}" width="{[118,100,108][i]}" height="6" rx="3" fill="{p["line"]}" fill-opacity=".16"/>' for i in range(3))
    s += f'<rect x="40" y="108" width="86" height="9" rx="4.5" fill="{p["coral"]}" fill-opacity=".85"/>'
    s += f'<circle cx="160" cy="46" r="15" fill="{p["coral"]}"/><path d="M160 38v9" stroke="#FFF" stroke-width="3" stroke-linecap="round"/><circle cx="160" cy="53" r="1.8" fill="#FFF"/></g>'
    names, hs = ["LogReg", "Forest", "Bayes", "Neural"], [82, 118, 74, 90]
    for i, (n, hh) in enumerate(zip(names, hs)):
        x = 232 + i * 44
        on = n == "Forest"
        s += f'<rect x="{x}" y="{152-hh}" width="30" height="{hh}" rx="7" fill="{p["peri"] if on else p["line"]}" fill-opacity="{1 if on else .2}"/>'
        s += txt(x + 15, 168, n, 10, 600, p["ink"] if on else p["mut"], "middle")
    s += txt(262 + 0, 152 - 118 - 8, "98.41%", 12.5, 800, p["peri"], "middle")
    return s


def vis_reviewer(p):
    s = f'<rect x="30" y="22" width="128" height="140" rx="10" fill="{p["win"]}" stroke="{p["line"]}" stroke-opacity=".25" filter="url(#ss)"/>'
    s += f'<rect x="44" y="38" width="70" height="11" rx="5" fill="{p["apricot"]}"/>'
    s += "".join(f'<rect x="44" y="{62+i*13}" width="{[96,82,90,70,88,60][i]}" height="5.5" rx="2.7" fill="{p["line"]}" fill-opacity=".16"/>' for i in range(6))
    s += f'<rect x="44" y="144" width="40" height="10" rx="5" fill="{p["mint"]}" fill-opacity=".8"/>'
    cx, cy, R = 300, 92, 58
    ang = [-90, 30, 150]
    pt = lambda a, r_: (cx + r_ * math.cos(math.radians(a)), cy + r_ * math.sin(math.radians(a)))
    for k in (1, .66, .33):
        s += f'<polygon points="{" ".join("%.1f,%.1f" % pt(a, R*k) for a in ang)}" fill="none" stroke="{p["line"]}" stroke-opacity=".16"/>'
    for a in ang:
        x, y = pt(a, R); s += f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{p["line"]}" stroke-opacity=".16"/>'
    vals = [.86, .7, .8]
    s += f'<polygon points="{" ".join("%.1f,%.1f" % pt(a, R*v) for a, v in zip(ang, vals))}" fill="{p["apricot"]}" fill-opacity=".3" stroke="{p["apricot"]}" stroke-width="2.6" stroke-linejoin="round"/>'
    for a, v in zip(ang, vals):
        x, y = pt(a, R * v); s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{p["win"]}" stroke="{p["apricot"]}" stroke-width="2.6"/>'
    s += txt(cx, 22, "Professionalism", 11, 600, p["ink"], "middle") + txt(cx + 62, 170, "Hiring appeal", 11, 600, p["ink"], "middle") + txt(cx - 66, 170, "ATS keywords", 11, 600, p["ink"], "middle")
    return s


VIS = {"redflag": vis_redflag, "sales": vis_sales, "phishing": vis_phishing, "reviewer": vis_reviewer}


def card(theme, slug, title, sub, big, cap, tags, accent):
    p = PALETTE[theme]
    b = defs(p, "c") + backdrop(p, CW, CH, 26, True, "c")
    b = b.replace('cx="90" cy="40" r="300"', 'cx="60" cy="40" r="220"').replace(f'cx="{CW-60}" cy="{CH+30}" r="330"', f'cx="{CW-40}" cy="{CH}" r="240"')
    b += f'<rect x="12" y="12" width="{CW-24}" height="188" rx="16" fill="{p["bar"]}" fill-opacity="{float(p["barop"])*1.6:.2f}"/>'
    b += f'<g transform="translate(12 12)">{VIS[slug](p)}</g>'
    b += txt(24, 236, title, 24, 700, p["ink"], fam=SERIF) + txt(24, 258, sub, 13.5, 400, p["mut"])
    wbig = len(big) * 10 + len(cap) * 7.3 + 42
    b += f'<rect x="24" y="274" width="{wbig:.0f}" height="30" rx="15" fill="{p[accent]}"/>'
    b += txt(38, 294, big, 15, 800, "#14102A", fam=SERIF) + txt(38 + len(big) * 10 + 10, 294, cap, 12.5, 700, "#14102A")
    b += txt(CW - 24, 294, tags, 12, 400, p["mut"], "end")
    return wrap(CW, CH, f"{title}: {sub}", f"Project card for {title}, {sub}. Headline result: {big} {cap}. Built with {tags}.", b)


# ------------------------------------------------------------------ HOW I WORK rows
HOW = [
    ("fork", "coral", "apricot", "The question picks the route",
     "Some projects are pure SQL, some are Excel or plain pandas and NumPy, and others need machine learning. I reach for the simplest tool that answers the question."),
    ("check", "mint", "peri", "Check the data before trusting it",
     "Mixed date formats, duplicates, typos, missing values and inconsistent salary or transaction formats get fixed and verified first, so the analysis rests on data I trust."),
    ("compare", "peri", "rose", "Compare before I conclude",
     "I test alternatives side by side, such as several classifiers on the same metrics, or from-scratch models against scikit-learn, instead of trusting a single result."),
    ("chart", "apricot", "coral", "Finish with something usable",
     "Most projects end as a dashboard, an app, a report or a website, not just a notebook."),
]


def wrap_text(s, n):
    out, line = [], ""
    for wd in s.split():
        if len(line) + len(wd) + 1 > n and line:
            out.append(line); line = wd
        else:
            line = (line + " " + wd).strip()
    return out + [line]


def how(theme, i):
    p = PALETTE[theme]
    g, a, b_, title, body = HOW[i]
    H = 132
    s = defs(p, "h") + glass(p, 14, 12, W - 28, 106, 26, "ss", "h")
    s += icon_tile(p, 38, 31, 68, p[a], p[b_], g, "h", "ssh")
    s += txt(W - 44, 104, str(i + 1), 84, 700, p["ink"], "end", SERIF, 'fill-opacity=".07"')
    s += txt(134, 54, title, 22, 700, p["ink"], fam=SERIF)
    for k, ln in enumerate(wrap_text(body, 92)):
        s += txt(134, 79 + k * 20, ln, 14, 400, p["mut"])
    return wrap(W, H, title, body, s, "")


# ------------------------------------------------------------------ SKILLS bento
SKILLS = [
    ("Languages", "peri", "chart", ["Python", "SQL", "R", "Java", "C", "Kotlin"]),
    ("Analysis", "coral", "check", ["Data cleaning", "SQL", "EDA", "Statistics", "Joins", "Window functions", "Excel", "Pivot tables"]),
    ("Visualisation", "apricot", "chart", ["Power BI", "Streamlit", "Plotly", "Matplotlib", "Seaborn", "Excel"]),
    ("ML and NLP", "rose", "sparkle", ["scikit-learn", "Statsmodels", "KMeans", "PCA", "Holt-Winters", "SHAP", "TF-IDF", "spaCy"]),
    ("Tools", "mint", "compare", ["Pandas", "NumPy", "MySQL", "BigQuery", "GCP", "Git", "GitHub", "Jupyter"]),
    ("Development", "peri", "globe", ["Flask", "HTML", "CSS", "JavaScript", "APIs", "Android"]),
]


def skills(theme):
    p = PALETTE[theme]
    TW, G = 276, 14
    layout = []
    for name, acc, gl, items in SKILLS:
        x, y, rows = 0, 0, 1
        pos = []
        for it in items:
            w = len(it) * 7.0 + 24
            if x + w > TW - 36:
                x, y = 0, y + 36; rows += 1
            pos.append((x, y, w, it)); x += w + 8
        layout.append((name, acc, gl, pos, 66 + rows * 36 + 6))
    h1, h2 = max(l[4] for l in layout[:3]), max(l[4] for l in layout[3:])
    H = h1 + h2 + G + 24
    b = defs(p, "s")
    for i, (name, acc, gl, pos, _h) in enumerate(layout):
        col, row = i % 3, i // 3
        x0, y0 = col * (TW + G) + 12, 10 + (0 if row == 0 else h1 + G)
        th = h1 if row == 0 else h2
        b += glass(p, x0, y0, TW, th, 24, "ss", "s")
        b += f'<g transform="translate({x0+TW-46} {y0+38}) scale(2.3)" opacity=".09">{glyph(gl, p["ink"])}</g>'
        b += f'<circle cx="{x0+30}" cy="{y0+34}" r="6" fill="{p[acc]}"/>' + txt(x0 + 46, y0 + 41, name, 19, 700, p["ink"], fam=SERIF)
        for (cx_, cy_, w, it) in pos:
            X, Y = x0 + 18 + cx_, y0 + 62 + cy_
            b += f'<rect x="{X:.0f}" y="{Y}" width="{w:.0f}" height="28" rx="14" fill="{p[acc]}" fill-opacity=".15"/><rect x="{X+.5:.1f}" y="{Y+.5}" width="{w-1:.0f}" height="27" rx="13.5" fill="none" stroke="{p[acc]}" stroke-opacity=".45"/>'
            b += txt(X + w / 2, Y + 18.5, it, 12.5, 600, p["ink"], "middle")
    desc = "; ".join(f"{n}: {', '.join(i)}" for n, _a, _g, i in SKILLS)
    return wrap(W, H, "Skills", "Six skill groups. " + desc + ".", b, "")


# ------------------------------------------------------------------ TRAINING strip
def training(theme):
    p = PALETTE[theme]
    items = [("4", "internships", "coral"), ("3", "certifications", "apricot"), ("2028", "degree completion", "peri")]
    tw, g = 276, 14
    b = defs(p, "t")
    for i, (n, lab, c) in enumerate(items):
        x = 12 + i * (tw + g)
        b += glass(p, x, 10, tw, 96, 24, "ss", "t")
        b += f'<circle cx="{x+30}" cy="46" r="6" fill="{p[c]}"/>' + txt(x + 46, 62, n, 44, 700, p["ink"], fam=SERIF)
        b += txt(x + 46, 88, lab, 14.5, 600, p["mut"])
    return wrap(W, 118, "Training at a glance", "4 internships, 3 certifications, degree completion expected in 2028.", b, "")


# ------------------------------------------------------------------ CONTACT buttons, repos button, banner
BTNS = [("email", "Email me", "Say hello", "rose", "coral", "mail"), ("linkedin", "LinkedIn", "in/parvathym155", "peri", "rose", "in"),
        ("portfolio", "Portfolio", "See all my projects", "mint", "peri", "globe")]


def contact_btn(theme, i):
    p = PALETTE[theme]
    slug, label, sub, a, b_, g = BTNS[i]
    s = defs(p, "b") + glass(p, 14, 14, 272, 82, 30, "ss", "b") + icon_tile(p, 30, 25, 60, p[a], p[b_], g, "b", "ssb")
    s += txt(106, 55, label, 21, 700, p["ink"], fam=SERIF) + txt(106, 77, sub, 13.5, 400, p["mut"])
    return wrap(300, 112, label, f"Button: {label}, {sub}.", s, "")


def repos_btn(theme):
    p = PALETTE[theme]
    s = (f'<defs><linearGradient id="rb" x1="0" x2="1"><stop offset="0" stop-color="{p["coral"]}"/><stop offset="1" stop-color="{p["apricot"]}"/></linearGradient>'
         f'<filter id="ss" x="-20%" y="-40%" width="140%" height="220%"><feDropShadow dx="0" dy="5" stdDeviation="6" flood-color="{p["coral"]}" flood-opacity=".35"/></filter></defs>'
         f'<rect x="14" y="10" width="322" height="54" rx="27" fill="url(#rb)" filter="url(#ss)"/>'
         + txt(42, 44, "View all repositories", 17, 700, "#1A1230") + '<path d="M298 37h16m-6-7l7 7-7 7" stroke="#1A1230" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    return wrap(350, 78, "View all repositories", "Button that opens the full list of repositories.", s, "")


def banner(theme):
    p = PALETTE[theme]
    H = 200
    b = defs(p, "z") + backdrop(p, W, H, 30, True, "z")
    b += txt(52, 88, "Let’s turn messy data into", 36, 700, p["ink"], fam=SERIF)
    b += txt(52, 134, "clear decisions.", 36, 400, p["apricot"], fam=SERIF, extra='font-style="italic"')
    b += txt(54, 166, "Say hello, share a messy dataset, or ask about any project.", 14.5, 400, p["mut"])
    bars = ""
    for k, hh in enumerate([34, 52, 44, 70, 62, 88]):
        bars += f'<rect x="{26+k*30}" y="{112-hh}" width="20" height="{hh}" rx="6" fill="{p["mint"] if k==5 else p["peri"]}" fill-opacity="{1 if k==5 else .55}"/>'
    bars += f'<path d="M30 74C80 66 120 56 196 30" fill="none" stroke="{p["apricot"]}" stroke-width="3" stroke-dasharray="1 7" stroke-linecap="round"/>'
    b += window(p, 608, 34, 236, 132, "decision_dashboard", bars, 3, 6, 0, "z")
    return wrap(W, H, "Let’s turn messy data into clear decisions.", "Closing banner with a small dashboard window showing rising bars.", b)


if __name__ == "__main__":
    for th in PALETTE:
        write(f"hero-{th}", hero(th))
        write(f"divider-{th}", divider(th))
        write(f"skills-{th}", skills(th))
        write(f"training-{th}", training(th))
        write(f"banner-{th}", banner(th))
        write(f"btn-repos-{th}", repos_btn(th))
        for i, n in enumerate(NAV):
            write(f"nav-{n[0]}-{th}", nav(th, i))
        for i, bt in enumerate(BTNS):
            write(f"btn-{bt[0]}-{th}", contact_btn(th, i))
        for i in range(len(HOW)):
            write(f"how-{i+1}-{th}", how(th, i))
        for slug, title, sub, big, cap, tags, accent, _u in CARDS:
            write(f"card-{slug}-{th}", card(th, slug, title, sub, big, cap, tags, accent))
    print("wrote", len(os.listdir("assets")), "files")
