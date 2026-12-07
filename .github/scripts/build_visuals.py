#!/usr/bin/env python3
"""Builds the visuals for the profile README into assets/.
Style: a light "research notebook" look (paper, ink, graph-paper figures) with looping animations.
Pure standard library. Run from the repo root:  python .github/scripts/build_visuals.py
"""
import math, os
from xml.sax.saxutils import escape as esc

SERIF = "Georgia,'Iowan Old Style','Palatino Linotype',Palatino,'Times New Roman',serif"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,'Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

P = dict(paper="#FBF8F1", paper2="#F3EEE2", fig="#FFFDF8", grid="#EAE2D0", gridM="#DDD2BA",
         ink="#1B1F2A", mut="#5D6272", faint="#8E93A2", rule="#D8CDB5",
         red="#E4572E", teal="#0F766E", ochre="#B7791F", blue="#2F55B5", plum="#7A3E9D")

CSS = (
    "@keyframes pop{0%{opacity:0;transform:scale(.2)}6%{opacity:1;transform:scale(1.3)}10%{transform:scale(1)}86%{opacity:1}94%,100%{opacity:0}}"
    "@keyframes ln{0%{stroke-dashoffset:1;opacity:1}32%{stroke-dashoffset:0}88%{stroke-dashoffset:0;opacity:1}95%,100%{stroke-dashoffset:0;opacity:0}}"
    "@keyframes mv{to{stroke-dashoffset:-20}}"
    "@keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}"
    "@keyframes pulse{0%,100%{opacity:.55;transform:scale(1)}50%{opacity:1;transform:scale(1.12)}}"
    "@keyframes fd{0%,100%{opacity:.35}50%{opacity:1}}"
    "@keyframes nudge{0%,100%{transform:translateX(0)}50%{transform:translateX(6px)}}"
    "@keyframes grow{0%{transform:scaleX(0)}30%,88%{transform:scaleX(1)}100%{transform:scaleX(0)}}"
    "@keyframes sweep{0%{transform:translateX(0);opacity:0}15%{opacity:1}85%{opacity:1}100%{transform:translateX(var(--d,900px));opacity:0}}"
    "@keyframes ring{0%{opacity:.7;transform:scale(1)}60%,100%{opacity:0;transform:scale(2.2)}}"
    "@keyframes trav{0%{transform:translateX(0);opacity:0}10%{opacity:1}90%{opacity:1}100%{transform:translateX(var(--d,50px));opacity:0}}"
    "@keyframes wave{0%,100%{transform:skewY(0)}50%{transform:skewY(-9deg)}}"
    "@keyframes stamp{0%,100%{transform:scale(1) rotate(-3deg)}50%{transform:scale(1.07) rotate(-3deg)}}"
    "@keyframes reveal{to{transform:translateX(var(--d,780px))}}"
    ".pt{opacity:0;transform-box:fill-box;transform-origin:center;animation:pop 9s ease-out infinite}"
    ".ln{stroke-dasharray:1;stroke-dashoffset:1;animation:ln 9s ease-in-out infinite}"
    ".mv{stroke-dasharray:6 6;animation:mv 1.2s linear infinite}"
    ".rise{opacity:0;animation:rise .7s ease forwards}"
    ".pulse{transform-box:fill-box;transform-origin:center;animation:pulse 3s ease-in-out infinite}"
    ".fd{animation:fd 5s ease-in-out infinite}"
    ".nudge{animation:nudge 1.8s ease-in-out infinite}"
    ".grow{transform-box:fill-box;transform-origin:left center;animation:grow 8s ease-in-out infinite}"
    ".sweep{animation:sweep 7s ease-in-out infinite}"
    ".ring{transform-box:fill-box;transform-origin:center;animation:ring 8s ease-out infinite;opacity:0}"
    ".trav{animation:trav 2.2s linear infinite}"
    ".wave{transform-box:fill-box;transform-origin:left bottom;animation:wave 2.4s ease-in-out infinite}"
    ".stamp{transform-box:fill-box;transform-origin:center;animation:stamp 2.6s ease-in-out infinite}"
    ".cover{animation:reveal 1.6s cubic-bezier(.6,0,.2,1) .3s forwards}"
    "@media (prefers-reduced-motion:reduce){.pt{animation:none;opacity:1}.ln{animation:none;stroke-dashoffset:0}.mv,.pulse,.fd,.nudge,.grow,.sweep,.ring,.trav,.wave,.stamp,.tk{animation:none}.rise{animation:none;opacity:1}.cover{animation:none;opacity:0}}"
)


