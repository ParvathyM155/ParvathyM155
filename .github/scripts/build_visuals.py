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
    W, H, DUR = 900, 340, 9.0
    css = f"""
.wipe{{animation:wipe 1.5s cubic-bezier(.2,.7,.2,1) both}}
@keyframes wipe{{from{{width:0}}to{{width:520px}}}}
.bar{{transform-box:fill-box;transform-origin:left;animation:bar 1.3s .6s cubic-bezier(.2,.7,.2,1) both}}
@keyframes bar{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
.cur{{animation:cur 1s steps(1) infinite}}
@keyframes cur{{50%{{opacity:0}}}}
.rise{{animation:rise .7s ease-out both}}
@keyframes rise{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
.pu{{transform-box:fill-box;transform-origin:center;animation:pu 1.8s ease-out infinite}}
@keyframes pu{{0%{{opacity:.7;transform:scale(1)}}100%{{opacity:0;transform:scale(3.2)}}}}
.ph{{opacity:0}}
@media (prefers-reduced-motion:reduce){{.r0{{opacity:1!important;transform:none!important}}.cur{{display:none}}}}
"""
    phrases = ["data cleaning & EDA", "SQL & Python analysis", "dashboards & reporting", "data storytelling"]
    for i in range(4):
        css += kf(f"r{i}", [(0, "opacity:0;transform:translateY(10px)"), (3, "opacity:1;transform:none"),
                            (22, "opacity:1;transform:none"), (25, "opacity:0;transform:translateY(-10px)"), (100, "opacity:0")])
        css += f".r{i}{{animation:r{i} 12s linear infinite;animation-delay:{i*3}s}}"
    # dashboard animation
    css += kf("fade", [(0, "opacity:1"), (92, "opacity:1"), (97, "opacity:0"), (100, "opacity:0")])
    css += f".dsh{{animation:fade {DUR}s linear infinite}}"
    css += kf("draw", [(0, "stroke-dashoffset:1"), (4, "stroke-dashoffset:1"), (38, "stroke-dashoffset:0"), (100, "stroke-dashoffset:0")])
    css += f".ln{{stroke-dasharray:1;animation:draw {DUR}s ease-out infinite}}"
    css += kf("area", [(0, "opacity:0"), (30, "opacity:0"), (42, "opacity:1"), (100, "opacity:1")])
    css += f".ar{{animation:area {DUR}s linear infinite}}"
    css += kf("pop", [(0, "opacity:0;transform:scale(.2)"), (37, "opacity:0;transform:scale(.2)"), (41, "opacity:1;transform:scale(1.3)"), (44, "opacity:1;transform:scale(1)"), (100, "opacity:1;transform:scale(1)")])
    css += f".dt{{transform-box:fill-box;transform-origin:center;animation:pop {DUR}s ease-out infinite}}"
    heights = [26, 34, 30, 42, 38, 50, 46, 62]
    for k in range(8):
        st = 8 + k * 3.2
        css += kf(f"b{k}", [(0, "transform:scaleY(0)"), (st, "transform:scaleY(0)"), (st + 7, "transform:scaleY(1)"), (100, "transform:scaleY(1)")])
        css += f".b{k}{{transform-box:fill-box;transform-origin:bottom;animation:b{k} {DUR}s cubic-bezier(.2,.7,.2,1) infinite}}"
    b = []
    b.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="{t["card"]}" stroke="{t["faint"]}"/>')
    b.append('<g clip-path="url(#pc)"><rect width="900" height="340" fill="url(#grid)" opacity=".4"/></g>')
    # left copy
    b.append(f'<text x="44" y="62" font-family="{MONO}" font-size="15" fill="{t["green"]}">~/parvathy $ <tspan fill="{t["mut"]}">whoami</tspan>'
             f'<tspan class="cur" fill="{t["green"]}"> ▍</tspan></text>')
    b.append(f'<g clip-path="url(#nm)"><text x="42" y="132" font-family="{SANS}" font-size="70" font-weight="800" letter-spacing="-2.5" fill="{t["fg"]}">Parvathy M</text></g>')
    b.append(f'<rect class="bar" x="44" y="148" width="150" height="5" rx="2.5" fill="url(#ag)"/>')
    b.append(f'<text class="rise" style="animation-delay:.9s" x="44" y="190" font-family="{SANS}" font-size="26" font-weight="650" fill="{t["fg"]}">Aspiring Data Analyst</text>')
    for i, p in enumerate(phrases):
        b.append(f'<text class="ph r{i}" x="44" y="226" font-family="{MONO}" font-size="19" fill="{t["orange"]}"><tspan fill="{t["mut"]}">skills → </tspan>{escape(p)}</text>')
    b.append(f'<g class="rise" style="animation-delay:1.3s"><rect x="44" y="244" width="296" height="30" rx="15" fill="none" stroke="{t["green"]}" stroke-width="1.5"/>'
             f'<circle class="pu" cx="61" cy="259" r="4.5" fill="{t["green"]}"/><circle cx="61" cy="259" r="4.5" fill="{t["green"]}"/>'
             f'<text x="74" y="264" font-family="{SANS}" font-size="13.5" font-weight="600" fill="{t["fg"]}">Open to data analyst internships</text></g>')
    b.append(f'<text x="44" y="314" font-family="{SANS}" font-size="14" fill="{t["mut"]}">BCA (Hons.) · AI &amp; Data Science · Thrissur, Kerala</text>')
    # dashboard panel
    px, py, pw, ph = 520, 44, 340, 252
    b.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="14" fill="{t["fg"]}" fill-opacity=".03" stroke="{t["faint"]}"/>')
    for k, c in enumerate((t["orange"], t["green"], t["blue"])):
        b.append(f'<circle cx="{px+20+k*14}" cy="{py+20}" r="4" fill="{c}" opacity=".85"/>')
    b.append(f'<text x="{px+pw-20}" y="{py+24}" text-anchor="end" font-family="{MONO}" font-size="11.5" fill="{t["mut"]}">analysis.ipynb</text>')
    b.append(f'<path d="M{px} {py+38}H{px+pw}" stroke="{t["faint"]}"/>')
    x0, x1, ytop, ybot = px + 24, px + pw - 24, py + 62, py + 142
    for gy in (ytop, (ytop + ybot) / 2, ybot):
        b.append(f'<path d="M{x0} {gy}H{x1}" stroke="{t["faint"]}" stroke-dasharray="3 5"/>')
    ys = [138, 122, 130, 108, 114, 92, 98, 76]
    pts = [(x0 + i * (x1 - x0) / 7, py + y - 20) for i, y in enumerate(ys)]
    line = "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area = line + f"L{x1:.1f},{ybot}L{x0:.1f},{ybot}Z"
    d = []
    d.append(f'<path class="ar" d="{area}" fill="url(#af)"/>')
    d.append(f'<path class="ln" pathLength="1" d="{line}" fill="none" stroke="url(#lg)" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>')
    lx, ly = pts[-1]
    d.append(f'<g class="dt"><circle class="pu" cx="{lx:.1f}" cy="{ly:.1f}" r="5" fill="{t["orange"]}"/><circle cx="{lx:.1f}" cy="{ly:.1f}" r="5.5" fill="{t["orange"]}" stroke="{t["card"]}" stroke-width="2"/></g>')
    base = py + ph - 22
    d.append(f'<path d="M{x0} {base}H{x1}" stroke="{t["faint"]}"/>')
    bw, gap = 24, (x1 - x0 - 8 * 24) / 7
    for k, hh in enumerate(heights):
        col = t["orange"] if k == 7 else t["blue"]
        d.append(f'<rect class="b{k}" x="{x0 + k*(bw+gap):.1f}" y="{base-hh}" width="{bw}" height="{hh}" rx="5" fill="{col}" opacity="{1 if k==7 else .8}"/>')
    b.append(f'<g class="dsh">{"".join(d)}</g>')
    defs = (f'<pattern id="grid" width="30" height="30" patternUnits="userSpaceOnUse"><path d="M30 0H0V30" fill="none" stroke="{t["faint"]}" stroke-width="1"/>'
            f'<animateTransform attributeName="patternTransform" type="translate" from="0 0" to="30 30" dur="4s" repeatCount="indefinite"/></pattern>'
            f'<clipPath id="pc"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18"/></clipPath>'
            f'<clipPath id="nm"><rect class="wipe" x="44" y="68" height="90" width="520"/></clipPath>'
            f'<linearGradient id="ag" x1="0" x2="1"><stop offset="0" stop-color="{t["orange"]}"/><stop offset="1" stop-color="{t["purple"]}"/></linearGradient>'
            f'<linearGradient id="lg" gradientUnits="userSpaceOnUse" x1="{x0}" x2="{x1}" y1="0" y2="0"><stop offset="0" stop-color="{t["blue"]}"/><stop offset="1" stop-color="{t["purple"]}"/></linearGradient>'
            f'<linearGradient id="af" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{t["blue"]}" stop-opacity=".28"/><stop offset="1" stop-color="{t["blue"]}" stop-opacity="0"/></linearGradient>')
    return svg(W, H, "Parvathy M, Aspiring Data Analyst",
               "Name and title beside an animated analysis notebook that draws a rising trend line and a bar chart. A rotating line lists skills: data cleaning and EDA, SQL and Python analysis, dashboards and reporting, and data storytelling. A green status pill reads: Open to data analyst internships.",
               css, "".join(b), defs)


