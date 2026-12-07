#!/usr/bin/env python3
"""Builds the visuals for the profile README into assets/.
Pure standard library. Run from the repo root:  python .github/scripts/build_visuals.py
Edit the PALETTE or CONTENT sections, then re-run.
"""
import math, os
from xml.sax.saxutils import escape as esc

FONT = "Inter,'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

# ------------------------------------------------------------------ PALETTE
C = dict(bg0="#0A111F", bg1="#10192E", panel="#0F182B", line="#25365A", ink="#F2F6FF",
         mut="#A3B5D6", dim="#5F7299", teal="#2DD4BF", cyan="#38BDF8", violet="#A78BFA",
         gold="#F5C26B", rose="#FB7185")

CSS = ("@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}"
       "@keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}"
       "@keyframes rise{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}"
       ".draw{stroke-dasharray:1;animation:draw 1.8s cubic-bezier(.3,.7,.2,1) both}"
       ".pulse{animation:pulse 3.2s ease-in-out infinite}"
       ".rise{animation:rise .8s ease both}"
       "@media (prefers-reduced-motion:reduce){.draw,.pulse,.rise{animation:none}}")


# ------------------------------------------------------------------ helpers
def svg(w, h, title, desc, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-labelledby="t d"><title id="t">{esc(title)}</title><desc id="d">{esc(desc)}</desc>'
            f'<style>{CSS}</style><defs>{defs}</defs>{body}</svg>')


