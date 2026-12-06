"""Builds every animated SVG used by the profile README (dark + light variants).
Run from the repo root:  python .github/scripts/build_visuals.py
Pure standard library. Output goes to assets/.
"""
import math, os, re
from xml.sax.saxutils import escape

OUT = "assets"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

T = {
    "dark": dict(fg="#E6EDF3", mut="#8B949E", faint="#30363D", card="#11161D", blue="#58A6FF",
                 orange="#FF8A4C", green="#3FB950", purple="#A371F7", red="#FF6B6B", on_orange="#1B1B1B"),
    "light": dict(fg="#1F2328", mut="#59636E", faint="#D0D7DE", card="#F6F8FA", blue="#0969DA",
                  orange="#D9480F", green="#1A7F37", purple="#8250DF", red="#CF222E", on_orange="#FFFFFF"),
}


def svg(w, h, title, desc, css, body, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
            f'aria-labelledby="t d"><title id="t">{escape(title)}</title><desc id="d">{escape(desc)}</desc>'
            f'<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
            f'<defs>{defs}</defs>{body}</svg>')


def kf(name, frames):
    """frames: list of (percent, css) -> @keyframes string"""
    return "@keyframes %s{%s}" % (name, "".join(f"{p:.4f}%{{{c}}}" for p, c in frames))


def write(name, theme, content):
    with open(os.path.join(OUT, f"{name}-{theme}.svg"), "w", encoding="utf-8") as f:
        f.write(content)


# ------------------------------------------------------------------ HERO
def hero(t):
    W, H = 900, 340
    cx, cy, R = 735, 170, 124
    css = f"""
.tr{{transform-origin:{cx}px {cy}px;animation:spin 6s linear infinite}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.bl{{opacity:.2;animation:blip 6s linear infinite}}
@keyframes blip{{0%{{opacity:1}}55%{{opacity:.2}}100%{{opacity:.2}}}}
.pg{{opacity:0;transform-box:fill-box;transform-origin:center;animation:ping 6s ease-out infinite}}
@keyframes ping{{0%{{opacity:.9;transform:scale(.6)}}30%{{opacity:0;transform:scale(3.2)}}100%{{opacity:0;transform:scale(3.2)}}}}
.wipe{{animation:wipe 1.5s cubic-bezier(.2,.7,.2,1) both}}
@keyframes wipe{{from{{width:0}}to{{width:520px}}}}
.bar{{transform-box:fill-box;transform-origin:left;animation:bar 1.3s .6s cubic-bezier(.2,.7,.2,1) both}}
@keyframes bar{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
.cur{{animation:cur 1s steps(1) infinite}}
@keyframes cur{{50%{{opacity:0}}}}
.rise{{opacity:0;animation:rise .7s ease-out forwards}}
@keyframes rise{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
.ph{{opacity:0}}
"""
    phrases = ["fraud & anomaly detection", "time-series forecasting", "applied NLP", "data storytelling"]
    for i in range(4):
        css += kf(f"r{i}", [(0, "opacity:0;transform:translateY(10px)"), (3, "opacity:1;transform:none"),
                            (22, "opacity:1;transform:none"), (25, "opacity:0;transform:translateY(-10px)"),
                            (100, "opacity:0")])
        css += f".r{i}{{animation:r{i} 12s linear infinite;animation-delay:{i*3}s}}"
    b = []
    b.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="{t["card"]}" stroke="{t["faint"]}"/>')
    b.append('<g clip-path="url(#pc)"><rect width="900" height="340" fill="url(#grid)" opacity=".55"/></g>')
    # radar
    for k in (.25, .5, .75, 1):
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{R*k}" fill="none" stroke="{t["faint"]}" stroke-width="1.2"/>')
    b.append(f'<path d="M{cx-R} {cy}H{cx+R}M{cx} {cy-R}V{cy+R}" stroke="{t["faint"]}" stroke-width="1.2"/>')
    slices = 14
    sw = 3.2
    sweep = []
    for s in range(slices):
        a1 = math.radians(-(slices - s) * sw)
        a2 = math.radians(-(slices - s - 1) * sw)
        x1, y1 = cx + R * math.cos(a1), cy + R * math.sin(a1)
        x2, y2 = cx + R * math.cos(a2), cy + R * math.sin(a2)
        sweep.append(f'<path d="M{cx} {cy}L{x1:.1f} {y1:.1f}A{R} {R} 0 0 1 {x2:.1f} {y2:.1f}Z" fill="{t["green"]}" '
                     f'opacity="{0.02 + 0.30 * (s + 1) / slices:.3f}"/>')
    sweep.append(f'<path d="M{cx} {cy}H{cx+R}" stroke="{t["green"]}" stroke-width="2" stroke-linecap="round"/>')
    b.append(f'<g class="tr">{"".join(sweep)}</g>')
    blips = [(20, .45, 0), (48, .78, 1), (80, .35, 0), (118, .62, 0), (150, .86, 1), (185, .5, 0),
             (214, .72, 0), (248, .4, 0), (282, .82, 1), (318, .58, 0), (338, .3, 0), (300, .35, 0)]
    for ang, rf, flag in blips:
        a = math.radians(ang)
        x, y = cx + R * rf * math.cos(a), cy + R * rf * math.sin(a)
        d = f"{ang / 360 * 6:.2f}s"
        if flag:
            b.append(f'<circle class="pg" style="animation-delay:{d}" cx="{x:.1f}" cy="{y:.1f}" r="6" fill="none" stroke="{t["orange"]}" stroke-width="2"/>')
            b.append(f'<circle class="bl" style="animation-delay:{d}" cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{t["orange"]}"/>')
        else:
            b.append(f'<circle class="bl" style="animation-delay:{d}" cx="{x:.1f}" cy="{y:.1f}" r="3.4" fill="{t["blue"]}"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="3" fill="{t["green"]}"/>')
    b.append(f'<text x="{cx}" y="{cy+R+26}" text-anchor="middle" font-family="{MONO}" font-size="12.5" fill="{t["mut"]}">'
             f'<tspan fill="{t["blue"]}">●</tspan> normal   <tspan fill="{t["orange"]}">●</tspan> flagged</text>')
    # left copy
    b.append(f'<text x="44" y="62" font-family="{MONO}" font-size="15" fill="{t["green"]}">~/parvathy $ <tspan fill="{t["mut"]}">whoami</tspan>'
             f'<tspan class="cur" fill="{t["green"]}"> ▍</tspan></text>')
    b.append('<g clip-path="url(#nm)"><rect class="wipe" x="44" y="68" height="90" width="520" fill="#fff"/></g>')
    b.append(f'<g clip-path="url(#nm2)"><text x="42" y="132" font-family="{SANS}" font-size="70" font-weight="800" letter-spacing="-2.5" fill="{t["fg"]}">Parvathy M</text></g>')
    b.append(f'<rect class="bar" x="44" y="148" width="150" height="5" rx="2.5" fill="url(#ag)"/>')
    b.append(f'<text class="rise" style="animation-delay:.9s" x="44" y="190" font-family="{SANS}" font-size="26" font-weight="650" fill="{t["fg"]}">Aspiring Data Analyst</text>')
    for i, p in enumerate(phrases):
        b.append(f'<text class="ph r{i}" x="44" y="226" font-family="{MONO}" font-size="19" fill="{t["orange"]}"><tspan fill="{t["mut"]}">focus → </tspan>{escape(p)}</text>')
    chips = [("SQL + Python", t["blue"], 124), ("4 internships", t["green"], 128), ("ISRO-IIRS", t["purple"], 108)]
    x = 44
    for i, (lab, col, w) in enumerate(chips):
        b.append(f'<g class="rise" style="animation-delay:{1.3+i*.15:.2f}s"><rect x="{x}" y="256" width="{w}" height="30" rx="15" fill="none" stroke="{col}" stroke-width="1.5"/>'
                 f'<circle cx="{x+16}" cy="271" r="4" fill="{col}"/><text x="{x+28}" y="276" font-family="{SANS}" font-size="13.5" font-weight="600" fill="{t["fg"]}">{lab}</text></g>')
        x += w + 10
    b.append(f'<text x="44" y="314" font-family="{SANS}" font-size="14" fill="{t["mut"]}">BCA (Hons.) · AI &amp; Data Science · Thrissur, Kerala</text>')
    defs = (f'<pattern id="grid" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" fill="none" stroke="{t["faint"]}" stroke-width="1"/>'
            f'<animateTransform attributeName="patternTransform" type="translate" from="0 0" to="30 30" dur="4s" repeatCount="indefinite"/></pattern>'
            f'<clipPath id="pc"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18"/></clipPath>'
            f'<clipPath id="nm"><rect class="wipe" x="44" y="68" height="90" width="520"/></clipPath>'
            f'<clipPath id="nm2"><rect class="wipe" x="44" y="68" height="90" width="520"/></clipPath>'
            f'<linearGradient id="ag" x1="0" x2="1"><stop offset="0" stop-color="{t["orange"]}"/><stop offset="1" stop-color="{t["purple"]}"/></linearGradient>')
    # simplify: remove the visible white wipe rect (kept only as clip)
    body = "".join(b).replace('<g clip-path="url(#nm)"><rect class="wipe" x="44" y="68" height="90" width="520" fill="#fff"/></g>', '')
    return svg(W, H, "Parvathy M, Aspiring Data Analyst",
               "Name and title beside an animated radar that sweeps a field of transactions and flags the anomalies in orange. A rotating line lists focus areas: fraud and anomaly detection, forecasting, applied NLP and data storytelling.",
               css, body, defs)