# ------------------------------------------------------------ PROJECT CARDS
CARDS = [
    dict(key="redflag", repo="redflag-sql", kick="SQL · FRAUD ANALYTICS", title="RedFlag",
         sub=["Fraud detection in pure SQL, with no", "Python and no ML libraries."],
         metric="12", label="fraud patterns across 200K simulated transactions",
         tags=["MySQL", "Window functions", "Subqueries"], col="orange"),
    dict(key="retail", repo="retail-sales-forecasting", kick="PYTHON · FORECASTING · DASHBOARD", title="Retail Sales Forecasting",
         sub=["What drives revenue across 8 stores,", "and what comes next."],
         metric="73K", label="transactions cleaned, plus a 6-month forecast",
         tags=["Statsmodels", "KMeans", "Streamlit"], col="green"),
    dict(key="phishing", repo="phishing-email-detection", kick="NLP · CLASSIFICATION", title="Phishing Email Detection",
         sub=["TF-IDF text features combined with", "URL-count and length metadata."],
         metric="98.41%", label="accuracy with Random Forest on 82,486 emails",
         tags=["scikit-learn", "TF-IDF", "NLP"], col="purple"),
    dict(key="reviewer", repo="AI-Github-Project-Reviewer", kick="NLP · STREAMLIT APP", title="AI Project Reviewer",
         sub=["Scores a GitHub README the way", "a recruiter would read it."],
         metric="3", label="scores per README, including ATS keyword strength",
         tags=["TextBlob", "GitHub API", "Streamlit"], col="blue"),
]