def t(x, y, s, size=14, wt=400, fill="#fff", anchor="start", font=FONT, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{wt}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{esc(s)}</text>')


def tw(s, size, k=0.51):
    return len(s) * size * k


def pill(x, y, label, size=14, h=30, fill="none", stroke=None, color=None, wt=500, padx=14):
    w = tw(label, size) + padx * 2
    stroke = stroke or C["line"]
    color = color or C["ink"]
    o = (f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="{h/2}" fill="{fill}" stroke="{stroke}"/>'
         + t(f"{x + w/2:.1f}", y + h/2 + size*0.35, label, size, wt, color, "middle"))
    return o, w


def grid_dots(w, h, step=28, op=.07):
    return (f'<pattern id="dots" width="{step}" height="{step}" patternUnits="userSpaceOnUse">'
            f'<circle cx="2" cy="2" r="1.1" fill="#fff" fill-opacity="{op}"/></pattern>')


def write(name, content):
    os.makedirs("assets", exist_ok=True)
    with open(f"assets/{name}", "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote assets/" + name)


def icon(kind, cx, cy, col):
    """Small 24px line icons centred on (cx, cy)."""
    g = f'<g transform="translate({cx-12},{cy-12})" fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
    p = {
        "db": '<ellipse cx="12" cy="6" rx="8" ry="3"/><path d="M4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
        "ml": '<circle cx="5" cy="6" r="2"/><circle cx="5" cy="18" r="2"/><circle cx="12" cy="12" r="2"/><circle cx="19" cy="7" r="2"/><circle cx="19" cy="17" r="2"/><path d="M7 6.6l3.2 4M7 17.4l3.2-4M14 11l3.2-3M14 13l3.2 3"/>',
        "nlp": '<path d="M4 5h16v11H10l-4 4v-4H4z"/><path d="M8 9.5h8M8 12.5h5"/>',
        "chart": '<path d="M4 20V4M4 20h16"/><rect x="7.5" y="12" width="3" height="5" rx=".6"/><rect x="12.5" y="8" width="3" height="9" rx=".6"/><rect x="17.5" y="5" width="2.5" height="12" rx=".6"/>',
        "code": '<path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/>',
        "tools": '<rect x="3" y="4" width="18" height="16" rx="3"/><path d="M7 10l3 2-3 2M12.5 15h4.5"/>',
        "search": '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l5 5M8.5 11l2 2 3.5-4"/>',
        "compare": '<path d="M5 20V9M12 20V4M19 20v-8"/><path d="M3 20h18"/>',
        "ship": '<path d="M5 19l5-1 9-9-4-4-9 9z"/><path d="M13 7l4 4M5 19l1-4"/>',
        "question": '<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.6 2.6 0 015 .8c0 1.8-2.5 2.2-2.5 4M12 17.3v.2"/>',
    }[kind]
    return g + p + "</g>"


# ------------------------------------------------------------------ HERO
def hero():
    W, H = 1200, 420
    defs = (f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{C["bg0"]}"/><stop offset="1" stop-color="{C["bg1"]}"/></linearGradient>'
            f'<radialGradient id="g1" cx=".86" cy=".55" r=".5"><stop offset="0" stop-color="{C["teal"]}" stop-opacity=".22"/><stop offset="1" stop-color="{C["teal"]}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="g2" cx=".98" cy="0" r=".45"><stop offset="0" stop-color="{C["violet"]}" stop-opacity=".28"/><stop offset="1" stop-color="{C["violet"]}" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="nm" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#BDEBFF"/></linearGradient>'
            f'<linearGradient id="auc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["teal"]}" stop-opacity=".35"/><stop offset="1" stop-color="{C["teal"]}" stop-opacity="0"/></linearGradient>'
            + grid_dots(W, H) + f'<clipPath id="clip"><rect width="{W}" height="{H}" rx="28"/></clipPath>')
    b = [f'<g clip-path="url(#clip)"><rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#dots)"/>'
         f'<rect width="{W}" height="{H}" fill="url(#g1)"/><rect width="{W}" height="{H}" fill="url(#g2)"/>']
    # neural network backdrop
    layers = [(740, 4), (840, 6), (940, 7), (1040, 6), (1140, 3)]
    pts = []
    for x, n in layers:
        ys = [210 + (i - (n - 1) / 2) * 52 for i in range(n)]
        pts.append([(x, y) for y in ys])
    for a, nb in zip(pts, pts[1:]):
        for p in a:
            for q in nb:
                b.append(f'<line x1="{p[0]}" y1="{p[1]:.0f}" x2="{q[0]}" y2="{q[1]:.0f}" stroke="{C["cyan"]}" stroke-opacity=".07"/>')
    k = 0
    for layer in pts:
        for (x, y) in layer:
            k += 1
            cls = ' class="pulse"' if k % 3 == 0 else ""
            style = f' style="animation-delay:{(k % 7)*.4:.1f}s"' if cls else ""
            b.append(f'<circle cx="{x}" cy="{y:.0f}" r="4" fill="{C["cyan"]}" fill-opacity=".42"{cls}{style}/>')
    b.append("</g>")

    # glass panel helper
    def panel(x, y, w, h):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="#0C1527" fill-opacity=".9" stroke="{C["line"]}"/>')

    # panel A: notebook snippet (generic: clean -> model)
    ax, ay = 780, 40
    b.append(panel(ax, ay, 370, 124))
    for i, col in enumerate([C["rose"], C["gold"], C["teal"]]):
        b.append(f'<circle cx="{ax+20+i*16}" cy="{ay+20}" r="4.5" fill="{col}" fill-opacity=".9"/>')
    b.append(t(ax + 350, ay + 24, "analysis.ipynb", 11.5, 500, C["dim"], "end", MONO))
    nb = "\u00a0"
    code = [
        [("df", C["ink"]), (nb + "=" + nb, C["mut"]), ("pd", C["cyan"]), (".read_csv(", C["ink"]), ("\"data.csv\"", C["gold"]), (")", C["ink"])],
        [("df", C["ink"]), (nb + "=" + nb, C["mut"]), ("df", C["ink"]), (".dropna()", C["cyan"]), (".drop_duplicates()", C["cyan"])],
        [("model", C["ink"]), (".fit(", C["cyan"]), ("X_train,", C["ink"]), (nb + "y_train", C["ink"]), (")", C["cyan"])],
        [("insight", C["ink"]), (nb + "=" + nb, C["mut"]), ("explain(", C["violet"]), ("model", C["ink"]), (")", C["violet"])],
    ]
    for i, line in enumerate(code):
        spans = "".join(f'<tspan fill="{c}">{esc(s_)}</tspan>' for s_, c in line)
        b.append(f'<text x="{ax+20}" y="{ay+54+i*20}" font-family="{MONO}" font-size="13">{spans}</text>')

    # panel B: clusters (scatter)
    bx, by = 780, 182
    b.append(panel(bx, by, 176, 168))
    b.append(t(bx + 18, by + 28, "Patterns", 12.5, 600, C["mut"]))
    px0, py0, pw, ph = bx + 22, by + 42, 132, 100
    b.append(f'<path d="M{px0} {py0} V{py0+ph} H{px0+pw}" stroke="{C["dim"]}" stroke-width="1.2" fill="none"/>')
    groups = [(px0 + 38, py0 + 66, C["teal"]), (px0 + 92, py0 + 34, C["violet"]), (px0 + 96, py0 + 78, C["gold"])]
    for gi, (gx, gy, col) in enumerate(groups):
        for k in range(9):
            ang = k * 2.4 + gi
            rr = 6 + (k * 5) % 15
            b.append(f'<circle cx="{gx + rr*math.cos(ang):.1f}" cy="{gy + rr*math.sin(ang)*.8:.1f}" r="3.2" fill="{col}" fill-opacity=".85"/>')
        b.append(f'<circle cx="{gx}" cy="{gy}" r="23" fill="none" stroke="{col}" stroke-opacity=".5" stroke-dasharray="3 4"/>')

    # panel C: trend / insight
    cx_, cy_ = 972, 182
    b.append(panel(cx_, cy_, 178, 168))
    b.append(t(cx_ + 18, cy_ + 28, "Trends", 12.5, 600, C["mut"]))
    lx0, ly0, lw, lh = cx_ + 18, cy_ + 48, 142, 96
    for gy_ in (0, 48, 96):
        b.append(f'<line x1="{lx0}" y1="{ly0+gy_}" x2="{lx0+lw}" y2="{ly0+gy_}" stroke="{C["line"]}" stroke-opacity=".7"/>')
    ys = [80, 66, 72, 48, 54, 30, 38, 12]
    pts_ = [(lx0 + i * lw / 7, ly0 + y) for i, y in enumerate(ys)]
    line_ = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts_)
    b.append(f'<path d="{line_} V{ly0+lh} H{lx0} Z" fill="url(#auc)"/>')
    b.append(f'<path class="draw" pathLength="1" d="{line_}" stroke="{C["gold"]}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    b.append(f'<circle cx="{pts_[-1][0]:.1f}" cy="{pts_[-1][1]:.1f}" r="5" fill="{C["gold"]}"/>')

    # text column
    b.append(f'<g class="rise">')
    b.append(f'<text x="64" y="196" font-family="{FONT}" font-size="92" font-weight="800" letter-spacing="-3" fill="url(#nm)">Parvathy M</text>')
    b.append(t(66, 240, "BCA (H)  ·  AI & Data Science", 26, 500, C["mut"]))
    b.append(f'<rect x="66" y="264" width="56" height="4" rx="2" fill="{C["teal"]}"/>')
    x = 66
    for label, col in [("Machine Learning", C["teal"]), ("NLP", C["cyan"]), ("SQL", C["violet"]),
                       ("Data Analytics", C["gold"]), ("Explainable AI", C["rose"])]:
        o, w = pill(x, 290, label, 14, 34, fill=col + "1F", stroke=col + "88", color=C["ink"], wt=600)
        b.append(o)
        x += w + 10
    b.append(f'<g transform="translate(75,372)" fill="none" stroke="{C["mut"]}" stroke-width="1.6"><path d="M0,-9 C-5,-9 -8,-5.5 -8,-2 C-8,3 0,11 0,11 C0,11 8,3 8,-2 C8,-5.5 5,-9 0,-9 Z"/><circle cx="0" cy="-2" r="2.6"/></g>')
    b.append(t(94, 377, "Thrissur, Kerala, India", 17, 400, C["mut"]))
    b.append("</g>")
    b.append(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="28" fill="none" stroke="{C["line"]}"/>')
    return svg(W, H, "Parvathy M", "BCA (H), AI and Data Science. Machine learning, NLP, SQL, data analytics and explainable AI, shown with a neural network, a Python notebook snippet, a clustering plot and a trend chart.", "".join(b), defs)


# ------------------------------------------------------------------ PROJECT CARDS
def art_redflag(a):
    o = []
    for (x1, y1, x2, y2) in [(40, 40, 120, 100), (120, 100, 210, 108), (300, 112, 420, 108), (440, 20, 560, 50), (560, 50, 575, 100), (40, 40, 100, 24)]:
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{C["line"]}" stroke-width="1.5"/>')
    for (x, y) in [(40, 40), (120, 100), (210, 108), (300, 112), (420, 108), (440, 20), (560, 50), (575, 100), (100, 24)]:
        o.append(f'<circle cx="{x}" cy="{y}" r="6" fill="#1B2A4A" stroke="{C["dim"]}"/>')
    chain = [(90, 84), (180, 40), (290, 78), (390, 36), (490, 72)]
    for p, q in zip(chain, chain[1:]):
        o.append(f'<path class="draw" pathLength="1" d="M{p[0]} {p[1]} L{q[0]} {q[1]}" stroke="{a}" stroke-width="2.4" stroke-linecap="round"/>')
    for i, (x, y) in enumerate(chain):
        o.append(f'<circle cx="{x}" cy="{y}" r="13" fill="{a}" fill-opacity=".18" stroke="{a}" stroke-width="2"/>')
        o.append(t(x, y + 4.5, "$", 13, 700, a, "middle"))
    fx, fy = chain[-1]
    o.append(f'<path d="M{fx+18} {fy+6} V{fy-26}" stroke="{a}" stroke-width="2.2" stroke-linecap="round"/><path d="M{fx+18} {fy-26} H{fx+42} L{fx+36} {fy-17} L{fx+42} {fy-8} H{fx+18}Z" fill="{a}"/>')
    return "".join(o)


def art_forecast(a):
    o = []
    for y in (28, 58, 88):
        o.append(f'<line x1="40" y1="{y}" x2="560" y2="{y}" stroke="{C["line"]}" stroke-opacity=".6"/>')
    pts, fut = [], []
    for i in range(0, 49):
        x = 40 + i * 10.8
        y = 84 - 12 * math.sin(i / 6 * math.pi / 1.0 * .9) - i * .55
        (pts if i <= 30 else fut).append((x, y))
    fut.insert(0, pts[-1])
    band_top = [(x, y - 4 - (i * 1.1)) for i, (x, y) in enumerate(fut)]
    band_bot = [(x, y + 4 + (i * 1.1)) for i, (x, y) in enumerate(fut)]
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in band_top + band_bot[::-1])
    o.append(f'<polygon points="{poly}" fill="{a}" fill-opacity=".16"/>')
    o.append(f'<polyline class="draw" pathLength="1" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{a}" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>')
    o.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in fut)}" fill="none" stroke="{a}" stroke-width="2.4" stroke-dasharray="5 5" stroke-linecap="round"/>')
    o.append(f'<line x1="{pts[-1][0]:.1f}" y1="14" x2="{pts[-1][0]:.1f}" y2="112" stroke="{C["dim"]}" stroke-dasharray="3 4"/>')
    o.append(t(f"{pts[-1][0]+8:.1f}", 24, "6-month forecast", 12, 600, C["mut"]))
    o.append(t(48, 24, "Actual", 12, 600, C["mut"]))
    return "".join(o)