# --------------------------------------------------------------- TERMINAL
KW = {"SELECT", "FROM", "GROUP", "BY", "HAVING", "ORDER", "AS", "DESC"}
FN = {"COUNT", "FLOOR", "UNIX_TIMESTAMP"}


def sql_spans(line, t):
    out = []
    for m in re.finditer(r"(--.*$)|([A-Za-z_][A-Za-z_0-9]*)|(\d+)|(\s+)|(.)", line):
        s = m.group(0)
        if m.group(1): col = t["mut"]
        elif m.group(2): col = t["orange"] if s.upper() in KW else (t["purple"] if s.upper() in FN else t["fg"])
        elif m.group(3): col = t["blue"]
        else: col = t["fg"]
        out.append(f'<tspan fill="{col}">{escape(s)}</tspan>')
    return "".join(out)


def terminal(t):
    W, H, CW, LH, X0, Y0 = 900, 400, 9.0, 25, 40, 92
    lines = ["-- illustrative velocity-fraud rule, simulated data",
             "SELECT account_id, COUNT(*) AS txns_in_10min",
             "FROM   transactions",
             "GROUP  BY account_id, FLOOR(UNIX_TIMESTAMP(txn_time) / 600)",
             "HAVING txns_in_10min >= 5",
             "ORDER  BY txns_in_10min DESC;"]
    DUR = 20.0
    css = "@keyframes all{0%{opacity:1}94%{opacity:1}98%{opacity:0}100%{opacity:0}}.all{animation:all " + str(DUR) + "s linear infinite}"
    css += ".cur{animation:cur 1s steps(1) infinite}@keyframes cur{50%{opacity:0}}"
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="{t["card"]}" stroke="{t["faint"]}"/>',
         f'<path d="M1 44H{W-1}" stroke="{t["faint"]}"/>']
    for i, c in enumerate((t["red"], t["orange"], t["green"])):
        b.append(f'<circle cx="{26+i*20}" cy="23" r="6" fill="{c}"/>')
    b.append(f'<text x="{W/2}" y="28" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{t["mut"]}">redflag.sql  ·  MySQL</text>')
    inner = []
    cur = 0.5
    clips = []
    for i, ln in enumerate(lines):
        n = len(ln)
        dur = n * 0.034
        s, e = cur / DUR * 100, (cur + dur) / DUR * 100
        w = n * CW
        y = Y0 + i * LH
        css += kf(f"w{i}", [(0, "width:0"), (s, "width:0"), (e, f"width:{w}px"), (100, f"width:{w}px")])
        css += f".w{i}{{animation:w{i} {DUR}s steps({n}) infinite}}"
        css += kf(f"c{i}", [(0, "opacity:0;transform:translateX(0)"), (s, "opacity:0;transform:translateX(0)"),
                            (s + .01, "opacity:1;transform:translateX(0)"), (e, f"opacity:1;transform:translateX({w}px)"),
                            (e + .01, "opacity:0"), (100, "opacity:0")])
        css += f".c{i}{{animation:c{i} {DUR}s steps({n}) infinite}}"
        clips.append(f'<clipPath id="k{i}"><rect class="w{i}" x="{X0}" y="{y-18}" height="24" width="0"/></clipPath>')
        inner.append(f'<g clip-path="url(#k{i})"><text xml:space="preserve" x="{X0}" y="{y}" font-family="{MONO}" font-size="15" '
                     f'textLength="{w}" lengthAdjust="spacingAndGlyphs">{sql_spans(ln, t)}</text></g>')
        inner.append(f'<rect class="c{i}" x="{X0}" y="{y-14}" width="8" height="18" fill="{t["green"]}" opacity="0"/>')
        cur += dur + 0.25
    ys = Y0 + len(lines) * LH + 14
    r0 = cur / DUR * 100
    rows = [("account_id", "txns_in_10min", None), ("A-10482", "9", 1), ("A-20917", "7", 1), ("A-33051", "6", 1)]
    for j, (a, bb, fl) in enumerate(rows):
        st = r0 + j * 1.8
        css += kf(f"o{j}", [(0, "opacity:0;transform:translateY(6px)"), (st, "opacity:0;transform:translateY(6px)"),
                            (st + 1.5, "opacity:1;transform:none"), (100, "opacity:1;transform:none")])
        css += f".o{j}{{animation:o{j} {DUR}s ease-out infinite}}"
        y = ys + j * 24
        col = t["mut"] if j == 0 else t["fg"]
        dot = f'<circle cx="{X0+3}" cy="{y-5}" r="4" fill="{t["orange"]}"/>' if fl else ""
        inner.append(f'<g class="o{j}" opacity="0">{dot}<text x="{X0+18}" y="{y}" font-family="{MONO}" font-size="14" fill="{col}">{a}</text>'
                     f'<text x="{X0+190}" y="{y}" font-family="{MONO}" font-size="14" fill="{col}">{bb}</text></g>')
    st = r0 + 4 * 1.8 + 1
    css += kf("fin", [(0, "opacity:0;transform:translateY(6px)"), (st, "opacity:0;transform:translateY(6px)"),
                      (st + 2, "opacity:1;transform:none"), (100, "opacity:1;transform:none")])
    css += f".fin{{animation:fin {DUR}s ease-out infinite}}"
    yf = ys + 4 * 24 + 22
    inner.append(f'<g class="fin" opacity="0"><text x="{X0}" y="{yf}" font-family="{SANS}" font-size="19" font-weight="700" fill="{t["green"]}">'
                 f'✓ 12 fraud patterns found <tspan fill="{t["fg"]}" font-weight="500">across 200,000 simulated transactions</tspan></text></g>')
    body = "".join(b) + f'<g class="all">{"".join(inner)}</g>'
    return svg(W, H, "RedFlag fraud detection in SQL",
               "A terminal types out an illustrative SQL query that flags accounts with five or more transactions in ten minutes, then shows sample flagged accounts and the headline result: 12 fraud patterns found across 200,000 simulated transactions.",
               css, body, "".join(clips))