def card(t, c):
    W, H = 420, 268
    col = t[c["col"]]
    css = ("@keyframes shn{0%{transform:translateX(-90px)}45%,100%{transform:translateX(430px)}}.shn{animation:shn 5s ease-in-out infinite}"
           "@keyframes nud{0%,100%{transform:translateX(0)}50%{transform:translateX(5px)}}.nud{animation:nud 2.2s ease-in-out infinite}")
    b = [f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="{t["card"]}" stroke="{t["faint"]}"/>',
         f'<g clip-path="url(#cc)"><rect x="0" y="0" width="{W}" height="5" fill="{col}"/><rect class="shn" x="0" y="0" width="80" height="5" fill="#fff" opacity=".55"/></g>',
         f'<text x="24" y="38" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing=".8" fill="{col}">{escape(c["kick"])}</text>',
         f'<text x="24" y="70" font-family="{SANS}" font-size="24" font-weight="750" letter-spacing="-.4" fill="{t["fg"]}">{escape(c["title"])}</text>',
         f'<text x="24" y="95" font-family="{SANS}" font-size="13.5" fill="{t["mut"]}">{escape(c["sub"][0])}</text>',
         f'<text x="24" y="114" font-family="{SANS}" font-size="13.5" fill="{t["mut"]}">{escape(c["sub"][1])}</text>',
         f'<text x="22" y="168" font-family="{SANS}" font-size="46" font-weight="800" letter-spacing="-1.5" fill="{col}">{escape(c["metric"])}</text>',
         f'<text x="24" y="190" font-family="{SANS}" font-size="13" fill="{t["fg"]}">{escape(c["label"])}</text>']
    x = 24
    for tg in c["tags"]:
        w = len(tg) * 7 + 24
        b.append(f'<rect x="{x}" y="206" width="{w:.0f}" height="24" rx="12" fill="none" stroke="{col}" stroke-width="1.3"/>'
                 f'<text x="{x+12}" y="222" font-family="{MONO}" font-size="11.5" fill="{t["fg"]}">{escape(tg)}</text>')
        x += w + 8
    b.append(f'<path d="M24 240H{W-24}" stroke="{t["faint"]}"/>')
    b.append(f'<text x="24" y="258" font-family="{MONO}" font-size="11" fill="{t["mut"]}">{escape(c["repo"])}</text>')
    b.append(f'<g class="nud"><text x="{W-24}" y="258" text-anchor="end" font-family="{SANS}" font-size="13" font-weight="700" fill="{col}">View project →</text></g>')
    defs = f'<clipPath id="cc"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16"/></clipPath>'
    return svg(W, H, c["title"], f'{c["title"]}: {" ".join(c["sub"])} {c["metric"]} {c["label"]}. Built with {", ".join(c["tags"])}.', css, "".join(b), defs)