def svg(w, h, title, desc, body, defs="", css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-labelledby="t d"><title id="t">{esc(title)}</title><desc id="d">{esc(desc)}</desc>'
            f'<style>{CSS}{css}</style><defs>{defs}</defs>{body}</svg>')


def t(x, y, s, size=14, wt=400, fill=None, anchor="start", font=SANS, extra=""):
    fill = fill or P["ink"]
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{wt}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{esc(s)}</text>')


def tw(s, size, k=0.52):
    return len(s) * size * k


def write(name, content):
    os.makedirs("assets", exist_ok=True)
    with open(f"assets/{name}", "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote assets/" + name)


def graph_paper(pid="gp", minor=20, major=100):
    return (f'<pattern id="{pid}" width="{major}" height="{major}" patternUnits="userSpaceOnUse">'
            f'<path d="M{minor} 0V{major} M{minor*2} 0V{major} M{minor*3} 0V{major} M{minor*4} 0V{major} '
            f'M0 {minor}H{major} M0 {minor*2}H{major} M0 {minor*3}H{major} M0 {minor*4}H{major}" stroke="{P["grid"]}" stroke-width="1" fill="none"/>'
            f'<path d="M0 0H{major} M0 0V{major}" stroke="{P["gridM"]}" stroke-width="1" fill="none"/></pattern>')


def icon(kind, cx, cy, col, sw=1.8):
    g = f'<g transform="translate({cx-12},{cy-12})" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">'
    p = {
        "mail": '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M4 7l8 6 8-6"/>',
        "in": '<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M8 10v6M8 7.4v.1M12 16v-6M12 12.5c0-1.5 1.2-2.5 2.6-2.5S17 11 17 12.5V16"/>',
        "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
        "repo": '<circle cx="7" cy="5.5" r="2.2"/><circle cx="7" cy="18.5" r="2.2"/><circle cx="17" cy="9" r="2.2"/><path d="M7 7.7v8.6M17 11.2c0 3-4 3-8.4 5.4"/>',
    }[kind]
    return g + p + "</g>"