# --------------------------------------------------------------- COUNTERS
def counters(t):
    W, H, DUR, N = 900, 150, 10.0, 26
    items = [("200K", 200, "K", 0, t["blue"], "transactions screened", "RedFlag, pure SQL"),
             ("12", 12, "", 0, t["orange"], "fraud patterns found", "velocity, card testing, mule chains"),
             ("73K", 73, "K", 0, t["green"], "retail transactions analysed", "8 stores, 2 years"),
             ("98.4%", 98.41, "%", 1, t["purple"], "phishing detection accuracy", "Random Forest, 82,486 emails")]
    centers = [112, 337, 562, 787]
    css = ".bar{transform-box:fill-box;transform-origin:left;animation:bar 10s ease-out infinite}"
    css += kf("bar", [(0, "opacity:1;transform:scaleX(0)"), (22, "opacity:1;transform:scaleX(1)"), (92, "opacity:1;transform:scaleX(1)"), (97, "opacity:0;transform:scaleX(1)"), (100, "opacity:0;transform:scaleX(0)")])
    b = []
    for k, (fin, target, suf, dec, col, lab, sub) in enumerate(items):
        cx = centers[k]
        if k:
            b.append(f'<path d="M{cx-112.5} 22V128" stroke="{t["faint"]}"/>')
        dt = 2.0 / N
        for f in range(N):
            p = (f + 1) / N
            v = target * (1 - (1 - p) ** 3)
            txt = (f"{v:.{dec}f}" if dec else f"{round(v)}") + suf
            if f == N - 1:
                txt = fin
            a = f * dt
            bnd = (f + 1) * dt if f < N - 1 else 9.4
            kt = f"0;{max(a,0.0001)/DUR:.4f};{bnd/DUR:.4f};1"
            b.append(f'<text x="{cx}" y="76" text-anchor="middle" font-family="{SANS}" font-size="54" font-weight="800" letter-spacing="-1.5" fill="{col}" opacity="0">'
                     f'{txt}<animate attributeName="opacity" values="0;1;0;0" keyTimes="{kt}" calcMode="discrete" dur="{DUR}s" repeatCount="indefinite"/></text>')
        b.append(f'<rect class="bar" x="{cx-34}" y="90" width="68" height="4" rx="2" fill="{col}"/>')
        b.append(f'<text x="{cx}" y="116" text-anchor="middle" font-family="{SANS}" font-size="15.5" font-weight="650" fill="{t["fg"]}">{lab}</text>')
        b.append(f'<text x="{cx}" y="136" text-anchor="middle" font-family="{SANS}" font-size="12.5" fill="{t["mut"]}">{sub}</text>')
    return svg(W, H, "Key numbers",
               "200 thousand transactions screened, 12 fraud patterns found, 73 thousand retail transactions analysed and 98.4 percent phishing detection accuracy, each counting up.",
               css, "".join(b))