# ------------------------------------------------------------- BUTTONS
def icon(kind, x, y, col, T_IN="#0d1117"):
    if kind == "mail":
        return f'<g transform="translate({x} {y})" fill="none" stroke="{col}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><rect x="0" y="2" width="22" height="16" rx="3"/><path d="M1 4l10 8 10-8"/></g>'
    if kind == "in":
        return (f'<g transform="translate({x} {y})"><rect width="22" height="22" rx="5" fill="{col}"/>'
                f'<text x="11" y="17" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="800" fill="{T_IN}">in</text></g>')
    if kind == "web":
        return (f'<g transform="translate({x} {y})" fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="9.5"/>'
                f'<path d="M1.5 11h19"/><path d="M11 1.5c3.6 3.4 3.6 15.6 0 19M11 1.5c-3.6 3.4-3.6 15.6 0 19"/></g>')
    if kind == "repo":
        return f'<g transform="translate({x} {y})" fill="none" stroke="{col}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"><path d="M2 6a2 2 0 012-2h5l2 3h9a2 2 0 012 2v9a2 2 0 01-2 2H4a2 2 0 01-2-2z"/></g>'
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
        body = icon(ic, 22, (h - 22) / 2, txt, t["card"]) + f'<text x="56" y="{h/2+fs*.35:.1f}" font-family="{SANS}" font-size="{fs}" font-weight="700" fill="{txt}">{label}</text>'
    else:
        body = f'<text x="{w/2}" y="{h/2+fs*.35:.1f}" text-anchor="middle" font-family="{SANS}" font-size="{fs}" font-weight="650" fill="{txt}">{label}</text>'
    shine_col = "#fff" if primary else t["blue"]
    shine_op = ".35" if primary else ".16"
    b = (f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{r-1}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
         f'<g clip-path="url(#bc)"><rect class="sh" x="0" y="-4" width="34" height="{h+8}" fill="{shine_col}" opacity="{shine_op}"/></g>{body}')
    defs = f'<clipPath id="bc"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{r-1}"/></clipPath>'
    return svg(w, h, label, f"{label} button", css, b, defs)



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
             f'<text x="450" y="92" text-anchor="middle" font-family="{SANS}" font-size="16" fill="{t["mut"]}">Open to data analyst internships. Say hello below.</text></g>')
    return svg(W, H, "Let’s talk", "An animated wave under the line: Let’s turn messy data into clear decisions.", css, f'<g clip-path="url(#fc)">{"".join(b)}</g>',
               f'<clipPath id="fc"><rect width="{W}" height="{H}"/></clipPath>')


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, fn in (("hero", hero), ("marquee", marquee), ("divider", divider), ("footer", footer)):
        for th, tt in T.items():
            write(name, th, fn(tt))
    for th, tt in T.items():
        for c in CARDS:
            write(f"card-{c['key']}", th, card(tt, c))
        write("btn-email", th, button(tt, "Email me", "primary", "mail", 168))
        write("btn-linkedin", th, button(tt, "LinkedIn", "ghost", "in", 158))
        write("btn-portfolio", th, button(tt, "Portfolio", "ghost", "web", 168))
        write("btn-repos", th, button(tt, "View all repositories", "ghost", "repo", 276))
        for key, lab, w in (("projects", "Projects", 104), ("skills", "Skills", 88), ("experience", "Experience", 116), ("contact", "Contact", 98)):
            write(f"nav-{key}", th, button(tt, lab, "ghost", None, w, h=36, small=True))
    print("built", len(os.listdir(OUT)), "files")


if __name__ == "__main__":
    main()