# ------------------------------------------------------------------ HERO
def hero():
    W, H, BAND = 1200, 440, 44
    S = "DATA CLEANING  ·  EXPLORATORY ANALYSIS  ·  SQL  ·  MACHINE LEARNING  ·  NLP  ·  EXPLAINABLE AI  ·  DASHBOARDS  ·  FORECASTING  ·  "
    L = len(S) * 8
    css = f"@keyframes tk{{to{{transform:translateX(-{L}px)}}}}.tk{{animation:tk 30s linear infinite}}"
    defs = (graph_paper() + f'<clipPath id="hc"><rect width="{W}" height="{H}" rx="26"/></clipPath>'
            f'<linearGradient id="rd" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{P["red"]}" stop-opacity="0"/><stop offset="1" stop-color="{P["red"]}" stop-opacity=".16"/></linearGradient>')
    b = [f'<g clip-path="url(#hc)"><rect width="{W}" height="{H}" fill="{P["paper"]}"/><rect width="{W}" height="{H}" fill="url(#gp)"/>']

    # figure frame
    fx, fy, fw, fh = 770, 40, 380, 328
    b.append(f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" rx="14" fill="{P["fig"]}" stroke="{P["rule"]}"/>')
    b.append(t(fx + 22, fy + 34, "Fig. 1", 14, 700, P["ink"], font=SERIF, extra='font-style="italic"'))
    b.append(t(fx + 72, fy + 34, "Signal emerging from noise", 14, 400, P["mut"], font=SERIF, extra='font-style="italic"'))
    x0, y0, x1, y1 = fx + 36, fy + fh - 48, fx + fw - 24, fy + 70
    b.append(f'<path d="M{x0} {y1-8} V{y0} H{x1}" stroke="{P["ink"]}" stroke-width="1.6" fill="none" stroke-linecap="round"/>')
    for i in range(1, 6):
        xx = x0 + i * (x1 - x0) / 6
        b.append(f'<path d="M{xx:.1f} {y0} v5" stroke="{P["ink"]}" stroke-width="1.2"/>')
    b.append(t(x1, y0 + 26, "features", 12, 400, P["faint"], "end", SERIF, 'font-style="italic"'))
    b.append(f'<text transform="translate({x0-14},{y1+8}) rotate(-90)" font-family="{SERIF}" font-size="12" font-style="italic" fill="{P["faint"]}">target</text>')
    n = 26
    ls, le = (x0 + 14, y0 - 18), (x1 - 8, y1 + 10)
    band = (f'{ls[0]},{ls[1]-26} {le[0]},{le[1]-26} {le[0]},{le[1]+26} {ls[0]},{ls[1]+26}')
    b.append(f'<polygon class="fd" points="{band}" fill="url(#rd)"/>')
    for i in range(n):
        tt = i / (n - 1)
        px = ls[0] + (le[0] - ls[0]) * tt
        py = ls[1] + (le[1] - ls[1]) * tt + 17 * math.sin(i * 2.1) + 9 * math.cos(i * 3.7)
        col = P["red"] if i % 9 == 4 else P["ink"]
        b.append(f'<circle class="pt" style="animation-delay:{i*.11:.2f}s" cx="{px:.1f}" cy="{py:.1f}" r="4.4" fill="{col}" fill-opacity=".82"/>')
    b.append(f'<path class="ln" style="animation-delay:3s" pathLength="1" d="M{ls[0]} {ls[1]+4} L{le[0]} {le[1]-2}" stroke="{P["red"]}" stroke-width="3" stroke-linecap="round" fill="none"/>')
    b.append(t(le[0] - 8, le[1] - 40, "trend", 12.5, 700, P["red"], "end", MONO, 'class="fd"'))

    # left column
    b.append(f'<text class="rise" x="62" y="206" font-family="{SERIF}" font-size="112" font-weight="700" letter-spacing="-3" fill="{P["ink"]}">Parvathy M</text>')
    b.append(f'<rect class="rise" style="animation-delay:.25s" x="66" y="226" width="150" height="6" rx="3" fill="{P["red"]}"/>')
    b.append(f'<g class="rise" style="animation-delay:.35s">{t(66, 280, "BCA (H)  ·  AI & Data Science", 27, 500, P["mut"])}</g>')
    x = 66
    for i, (label, col) in enumerate([("Machine Learning", P["red"]), ("NLP", P["teal"]), ("SQL", P["blue"]),
                                       ("Data Analytics", P["ochre"]), ("Explainable AI", P["plum"])]):
        w = tw(label, 14, .55) + 44
        b.append(f'<g class="rise" style="animation-delay:{.5+i*.12:.2f}s"><rect x="{x:.1f}" y="304" width="{w:.1f}" height="34" rx="7" fill="{P["fig"]}" stroke="{P["rule"]}"/>'
                 f'<circle cx="{x+16:.1f}" cy="321" r="4.5" fill="{col}"/>' + t(f"{x+28:.1f}", 326, label, 14, 600, P["ink"]) + '</g>')
        x += w + 10
    b.append(f'<g class="rise" style="animation-delay:1.1s"><g transform="translate(75,372)" fill="none" stroke="{P["mut"]}" stroke-width="1.6"><path d="M0,-9 C-5,-9 -8,-5.5 -8,-2 C-8,3 0,11 0,11 C0,11 8,3 8,-2 C8,-5.5 5,-9 0,-9 Z"/><circle cx="0" cy="-2" r="2.6"/></g>'
             + t(94, 378, "Thrissur, Kerala, India", 17, 400, P["mut"]) + '</g>')

    # ticker band
    b.append(f'<rect y="{H-BAND}" width="{W}" height="{BAND}" fill="{P["ink"]}"/>')
    b.append(f'<g transform="translate(0,{H-BAND+27})"><g class="tk">')
    for k in range(3):
        b.append(f'<text x="{k*L}" y="0" font-family="{MONO}" font-size="12.5" letter-spacing="1" fill="{P["paper2"]}" textLength="{L}" lengthAdjust="spacing" xml:space="preserve">{esc(S)}</text>')
    b.append('</g></g></g>')
    b.append(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="26" fill="none" stroke="{P["rule"]}"/>')
    return svg(W, H, "Parvathy M", "BCA (H), AI and Data Science. Machine learning, NLP, SQL, data analytics and explainable AI, shown as a notebook figure where a trend line emerges from scattered points, above a scrolling ticker of skills.", "".join(b), defs, css)


# ------------------------------------------------------------------ PROJECT CARDS
def art_redflag(a):
    o = []
    for (x1, y1, x2, y2) in [(40, 40, 120, 100), (120, 100, 210, 108), (300, 112, 420, 108), (440, 20, 560, 50), (560, 50, 575, 100), (40, 40, 100, 24)]:
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{P["rule"]}" stroke-width="1.5"/>')
    for (x, y) in [(40, 40), (120, 100), (210, 108), (300, 112), (420, 108), (440, 20), (560, 50), (575, 100), (100, 24)]:
        o.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{P["fig"]}" stroke="{P["faint"]}"/>')
    chain = [(90, 84), (180, 40), (290, 78), (390, 36), (490, 72)]
    for i, (p, q) in enumerate(zip(chain, chain[1:])):
        o.append(f'<path class="ln" style="animation-delay:{i*.7:.1f}s" pathLength="1" d="M{p[0]} {p[1]} L{q[0]} {q[1]}" stroke="{a}" stroke-width="2.6" stroke-linecap="round" fill="none"/>')
    for i, (x, y) in enumerate(chain):
        o.append(f'<g class="pulse" style="animation-delay:{i*.5:.1f}s"><circle cx="{x}" cy="{y}" r="13" fill="{a}" fill-opacity=".14" stroke="{a}" stroke-width="2"/></g>')
        o.append(t(x, y + 4.5, "$", 13, 700, a, "middle"))
    fx, fy = chain[-1]
    o.append(f'<path d="M{fx+18} {fy+6} V{fy-26}" stroke="{a}" stroke-width="2.2" stroke-linecap="round"/><g class="wave"><path d="M{fx+18} {fy-26} H{fx+42} L{fx+36} {fy-17} L{fx+42} {fy-8} H{fx+18}Z" fill="{a}"/></g>')
    return "".join(o)


def art_forecast(a):
    o = []
    for y in (28, 58, 88):
        o.append(f'<line x1="40" y1="{y}" x2="560" y2="{y}" stroke="{P["rule"]}" stroke-opacity=".8"/>')
    pts, fut = [], []
    for i in range(0, 49):
        x = 40 + i * 10.8
        y = 84 - 12 * math.sin(i / 6 * math.pi * .9) - i * .55
        (pts if i <= 30 else fut).append((x, y))
    fut.insert(0, pts[-1])
    top = [(x, y - 4 - i * 1.1) for i, (x, y) in enumerate(fut)]
    bot = [(x, y + 4 + i * 1.1) for i, (x, y) in enumerate(fut)]
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in top + bot[::-1])
    o.append(f'<polygon class="fd" points="{poly}" fill="{a}" fill-opacity=".2"/>')
    o.append(f'<polyline class="ln" pathLength="1" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{a}" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/>')
    o.append(f'<polyline class="mv" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in fut)}" fill="none" stroke="{a}" stroke-width="2.6" stroke-linecap="round"/>')
    o.append(f'<line x1="{pts[-1][0]:.1f}" y1="14" x2="{pts[-1][0]:.1f}" y2="116" stroke="{P["faint"]}" stroke-dasharray="3 4"/>')
    o.append(t(f"{pts[-1][0]+8:.1f}", 26, "6-month forecast", 12.5, 400, P["mut"], font=SERIF, extra='font-style="italic"'))
    o.append(t(48, 26, "Actual", 12.5, 400, P["mut"], font=SERIF, extra='font-style="italic"'))
    return "".join(o)


def art_phish(a):
    o = [f'<rect x="46" y="40" width="96" height="64" rx="9" fill="{P["fig"]}" stroke="{P["ink"]}" stroke-width="2"/>',
         f'<path d="M48 44 L94 78 L140 44" fill="none" stroke="{P["ink"]}" stroke-width="2" stroke-linejoin="round"/>',
         f'<g transform="translate(132,32)"><g class="pulse"><path d="M12 2 L23 22 H1 Z" fill="{P["red"]}"/>{t(12, 19, "!", 14, 800, "#fff", "middle")}</g></g>']
    for i, (x1, x2) in enumerate([(160, 214), (392, 446)]):
        o.append(f'<path d="M{x1} 72 H{x2}" stroke="{P["rule"]}" stroke-width="2.2" stroke-linecap="round"/>')
        o.append(f'<circle class="trav" style="--d:{x2-x1-8}px;animation-delay:{i*.9}s" cx="{x1}" cy="72" r="4.5" fill="{a}"/>')
    o.append(f'<rect x="222" y="46" width="162" height="52" rx="10" fill="{a}" fill-opacity=".1" stroke="{a}" stroke-width="1.6"/>')
    o.append(t(303, 77, "TF-IDF + Random Forest", 11.5, 600, P["ink"], "middle", MONO))
    o.append(f'<g class="stamp"><rect x="452" y="50" width="112" height="42" rx="8" fill="none" stroke="{P["red"]}" stroke-width="2.4"/>' + t(508, 77, "PHISHING", 14, 800, P["red"], "middle", MONO) + '</g>')
    return "".join(o)


def art_review(a):
    o = [f'<rect x="46" y="14" width="92" height="108" rx="8" fill="{P["fig"]}" stroke="{P["ink"]}" stroke-width="2"/>',
         f'<rect x="58" y="28" width="46" height="8" rx="4" fill="{a}"/>']
    for i, w in enumerate([68, 60, 68, 40, 62]):
        o.append(f'<rect x="58" y="{48+i*14}" width="{w}" height="5" rx="2.5" fill="{P["rule"]}"/>')
    o.append(f'<path d="M156 68 H204" stroke="{P["rule"]}" stroke-width="2.2" stroke-linecap="round"/>')
    o.append(f'<circle class="trav" style="--d:40px" cx="158" cy="68" r="4.5" fill="{a}"/>')
    for i, (lab, w) in enumerate([("Professionalism", 300), ("Hiring appeal", 230), ("ATS keywords", 270)]):
        y = 34 + i * 34
        o.append(t(226, y, lab, 13, 500, P["mut"], font=SERIF, extra='font-style="italic"'))
        o.append(f'<rect x="226" y="{y+8}" width="320" height="8" rx="4" fill="{P["paper2"]}" stroke="{P["rule"]}" stroke-width=".8"/>')
        o.append(f'<rect class="grow" style="animation-delay:{i*.4:.1f}s" x="226" y="{y+8}" width="{w}" height="8" rx="4" fill="{a}"/>')
    return "".join(o)


def project_card(fname, accent, art, num, title, sub, tags, big, small, alt):
    W, H = 600, 352
    defs = graph_paper("gpc", 20, 100) + f'<clipPath id="cc"><rect width="{W}" height="{H}" rx="20"/></clipPath>'
    b = [f'<g clip-path="url(#cc)"><rect width="{W}" height="{H}" fill="{P["paper"]}"/><rect width="{W}" height="138" fill="{P["fig"]}"/><rect width="{W}" height="138" fill="url(#gpc)"/>'
         f'<line x1="0" y1="138" x2="{W}" y2="138" stroke="{P["rule"]}"/>', art, "</g>"]
    b.append(f'<g class="rise">{t(W - 18, 130, f"Fig. {num}", 12.5, 700, P["faint"], "end", font=SERIF, extra=chr(102)+"ont-style=" + chr(34) + "italic" + chr(34))}</g>')
    b.append(t(28, 180, title, 25, 700, P["ink"], font=SERIF))
    b.append(t(28, 206, sub, 15, 400, P["mut"]))
    x = 28
    for tg in tags:
        w = tw(tg, 12.5, .6) + 22
        b.append(f'<rect x="{x:.1f}" y="222" width="{w:.1f}" height="26" rx="5" fill="{P["fig"]}" stroke="{P["rule"]}"/>' + t(f"{x+w/2:.1f}", 239.5, tg, 12.5, 500, P["mut"], "middle", MONO))
        x += w + 8
    b.append(f'<line x1="28" y1="266" x2="{W-28}" y2="266" stroke="{P["rule"]}"/>')
    b.append(t(28, 310, big, 42, 700, accent, font=SERIF))
    b.append(t(28, 334, small, 13.5, 400, P["mut"]))
    b.append(f'<g class="nudge">{t(W-28, 330, "View repository  →", 13.5, 700, accent, "end")}</g>')
    b.append(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="20" fill="none" stroke="{P["rule"]}"/>')
    write(fname, svg(W, H, title, alt, "".join(b), defs))


# ------------------------------------------------------------------ SKILLS (ledger)
SKILLS = [
    ("Data Analysis & SQL", P["blue"],
     ["SQL (MySQL)", "Window functions", "Joins & subqueries", "Data cleaning", "EDA", "Statistical analysis", "Pandas", "NumPy", "Excel (pivots, INDEX/MATCH)", "RDBMS"]),
    ("Machine Learning", P["red"],
     ["Scikit-learn", "Supervised classification", "Predictive analytics", "Feature engineering", "Anomaly detection", "Statsmodels", "KMeans", "PCA", "Holt-Winters"]),
    ("NLP & Explainable AI", P["plum"],
     ["TF-IDF", "spaCy", "Sentence Transformers", "TextBlob", "SHAP"]),
    ("Visualisation & Reporting", P["ochre"],
     ["Power BI", "Streamlit", "Plotly", "Matplotlib", "Seaborn", "Excel dashboards"]),
    ("Languages", P["teal"],
     ["Python", "SQL", "R", "Java", "C", "Kotlin"]),
    ("Tools & Development", P["blue"],
     ["Git", "GitHub", "Jupyter", "MySQL Workbench", "BigQuery", "GCP", "Flask", "HTML / CSS / JS", "REST APIs", "Android (Jetpack Compose)"]),
]


def skills():
    W, RX, LIMIT = 1200, 390, 88
    rows = []
    for title, col, items in SKILLS:
        lines, cur = [], []
        for it in items:
            if cur and len(" · ".join(cur + [it])) > LIMIT:
                lines.append(cur)
                cur = []
            cur.append(it)
        lines.append(cur)
        rows.append((title, col, lines, max(92, 40 + len(lines) * 32 + 22)))
    H = sum(r[3] for r in rows)
    defs = f'<clipPath id="sk"><rect width="{W}" height="{H}" rx="22"/></clipPath>'
    b = [f'<g clip-path="url(#sk)"><rect width="{W}" height="{H}" fill="{P["paper"]}"/>']
    y = 0
    for i, (title, col, lines, h) in enumerate(rows):
        defs += (f'<clipPath id="r{i}"><rect x="0" y="{y}" width="{W}" height="{h}"/></clipPath>'
                 f'<linearGradient id="s{i}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{col}" stop-opacity="0"/><stop offset=".5" stop-color="{col}" stop-opacity=".13"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient>')
        b.append(f'<g clip-path="url(#r{i})"><rect class="sweep" style="--d:{W}px;animation-delay:{i*1.1:.1f}s" x="-200" y="{y}" width="200" height="{h}" fill="url(#s{i})"/></g>')
        b.append(t(40, y + 58, f"0{i+1}", 34, 400, col, font=SERIF, extra='font-style="italic" fill-opacity=".85"'))
        b.append(t(100, y + 50, title, 19, 700, P["ink"], font=SERIF))
        b.append(f'<rect x="100" y="{y+62}" width="34" height="3" rx="1.5" fill="{col}"/>')
        for ln, cur in enumerate(lines):
            spans = f'<tspan fill="{col}" fill-opacity=".8"> · </tspan>'.join(f'<tspan>{esc(it)}</tspan>' for it in cur)
            b.append(f'<text x="{RX}" y="{y+44+ln*32}" font-family="{SANS}" font-size="16" font-weight="500" fill="{P["ink"]}">{spans}</text>')
        y += h
        if i < len(rows) - 1:
            b.append(f'<line x1="40" y1="{y}" x2="{W-40}" y2="{y}" stroke="{P["rule"]}"/>')
    b.append('</g>')
    b.append(f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="22" fill="none" stroke="{P["rule"]}"/>')
    return svg(W, H, "Skills", "Skills listed in six ledger rows: data analysis and SQL, machine learning, NLP and explainable AI, visualisation and reporting, languages, and tools and development.", "".join(b), defs)


# ------------------------------------------------------------------ HOW I WORK (timeline)
STEPS = [
    (P["blue"], "The question picks the route", ["SQL, Excel, pandas or ML:", "the simplest tool that", "answers the question."]),
    (P["teal"], "Check data before trusting it", ["Dates, duplicates, typos and", "missing values are fixed", "and verified first."]),
    (P["ochre"], "Compare before concluding", ["Several models on the same", "metrics, even from-scratch", "versus scikit-learn."]),
    (P["red"], "Finish with something usable", ["Dashboards, apps, reports", "and sites, not just", "notebooks."]),
]


def workflow():
    W, H = 1200, 270
    xs = [150, 450, 750, 1050]
    b = [f'<rect width="{W}" height="{H}" rx="22" fill="{P["paper"]}" stroke="{P["rule"]}"/>',
         f'<line x1="70" y1="70" x2="1130" y2="70" stroke="{P["rule"]}" stroke-width="3" stroke-linecap="round"/>',
         f'<line class="mv" x1="70" y1="70" x2="1130" y2="70" stroke="{P["faint"]}" stroke-width="1.5"/>']
    for i, ((col, title, lines), x) in enumerate(zip(STEPS, xs)):
        b.append(f'<circle class="ring" style="animation-delay:{i*2}s" cx="{x}" cy="70" r="16" fill="none" stroke="{col}" stroke-width="2"/>')
        b.append(f'<circle cx="{x}" cy="70" r="17" fill="{P["fig"]}" stroke="{col}" stroke-width="3"/>')
        b.append(t(x, 76, str(i + 1), 16, 700, col, "middle", SERIF))
        b.append(t(x, 122, f"STEP 0{i+1}", 11.5, 600, P["faint"], "middle", MONO, 'letter-spacing="2"'))
        b.append(t(x, 152, title, 19, 700, P["ink"], "middle", SERIF))
        for j, ln in enumerate(lines):
            b.append(t(x, 182 + j * 24, ln, 15, 400, P["mut"], "middle"))
    b.append(f'<circle class="trav" style="--d:1000px;animation-duration:8s" cx="75" cy="70" r="6" fill="{P["red"]}"/>')
    return svg(W, H, "How I work", "Four habits on a timeline: the question picks the route, check data before trusting it, compare before concluding, and finish with something usable.", "".join(b))


# ------------------------------------------------------------------ BUTTONS
def button(fname, kind, label, sub, col):
    W, H = 380, 84
    b = [f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="16" fill="{P["paper"]}" stroke="{P["rule"]}"/>',
         f'<rect x="14" y="14" width="56" height="56" rx="12" fill="{col}" fill-opacity=".1" stroke="{col}" stroke-opacity=".5"/>',
         icon(kind, 42, 42, col, 1.9),
         t(88, 39, label, 20, 700, P["ink"], font=SERIF),
         t(88, 61, sub, 13, 400, P["mut"], font=MONO),
         f'<g class="nudge">{t(W-26, 50, "→", 22, 600, col, "end")}</g>']
    write(fname, svg(W, H, label, f"{label}: {sub}", "".join(b)))


# ------------------------------------------------------------------ QUOTE
def quote():
    W, H = 1200, 210
    b = [f'<rect width="{W}" height="{H}" rx="22" fill="{P["paper2"]}" stroke="{P["rule"]}"/>',
         t(46, 150, "\u201c", 150, 700, P["red"], font=SERIF, extra='fill-opacity=".7"'),
         t(150, 92, "Clean data, honest models, clear decisions.", 38, 500, P["ink"], font=SERIF, extra='font-style="italic"'),
         f'<rect class="cover" x="140" y="48" width="820" height="62" fill="{P["paper2"]}"/>',
         f'<rect x="152" y="118" width="56" height="3" rx="1.5" fill="{P["red"]}"/>',
         f'<g class="rise" style="animation-delay:1.5s">{t(152, 160, "Every dataset has a question worth asking.", 22, 400, P["mut"], font=SERIF, extra=chr(102)+"ont-style=" + chr(34) + "italic" + chr(34))}</g>']
    return svg(W, H, "Quote", "Clean data, honest models, clear decisions. Every dataset has a question worth asking.", "".join(b), "", "")


# ------------------------------------------------------------------ MAIN
if __name__ == "__main__":
    write("hero.svg", hero())
    project_card("card-redflag.svg", P["red"], art_redflag(P["red"]), 1, "RedFlag", "Fraud detection in pure SQL",
                 ["MySQL", "Window functions", "Subqueries"], "12", "fraud patterns across 200,000 transactions",
                 "RedFlag: a network of transactions with a chain of flagged accounts. 12 fraud patterns found in 200,000 simulated transactions.")
    project_card("card-sales.svg", P["teal"], art_forecast(P["teal"]), 2, "Retail Sales Forecasting", "Driver analysis and Holt-Winters forecast for 8 stores",
                 ["Pandas", "Statsmodels", "Streamlit"], "73K", "transactions cleaned and analysed",
                 "Retail sales forecasting: actual sales line followed by a dashed six-month forecast. 73,000 transactions cleaned.")
    project_card("card-phishing.svg", P["ochre"], art_phish(P["ochre"]), 3, "Phishing Email Detection", "NLP classification with TF-IDF and metadata features",
                 ["scikit-learn", "TF-IDF", "Random Forest"], "98.41%", "accuracy on 82,486 emails",
                 "Phishing detection: an email flows into a TF-IDF and Random Forest classifier and is labelled phishing. 98.41 percent accuracy on 82,486 emails.")
    project_card("card-reviewer.svg", P["blue"], art_review(P["blue"]), 4, "AI GitHub Project Reviewer", "Recruiter-style README scoring",
                 ["TextBlob", "GitHub API", "Streamlit"], "3 scores", "professionalism, hiring appeal, ATS keywords",
                 "Project Reviewer: a README document is scored on professionalism, hiring appeal and ATS keyword strength.")
    write("skills.svg", skills())
    write("workflow.svg", workflow())
    write("quote.svg", quote())
    button("btn-email.svg", "mail", "Email", "parvathym133@gmail.com", P["red"])
    button("btn-linkedin.svg", "in", "LinkedIn", "in/parvathym155", P["blue"])
    button("btn-portfolio.svg", "globe", "Portfolio", "Coming soon", P["ochre"])
    button("btn-github.svg", "repo", "Repositories", "github.com/ParvathyM155", P["teal"])