# ---------------------------------------------------------------- MARQUEE
def marquee(t):
    W, H = 900, 112
    rows = [["Python", "SQL", "Pandas", "NumPy", "scikit-learn", "Statsmodels", "Streamlit", "Plotly", "Power BI", "Excel", "Matplotlib"],
            ["MySQL", "BigQuery", "GCP", "Flask", "spaCy", "SHAP", "TF-IDF", "KMeans · PCA", "Holt-Winters", "Git", "Jupyter"]]
    cols = [t["blue"], t["orange"], t["green"], t["purple"]]
    css = ""
    b = []
    for r, names in enumerate(rows):
        x = 0
        chips = []
        for i, n in enumerate(names):
            w = len(n) * 8.1 + 44
            c = cols[(i + r) % 4]
            chips.append((x, w, n, c))
            x += w + 14
        setw = x
        g = []
        for rep in range(2):
            for (cx0, w, n, c) in chips:
                xx = cx0 + rep * setw
                g.append(f'<rect x="{xx:.1f}" y="0" width="{w:.1f}" height="34" rx="17" fill="{t["card"]}" stroke="{t["faint"]}"/>'
                         f'<circle cx="{xx+18:.1f}" cy="17" r="4.5" fill="{c}"/>'
                         f'<text x="{xx+30:.1f}" y="22" font-family="{SANS}" font-size="14" font-weight="600" fill="{t["fg"]}" '
                         f'textLength="{len(n)*8.1:.1f}" lengthAdjust="spacing">{escape(n)}</text>')
        frm, to = (0, -setw) if r == 0 else (-setw, 0)
        css += kf(f"m{r}", [(0, f"transform:translateX({frm:.1f}px)"), (100, f"transform:translateX({to:.1f}px)")])
        css += f".m{r}{{animation:m{r} {34 + r*6}s linear infinite}}"
        b.append(f'<g transform="translate(0 {10 + r*48})"><g class="m{r}">{"".join(g)}</g></g>')
    defs = ('<linearGradient id="fd" x1="0" x2="1"><stop offset="0" stop-color="#000"/><stop offset=".07" stop-color="#fff"/>'
            '<stop offset=".93" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>'
            f'<mask id="mk" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="url(#fd)"/></mask>')
    return svg(W, H, "Tools and skills",
               "Two rows of skill chips scrolling in opposite directions: Python, SQL, Pandas, NumPy, scikit-learn, Statsmodels, Streamlit, Plotly, Power BI, Excel, MySQL, BigQuery, GCP, Flask, spaCy, SHAP, TF-IDF, KMeans, Holt-Winters, Git and Jupyter.",
               css, f'<g mask="url(#mk)">{"".join(b)}</g>', defs)