def art_phish(a):
    o = [f'<rect x="46" y="40" width="96" height="64" rx="9" fill="none" stroke="{C["mut"]}" stroke-width="2"/>',
         f'<path d="M48 44 L94 78 L140 44" fill="none" stroke="{C["mut"]}" stroke-width="2" stroke-linejoin="round"/>',
         f'<g transform="translate(132,34)"><path d="M12 2 L23 22 H1 Z" fill="{C["rose"]}"/>{t(12, 19, "!", 14, 800, "#fff", "middle")}</g>']
    for x1, x2 in [(162, 212), (392, 442)]:
        o.append(f'<path d="M{x1} 72 H{x2}" stroke="{C["dim"]}" stroke-width="2" stroke-linecap="round"/><path d="M{x2-7} 66 L{x2} 72 L{x2-7} 78" fill="none" stroke="{C["dim"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    o.append(f'<rect x="222" y="46" width="160" height="52" rx="12" fill="{a}" fill-opacity=".14" stroke="{a}" stroke-opacity=".7"/>')
    o.append(t(302, 77, "TF-IDF + Random Forest", 11.5, 600, C["ink"], "middle", MONO))
    o.append(f'<rect x="452" y="52" width="112" height="40" rx="20" fill="{C["rose"]}" fill-opacity=".18" stroke="{C["rose"]}"/>')
    o.append(t(508, 77, "PHISHING", 13, 800, C["rose"], "middle"))
    return "".join(o)


def art_review(a):
    o = [f'<rect x="46" y="14" width="92" height="104" rx="9" fill="none" stroke="{C["mut"]}" stroke-width="2"/>',
         f'<rect x="58" y="28" width="46" height="8" rx="4" fill="{a}"/>']
    for i, w in enumerate([68, 60, 68, 40, 62]):
        o.append(f'<rect x="58" y="{48+i*13}" width="{w}" height="5" rx="2.5" fill="{C["dim"]}"/>')
    o.append(f'<path d="M156 66 H206" stroke="{C["dim"]}" stroke-width="2" stroke-linecap="round"/><path d="M199 60 L206 66 L199 72" fill="none" stroke="{C["dim"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
    for i, (lab, w) in enumerate([("Professionalism", 190), ("Hiring appeal", 150), ("ATS keywords", 170)]):
        y = 30 + i * 34
        o.append(t(226, y, lab, 12.5, 600, C["mut"]))
        o.append(f'<rect x="226" y="{y+8}" width="310" height="8" rx="4" fill="#1B2A4A"/>')
        o.append(f'<rect x="226" y="{y+8}" width="{w+80}" height="8" rx="4" fill="{a}"/>')
    return "".join(o)


def project_card(fname, accent, art, title, sub, tags, big, small, alt):
    W, H = 600, 352
    defs = (f'<linearGradient id="hd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{accent}" stop-opacity=".20"/><stop offset="1" stop-color="{accent}" stop-opacity=".02"/></linearGradient>'
            + grid_dots(W, H, 24, .08) + f'<clipPath id="cc"><rect width="{W}" height="{H}" rx="22"/></clipPath>')
    b = [f'<g clip-path="url(#cc)"><rect width="{W}" height="{H}" fill="{C["panel"]}"/>'
         f'<rect width="{W}" height="132" fill="url(#hd)"/><rect width="{W}" height="132" fill="url(#dots)"/>'
         f'<line x1="0" y1="132" x2="{W}" y2="132" stroke="{C["line"]}"/>', art, "</g>"]
    b.append(t(28, 176, title, 24, 700, C["ink"]))
    b.append(t(28, 202, sub, 15, 400, C["mut"]))
    x = 28
    for tg in tags:
        o, w = pill(x, 220, tg, 12.5, 26, fill="#16233F", stroke=C["line"], color=C["mut"], wt=500, padx=11)
        b.append(o)
        x += w + 8
    b.append(f'<line x1="28" y1="264" x2="{W-28}" y2="264" stroke="{C["line"]}"/>')
    b.append(t(28, 306, big, 38, 800, accent))
    b.append(t(28, 330, small, 13.5, 400, C["mut"]))
    b.append(t(W - 28, 326, "View repository  →", 13.5, 600, accent, "end"))
    b.append(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="22" fill="none" stroke="{C["line"]}"/>')
    write(fname, svg(W, H, title, alt, "".join(b), defs))


# ------------------------------------------------------------------ SKILLS
SKILLS = [
    ("Data Analysis & SQL", "db", C["cyan"],
     ["SQL (MySQL)", "Window functions", "Joins & subqueries", "Data cleaning", "EDA", "Statistical analysis", "Pandas", "NumPy", "Excel (pivots, INDEX/MATCH)", "RDBMS"]),
    ("Machine Learning", "ml", C["teal"],
     ["Scikit-learn", "Supervised classification", "Predictive analytics", "Feature engineering", "Anomaly detection", "Statsmodels", "KMeans", "PCA", "Holt-Winters"]),
    ("NLP & Explainable AI", "nlp", C["violet"],
     ["TF-IDF", "spaCy", "Sentence Transformers", "TextBlob", "SHAP"]),
    ("Visualisation & Reporting", "chart", C["gold"],
     ["Power BI", "Streamlit", "Plotly", "Matplotlib", "Seaborn", "Excel dashboards"]),
    ("Languages", "code", C["rose"],
     ["Python", "SQL", "R", "Java", "C", "Kotlin"]),
    ("Tools & Development", "tools", C["cyan"],
     ["Git", "GitHub", "Jupyter", "MySQL Workbench", "BigQuery", "GCP", "Flask", "HTML / CSS / JS", "REST APIs", "Android (Jetpack Compose)"]),
]


def skills():
    W, CW, G = 1200, 588, 24
    def layout(items):
        x, y, rows, out = 0, 0, 1, []
        for it in items:
            w = tw(it, 14) + 28
            if x + w > CW - 56:
                x, y, rows = 0, y + 40, rows + 1
            out.append((it, x, y, w))
            x += w + 10
        return out, rows
    cards = [(s, layout(s[3])) for s in SKILLS]
    b, y0 = [], 0
    for r in range(0, len(cards), 2):
        pair = cards[r:r + 2]
        h = max(84 + rows * 40 - 10 + 26 for _, (_, rows) in pair)
        for c, ((title, ic, col, _), (placed, rows)) in enumerate(pair):
            x0 = c * (CW + G)
            b.append(f'<rect x="{x0}" y="{y0}" width="{CW}" height="{h}" rx="20" fill="{C["panel"]}" stroke="{C["line"]}"/>')
            b.append(f'<rect x="{x0}" y="{y0+22}" width="4" height="{h-44}" rx="2" fill="{col}" fill-opacity=".85"/>')
            b.append(f'<circle cx="{x0+46}" cy="{y0+42}" r="22" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-opacity=".6"/>')
            b.append(icon(ic, x0 + 46, y0 + 42, col))
            b.append(t(x0 + 82, y0 + 49, title, 20, 700, C["ink"]))
            for (it, px, py, pw_) in placed:
                o, _ = pill(x0 + 28 + px, y0 + 84 + py, it, 14, 30, fill="#16233F", stroke=C["line"], color=C["ink"], wt=500)
                b.append(o)
        y0 += h + G
    H = y0 - G
    defs = ""
    return svg(W, H, "Skills", "Skills grouped by data analysis and SQL, machine learning, NLP and explainable AI, visualisation and reporting, languages, and tools and development.", "".join(b), defs)


# ------------------------------------------------------------------ HOW I WORK
STEPS = [
    ("question", C["cyan"], "The question picks the route", ["SQL, Excel, pandas or ML:", "the simplest tool that", "answers the question."]),
    ("search", C["teal"], "Check data before trusting it", ["Dates, duplicates, typos and", "missing values are fixed", "and verified first."]),
    ("compare", C["gold"], "Compare before concluding", ["Several models on the same", "metrics, even from-scratch", "versus scikit-learn."]),
    ("ship", C["violet"], "Finish with something usable", ["Dashboards, apps, reports", "and sites, not just", "notebooks."]),
]


def workflow():
    W, H, TW, G = 1200, 236, 276, 32
    b = []
    for i, (ic, col, title, lines) in enumerate(STEPS):
        x = i * (TW + G)
        b.append(f'<rect x="{x}" y="0" width="{TW}" height="{H}" rx="20" fill="{C["panel"]}" stroke="{C["line"]}"/>')
        b.append(t(x + TW - 20, 56, f"0{i+1}", 40, 800, col, "end", extra='fill-opacity=".22"'))
        b.append(f'<circle cx="{x+46}" cy="52" r="24" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-opacity=".6"/>')
        b.append(icon(ic, x + 46, 52, col))
        b.append(t(x + 24, 114, title, 16, 700, C["ink"]))
        for j, ln in enumerate(lines):
            b.append(t(x + 24, 144 + j * 23, ln, 14.5, 400, C["mut"]))
        if i < 3:
            b.append(f'<path d="M{x+TW+6} 118 h{G-12}" stroke="{C["dim"]}" stroke-width="2" stroke-linecap="round"/>')
    return svg(W, H, "How I work", "Four habits: the question picks the route, check data before trusting it, compare before concluding, and finish with something usable.", "".join(b))


# ------------------------------------------------------------------ CONTACT BUTTONS
def button(fname, kind, label, sub, col):
    W, H = 380, 84
    b = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="22" fill="{C["panel"]}" stroke="{C["line"]}"/>',
         f'<rect x="14" y="14" width="56" height="56" rx="16" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-opacity=".55"/>']
    cx, cy = 42, 42
    g = f'<g transform="translate({cx-12},{cy-12})" fill="none" stroke="{col}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">'
    if kind == "mail":
        g += '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M4 7l8 6 8-6"/>'
    elif kind == "globe":
        g += '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>'
    elif kind == "in":
        g += '<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M8 10v6M8 7.4v.1M12 16v-6M12 12.5c0-1.5 1.2-2.5 2.6-2.5S17 11 17 12.5V16"/>'
    else:
        g += '<circle cx="7" cy="5.5" r="2.2"/><circle cx="7" cy="18.5" r="2.2"/><circle cx="17" cy="9" r="2.2"/><path d="M7 7.7v8.6M17 11.2c0 3-4 3-8.4 5.4"/>'
    b.append(g + "</g>")
    b.append(t(88, 38, label, 19, 700, C["ink"]))
    b.append(t(88, 60, sub, 13.5, 400, C["mut"]))
    b.append(t(W - 26, 49, "→", 22, 600, col, "end"))
    write(fname, svg(W, H, label, f"{label}: {sub}", "".join(b)))


# ------------------------------------------------------------------ QUOTE
def quote():
    W, H = 1200, 210
    SER = "Georgia,'Times New Roman',serif"
    defs = (f'<linearGradient id="q" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{C["bg0"]}"/><stop offset="1" stop-color="{C["bg1"]}"/></linearGradient>'
            f'<radialGradient id="qg" cx=".1" cy=".5" r=".6"><stop offset="0" stop-color="{C["teal"]}" stop-opacity=".18"/><stop offset="1" stop-color="{C["teal"]}" stop-opacity="0"/></radialGradient>')
    b = [f'<rect width="{W}" height="{H}" rx="26" fill="url(#q)"/><rect width="{W}" height="{H}" rx="26" fill="url(#qg)"/>',
         f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="26" fill="none" stroke="{C["line"]}"/>',
         t(52, 140, "\u201c", 150, 700, C["teal"], font=SER, extra='fill-opacity=".55"'),
         t(150, 92, "Clean data, honest models, clear decisions.", 38, 500, C["ink"], font=SER, extra='font-style="italic"'),
         f'<rect x="152" y="118" width="56" height="3" rx="1.5" fill="{C["gold"]}"/>',
         t(152, 160, "Every dataset has a question worth asking.", 22, 400, C["mut"], font=SER, extra='font-style="italic"')]
    return svg(W, H, "Quote", "Clean data, honest models, clear decisions. Every dataset has a question worth asking.", "".join(b), defs)


# ------------------------------------------------------------------ MAIN
if __name__ == "__main__":
    write("hero.svg", hero())
    project_card("card-redflag.svg", C["rose"], art_redflag(C["rose"]), "RedFlag", "Fraud detection in pure SQL",
                 ["MySQL", "Window functions", "Subqueries"], "12", "fraud patterns across 200,000 transactions",
                 "RedFlag: a network of transactions with a chain of flagged accounts. 12 fraud patterns found in 200,000 simulated transactions.")
    project_card("card-sales.svg", C["teal"], art_forecast(C["teal"]), "Retail Sales Forecasting", "Driver analysis and Holt-Winters forecast for 8 stores",
                 ["Pandas", "Statsmodels", "Streamlit"], "73K", "transactions cleaned and analysed",
                 "Retail sales forecasting: actual sales line followed by a dashed six-month forecast. 73,000 transactions cleaned.")
    project_card("card-phishing.svg", C["gold"], art_phish(C["gold"]), "Phishing Email Detection", "NLP classification with TF-IDF and metadata features",
                 ["scikit-learn", "TF-IDF", "Random Forest"], "98.41%", "accuracy on 82,486 emails",
                 "Phishing detection: an email flows into a TF-IDF and Random Forest classifier and is labelled phishing. 98.41 percent accuracy on 82,486 emails.")
    project_card("card-reviewer.svg", C["violet"], art_review(C["violet"]), "AI GitHub Project Reviewer", "Recruiter-style README scoring",
                 ["TextBlob", "GitHub API", "Streamlit"], "3 scores", "professionalism, hiring appeal, ATS keywords",
                 "Project Reviewer: a README document is scored on professionalism, hiring appeal and ATS keyword strength.")
    write("quote.svg", quote())
    write("skills.svg", skills())
    write("workflow.svg", workflow())
    button("btn-email.svg", "mail", "Email", "parvathym133@gmail.com", C["teal"])
    button("btn-linkedin.svg", "in", "LinkedIn", "in/parvathym155", C["cyan"])
    button("btn-portfolio.svg", "globe", "Portfolio", "Coming soon", C["gold"])
    button("btn-github.svg", "repo", "Repositories", "github.com/ParvathyM155", C["violet"])