# --------------------------------------------------------------- TIMELINE
def timeline(t):
    W, H, DUR = 900, 300, 14.0
    y = 150
    m2x = lambda m: 60 + m / 46 * 780
    nodes = [(0, "2024", "BCA (Hons.) begins", "AI & Data Science", t["blue"], "up", "start"),
             (10, "Jun 2025", "ISRO-IIRS + AICTE AI", "geodata analytics, AI internship", t["purple"], "down", "start"),
             (13, "Sep 2025", "VOIS internship", "conversational data analysis with LLMs", t["green"], "up", "start"),
             (22, "Jun 2026", "AI/ML internship at IICT", "summer internship", t["orange"], "down", "start"),
             (46, "2028", "Graduation", "expected", t["mut"], "down", "end")]
    css = kf("draw", [(0, "opacity:1;stroke-dashoffset:1"), (30, "opacity:1;stroke-dashoffset:0"), (92, "opacity:1;stroke-dashoffset:0"), (96, "opacity:0;stroke-dashoffset:0"), (100, "opacity:0;stroke-dashoffset:1")])
    css += f".line{{stroke-dasharray:1;stroke-dashoffset:1;animation:draw {DUR}s ease-out infinite}}"
    b = [f'<path d="M60 {y}H840" stroke="{t["faint"]}" stroke-width="3" stroke-linecap="round" stroke-dasharray="2 8"/>',
         f'<path class="line" pathLength="1" d="M60 {y}H{m2x(28.5):.1f}" stroke="url(#tg)" stroke-width="4" stroke-linecap="round" fill="none"/>']
    for i, (m, date, title, sub, col, side, anch) in enumerate(nodes):
        x = m2x(m)
        st = 0.4 + min(m, 28.5) / 28.5 * 3.6
        s = st / DUR * 100
        css += kf(f"n{i}", [(0, "opacity:0;transform:scale(.2)"), (s, "opacity:0;transform:scale(.2)"), (s + 2.2, "opacity:1;transform:scale(1.25)"),
                            (s + 3.6, "opacity:1;transform:scale(1)"), (92, "opacity:1;transform:scale(1)"), (96, "opacity:0"), (100, "opacity:0")])
        css += f".n{i}{{transform-box:fill-box;transform-origin:center;animation:n{i} {DUR}s ease-out infinite}}"
        dy = -1 if side == "up" else 1
        tx = x - 4 if anch == "start" else x + 4
        ta = "start" if anch == "start" else "end"
        dash = ' stroke-dasharray="3 4"' if col == t["mut"] else ""
        if dy < 0:
            yd, yt, ys_ = y - 82, y - 64, y - 46
        else:
            yd, yt, ys_ = y + 56, y + 76, y + 94
        b.append(f'<g class="n{i}"><path d="M{x:.1f} {y}V{y+dy*30}" stroke="{col}" stroke-width="1.5"{dash}/>'
                 f'<circle cx="{x:.1f}" cy="{y}" r="9" fill="{t["card"]}" stroke="{col}" stroke-width="3"/>'
                 f'<text x="{tx:.1f}" y="{yd}" text-anchor="{ta}" font-family="{MONO}" font-size="13" font-weight="700" fill="{col}">{date}</text>'
                 f'<text x="{tx:.1f}" y="{yt}" text-anchor="{ta}" font-family="{SANS}" font-size="16" font-weight="700" fill="{t["fg"]}">{escape(title)}</text>'
                 f'<text x="{tx:.1f}" y="{ys_}" text-anchor="{ta}" font-family="{SANS}" font-size="12.5" fill="{t["mut"]}">{escape(sub)}</text></g>')
    nx = m2x(28.5)
    css += kf("now", [(0, "opacity:0"), (4.2 / DUR * 100, "opacity:0"), (5.0 / DUR * 100, "opacity:1"), (92, "opacity:1"), (96, "opacity:0"), (100, "opacity:0")])
    css += ".now{animation:now %ss linear infinite}" % DUR
    css += "@keyframes pu{0%{opacity:.7;transform:scale(1)}100%{opacity:0;transform:scale(3.4)}}.pu{transform-box:fill-box;transform-origin:center;animation:pu 1.8s ease-out infinite}"
    b.append(f'<g class="now" opacity="0"><circle class="pu" cx="{nx:.1f}" cy="{y}" r="8" fill="{t["green"]}"/><circle cx="{nx:.1f}" cy="{y}" r="8" fill="{t["green"]}"/>'
             f'<path d="M{nx:.1f} {y-12}V{y-40}" stroke="{t["green"]}" stroke-width="1.5"/>'
             f'<text x="{nx-4:.1f}" y="{y-64}" font-family="{MONO}" font-size="13" font-weight="700" fill="{t["green"]}">Now · Dec 2026</text>'
             f'<text x="{nx-4:.1f}" y="{y-48}" font-family="{SANS}" font-size="12.5" fill="{t["mut"]}">6th of 8 semesters</text></g>')
    defs = f'<linearGradient id="tg" gradientUnits="userSpaceOnUse" x1="60" x2="840" y1="0" y2="0"><stop offset="0" stop-color="{t["blue"]}"/><stop offset=".55" stop-color="{t["purple"]}"/><stop offset="1" stop-color="{t["orange"]}"/></linearGradient>'
    return svg(W, H, "Journey so far",
               "A timeline: BCA starts in 2024; ISRO-IIRS geodata analytics and an AICTE AI internship in June 2025; a VOIS internship on conversational data analysis in September 2025; an AI and ML internship at IICT in June 2026; now in the sixth of eight semesters; graduation expected in 2028.",
               css, "".join(b), defs)


# --------------------------------------------------------------- CAROUSEL
def carousel(t):
    W, H, DUR, N = 900, 300, 28.0, 4
    cards = [
        dict(title="RedFlag: fraud detection in pure SQL", line="No Python, no ML libraries. Window functions and subqueries only.",
             metric="12", label="fraud patterns found across 200K simulated transactions", tags=["MySQL", "window functions", "subqueries"], col=t["orange"], viz="spike"),
        dict(title="Retail sales analytics & forecasting", line="Promotions and discounts had no measurable effect on units sold.",
             metric="73K", label="transactions · 8 stores · 2 years · Holt-Winters forecast", tags=["Statsmodels", "KMeans", "Streamlit"], col=t["green"], viz="bars"),
        dict(title="Phishing email detection with NLP", line="TF-IDF text features plus URL-count and length metadata.",
             metric="98.41%", label="accuracy with Random Forest on 82,486 emails", tags=["scikit-learn", "TF-IDF", "NLP"], col=t["purple"], viz="gauge"),
        dict(title="AI GitHub Project Reviewer", line="Scores a README the way a recruiter would read it.",
             metric="3", label="scores: professionalism · hiring appeal · ATS keywords", tags=["TextBlob", "GitHub API", "Streamlit"], col=t["blue"], viz="meters"),
    ]
    css = ".fx{opacity:0}"
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="{t["card"]}" stroke="{t["faint"]}"/>']
    for i, c in enumerate(cards):
        s = i * 25.0
        e = s + 25.0
        css += kf(f"cd{i}", [(0, "opacity:0;transform:translateX(30px)")] if i else [(0, "opacity:1;transform:none")])
        # explicit windows
        fr = []
        if i == 0:
            fr = [(0, "opacity:1;transform:none"), (22.5, "opacity:1;transform:none"), (25, "opacity:0;transform:translateX(-30px)"),
                  (97.5, "opacity:0;transform:translateX(30px)"), (100, "opacity:1;transform:none")]
        else:
            fr = [(0, "opacity:0;transform:translateX(30px)"), (s - 0.0001, "opacity:0;transform:translateX(30px)"), (s + 2.5, "opacity:1;transform:none"),
                  (e - 2.5, "opacity:1;transform:none"), (e, "opacity:0;transform:translateX(-30px)"), (100, "opacity:0")]
        css = css.replace(kf(f"cd{i}", [(0, "opacity:0;transform:translateX(30px)")] if i else [(0, "opacity:1;transform:none")]), "")
        css += kf(f"cd{i}", fr) + f".cd{i}{{animation:cd{i} {DUR}s ease-in-out infinite}}"
        col = c["col"]
        g = [f'<text x="40" y="62" font-family="{SANS}" font-size="25" font-weight="750" fill="{t["fg"]}">{escape(c["title"])}</text>',
             f'<text x="40" y="90" font-family="{SANS}" font-size="14.5" fill="{t["mut"]}">{escape(c["line"])}</text>',
             f'<text x="38" y="168" font-family="{SANS}" font-size="64" font-weight="800" letter-spacing="-2" fill="{col}">{c["metric"]}</text>',
             f'<text x="40" y="196" font-family="{SANS}" font-size="14" fill="{t["fg"]}">{escape(c["label"])}</text>']
        x = 40
        for tg in c["tags"]:
            w = len(tg) * 7.4 + 26
            g.append(f'<rect x="{x}" y="214" width="{w:.0f}" height="26" rx="13" fill="none" stroke="{col}" stroke-width="1.3"/>'
                     f'<text x="{x+13}" y="231" font-family="{MONO}" font-size="12" fill="{t["fg"]}">{escape(tg)}</text>')
            x += w + 8
        # viz area: x 560..860, y 40..220
        vx, vy = 570, 50
        a1 = lambda d: s + d  # percent offsets
        if c["viz"] == "spike":
            pts = [(0, 100), (14, 98), (28, 102), (40, 97), (52, 20), (62, 104), (74, 99), (88, 96), (100, 52), (112, 102), (126, 98), (140, 101),
                   (156, 99), (170, 14), (182, 104), (200, 99), (216, 97), (230, 100), (246, 24), (258, 102), (272, 99), (290, 100)]
            d = "M" + "L".join(f"{vx+px},{vy+py}" for px, py in pts)
            css += kf(f"sp{i}", [(0, "stroke-dashoffset:1"), (s, "stroke-dashoffset:1"), (s + 8, "stroke-dashoffset:0"), (100, "stroke-dashoffset:0")])
            css += f".sp{i}{{stroke-dasharray:1;stroke-dashoffset:1;animation:sp{i} {DUR}s ease-out infinite}}"
            g.append(f'<path d="M{vx} {vy+100}H{vx+290}" stroke="{t["faint"]}" stroke-dasharray="3 5"/>')
            g.append(f'<path class="sp{i}" pathLength="1" d="{d}" fill="none" stroke="{t["blue"]}" stroke-width="2.4" stroke-linejoin="round"/>')
            for k, (px, py) in enumerate([(52, 20), (170, 14), (246, 24)]):
                st = s + 3.5 + k * 1.6
                css += kf(f"fl{i}{k}", [(0, "opacity:0;transform:scale(.3)"), (st, "opacity:0;transform:scale(.3)"), (st + 1, "opacity:1;transform:scale(1.4)"), (st + 2, "opacity:1;transform:scale(1)"), (100, "opacity:1;transform:scale(1)")])
                css += f".fl{i}{k}{{transform-box:fill-box;transform-origin:center;animation:fl{i}{k} {DUR}s ease-out infinite}}"
                g.append(f'<circle class="fl{i}{k}" cx="{vx+px}" cy="{vy+py}" r="6" fill="{col}" opacity="0"/>')
            g.append(f'<text x="{vx}" y="{vy+140}" font-family="{MONO}" font-size="12" fill="{t["mut"]}">transaction velocity → flagged bursts</text>')
        elif c["viz"] == "bars":
            labs = [("category mix", 98, 1), ("unit price", 78, 1), ("discount depth", 5, 0), ("promotions", 4, 0)]
            for k, (lb, hh, drv) in enumerate(labs):
                bx = vx + 8 + k * 74
                st = s + 2 + k * 1.2
                css += kf(f"br{i}{k}", [(0, "transform:scaleY(0)"), (st, "transform:scaleY(0)"), (st + 4, "transform:scaleY(1)"), (100, "transform:scaleY(1)")])
                css += f".br{i}{k}{{transform-box:fill-box;transform-origin:bottom;animation:br{i}{k} {DUR}s cubic-bezier(.2,.7,.2,1) infinite}}"
                cc = col if drv else t["mut"]
                g.append(f'<rect class="br{i}{k}" x="{bx}" y="{vy+130-hh}" width="46" height="{hh}" rx="6" fill="{cc}"/>')
                g.append(f'<text x="{bx+23}" y="{vy+150}" text-anchor="middle" font-family="{SANS}" font-size="11" fill="{t["fg"]}">{lb.split()[0]}</text>')
                g.append(f'<text x="{bx+23}" y="{vy+163}" text-anchor="middle" font-family="{SANS}" font-size="11" fill="{t["mut"]}">{(lb.split()[1:] or [''])[0]}</text>')
            g.append(f'<path d="M{vx} {vy+130}H{vx+300}" stroke="{t["faint"]}"/>')
            g.append(f'<text x="{vx}" y="{vy+8}" font-family="{MONO}" font-size="11" fill="{t["mut"]}">driver analysis (schematic)</text>')
        elif c["viz"] == "gauge":
            gx, gy, r = vx + 150, vy + 125, 100
            arc = f"M{gx-r} {gy}A{r} {r} 0 0 1 {gx+r} {gy}"
            css += kf(f"ga{i}", [(0, "stroke-dashoffset:1"), (s, "stroke-dashoffset:1"), (s + 8, "stroke-dashoffset:0.04"), (100, "stroke-dashoffset:0.04")])
            css += f".ga{i}{{stroke-dasharray:1;stroke-dashoffset:1;animation:ga{i} {DUR}s cubic-bezier(.2,.7,.2,1) infinite}}"
            g.append(f'<path d="{arc}" fill="none" stroke="{t["faint"]}" stroke-width="16" stroke-linecap="round"/>')
            g.append(f'<path class="ga{i}" pathLength="1" d="{arc}" fill="none" stroke="{col}" stroke-width="16" stroke-linecap="round"/>')
            g.append(f'<text x="{gx}" y="{gy-12}" text-anchor="middle" font-family="{SANS}" font-size="34" font-weight="800" fill="{t["fg"]}">96%</text>')
            g.append(f'<text x="{gx}" y="{gy+18}" text-anchor="middle" font-family="{SANS}" font-size="12" fill="{t["mut"]}">phishing confidence, unseen email</text>')
        else:
            ms = [("professionalism", 0.86), ("hiring appeal", 0.7), ("ATS keywords", 0.78)]
            for k, (lb, fr_) in enumerate(ms):
                yy = vy + 20 + k * 52
                st = s + 2 + k * 1.5
                css += kf(f"mt{i}{k}", [(0, "transform:scaleX(0)"), (st, "transform:scaleX(0)"), (st + 5, "transform:scaleX(1)"), (100, "transform:scaleX(1)")])
                css += f".mt{i}{k}{{transform-box:fill-box;transform-origin:left;animation:mt{i}{k} {DUR}s cubic-bezier(.2,.7,.2,1) infinite}}"
                g.append(f'<text x="{vx}" y="{yy}" font-family="{SANS}" font-size="13" font-weight="600" fill="{t["fg"]}">{lb}</text>')
                g.append(f'<rect x="{vx}" y="{yy+8}" width="290" height="12" rx="6" fill="{t["faint"]}"/>')
                g.append(f'<rect class="mt{i}{k}" x="{vx}" y="{yy+8}" width="{290*fr_:.0f}" height="12" rx="6" fill="{col}"/>')
            g.append(f'<text x="{vx}" y="{vy+176}" font-family="{MONO}" font-size="11" fill="{t["mut"]}">sample output (schematic)</text>')
        b.append(f'<g class="fx cd{i}">{"".join(g)}</g>')
    # progress
    for i, c in enumerate(cards):
        s = i * 25.0
        cx = 40 + i * 26
        css += kf(f"dt{i}", [(0, "opacity:.25"), (max(s - .0001, 0), "opacity:.25"), (s + .0001, "opacity:1"), (s + 25, "opacity:1"), (s + 25.0001, "opacity:.25"), (100, "opacity:.25")]) if i < 3 else \
               kf(f"dt{i}", [(0, "opacity:.25"), (s - .0001, "opacity:.25"), (s, "opacity:1"), (100, "opacity:1")])
        css += f".dt{i}{{animation:dt{i} {DUR}s linear infinite}}"
        b.append(f'<circle class="dt{i}" cx="{cx}" cy="270" r="5" fill="{c["col"]}"/>')
    css += kf("pg", [(0, "transform:scaleX(0)"), (25, "transform:scaleX(1)"), (25.0001, "transform:scaleX(0)"), (50, "transform:scaleX(1)"), (50.0001, "transform:scaleX(0)"),
                     (75, "transform:scaleX(1)"), (75.0001, "transform:scaleX(0)"), (100, "transform:scaleX(1)")])
    css += f".pg{{transform-box:fill-box;transform-origin:left;animation:pg {DUR}s linear infinite}}"
    b.append(f'<rect x="150" y="268" width="710" height="4" rx="2" fill="{t["faint"]}"/><rect class="pg" x="150" y="268" width="710" height="4" rx="2" fill="{t["mut"]}"/>')
    return svg(W, H, "Featured projects",
               "A slideshow of four projects: RedFlag fraud detection in SQL with 12 fraud patterns found; retail analytics on 73 thousand transactions; phishing email detection at 98.41 percent accuracy; and an AI GitHub project reviewer.",
               css, "".join(b))


# ------------------------------------------------------------- BUTTONS
def icon(kind, x, y, col):
    if kind == "mail":
        return f'<g transform="translate({x} {y})" fill="none" stroke="{col}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><rect x="0" y="2" width="22" height="16" rx="3"/><path d="M1 4l10 8 10-8"/></g>'
    if kind == "in":
        return (f'<g transform="translate({x} {y})"><rect width="22" height="22" rx="5" fill="{col}"/>'
                f'<text x="11" y="17" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="800" fill="#0d1117">in</text></g>')
    if kind == "repo":
        return f'<g transform="translate({x} {y})" fill="none" stroke="{col}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M3 2h15a2 2 0 012 2v14H5a2 2 0 00-2 2z"/><path d="M3 20V2M7 18h13"/></g>'
    return ""


def button(t, label, kind, ic, w, h=48, small=False):
    primary = kind == "primary"
    fill = t["orange"] if primary else "none"
    stroke = t["orange"] if primary else t["mut"]
    txt = t["on_orange"] if primary else t["fg"]
    r = h / 2
    css = ".sh{animation:sh 5s ease-in-out infinite}@keyframes sh{0%{transform:translateX(-90px) skewX(-20deg)}28%,100%{transform:translateX(" + str(w + 60) + "px) skewX(-20deg)}}"
    fs = 14.5 if small else 17
    if ic:
        body = icon(ic, 22, (h - 22) / 2, txt) + f'<text x="56" y="{h/2+fs*.35:.1f}" font-family="{SANS}" font-size="{fs}" font-weight="700" fill="{txt}">{label}</text>'
    else:
        body = f'<text x="{w/2}" y="{h/2+fs*.35:.1f}" text-anchor="middle" font-family="{SANS}" font-size="{fs}" font-weight="650" fill="{txt}">{label}</text>'
    shine_col = "#fff" if primary else t["blue"]
    shine_op = ".35" if primary else ".16"
    b = (f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{r-1}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
         f'<g clip-path="url(#bc)"><rect class="sh" x="0" y="-4" width="34" height="{h+8}" fill="{shine_col}" opacity="{shine_op}"/></g>{body}')
    defs = f'<clipPath id="bc"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{r-1}"/></clipPath>'
    return svg(w, h, label, f"{label} button", css, b, defs)


# ---------------------------------------------------------------- DIVIDER / FOOTER
def divider(t):
    W, H = 900, 36
    d = f"M0 18H380L392 18 400 6 410 30 420 12 428 18H900"
    css = "@keyframes tv{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}.tv{stroke-dasharray:.09 .91;animation:tv 3.6s linear infinite}"
    b = (f'<path d="{d}" fill="none" stroke="{t["faint"]}" stroke-width="2" stroke-linecap="round"/>'
         f'<path class="tv" pathLength="1" d="{d}" fill="none" stroke="url(#dg)" stroke-width="3" stroke-linecap="round"/>')
    defs = f'<linearGradient id="dg" gradientUnits="userSpaceOnUse" x1="0" x2="900"><stop offset="0" stop-color="{t["blue"]}"/><stop offset=".5" stop-color="{t["orange"]}"/><stop offset="1" stop-color="{t["purple"]}"/></linearGradient>'
    return svg(W, H, "Section divider", "An animated pulse line.", css, b, defs)


def footer(t):
    W, H = 900, 190
    def wave(amp, ph, y0):
        pts = []
        for x in range(0, 1501, 25):
            pts.append(f"{x},{y0 + amp*math.sin((x/300)*2*math.pi + ph):.1f}")
        return "M" + "L".join(pts) + f"L1500,{H}L0,{H}Z"
    css = ""
    layers = [(14, 0, 118, t["blue"], .16, 12), (11, 2, 132, t["orange"], .18, 9), (8, 4, 148, t["purple"], .2, 15)]
    b = []
    for i, (amp, ph, y0, col, op, sp) in enumerate(layers):
        css += kf(f"wv{i}", [(0, "transform:translateX(0)"), (100, "transform:translateX(-300px)")])
        css += f".wv{i}{{animation:wv{i} {sp}s linear infinite}}"
        b.append(f'<path class="wv{i}" d="{wave(amp, ph, y0)}" fill="{col}" opacity="{op}"/>')
    css += "@keyframes fl{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}.fl{animation:fl 4s ease-in-out infinite}"
    b.append(f'<g class="fl"><text x="450" y="62" text-anchor="middle" font-family="{SANS}" font-size="30" font-weight="800" letter-spacing="-.6" fill="{t["fg"]}">Let’s turn messy data into clear decisions.</text>'
             f'<text x="450" y="92" text-anchor="middle" font-family="{SANS}" font-size="16" fill="{t["mut"]}">Looking for a data analyst internship. Say hello below.</text></g>')
    return svg(W, H, "Let’s talk", "An animated wave under the line: Let’s turn messy data into clear decisions.", css, f'<g clip-path="url(#fc)">{"".join(b)}</g>',
               f'<clipPath id="fc"><rect width="{W}" height="{H}"/></clipPath>')


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, fn in (("hero", hero), ("terminal", terminal), ("counters", counters), ("marquee", marquee),
                     ("timeline", timeline), ("carousel", carousel), ("divider", divider), ("footer", footer)):
        for th, tt in T.items():
            write(name, th, fn(tt))
    for th, tt in T.items():
        write("btn-email", th, button(tt, "Email me", "primary", "mail", 168))
        write("btn-linkedin", th, button(tt, "LinkedIn", "ghost", "in", 158))
        write("btn-repos", th, button(tt, "Repositories", "ghost", "repo", 192))
        for key, lab, w in (("projects", "Projects", 104), ("skills", "Skills", 88), ("journey", "Journey", 98), ("contact", "Contact", 98)):
            write(f"nav-{key}", th, button(tt, lab, "ghost", None, w, h=36, small=True))
    print("built", len(os.listdir(OUT)), "files")


if __name__ == "__main__":
    main()
