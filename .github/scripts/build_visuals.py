#!/usr/bin/env python3
"""Builds the metro-map visuals for the profile README into assets/.
Pure standard library. Run from the repo root:  python .github/scripts/build_visuals.py
Edit the CONTENT section to change names, links, skills or milestones, then re-run.
"""
import math, os, random
from xml.sax.saxutils import escape as esc

W = 880
FONT = "'Helvetica Neue',Helvetica,Arial,'Segoe UI',Roboto,sans-serif"

# ---------------------------------------------------------------- tokens
T = {
    "dark": dict(panel="#13234A", ink="#EAF0FF", mut="#9FB0D6", faint="#2C4278", sf="#13234A", ss="#EAF0FF",
                 grid="#FFFFFF", gop=".05",
                 red="#FF5A5F", amber="#FFB020", teal="#19C3A6", blue="#4C8DFF", violet="#A26BFF", pink="#FF5FA2"),
    "light": dict(panel="#F1F5FC", ink="#10244A", mut="#4F6086", faint="#C3D1EA", sf="#FFFFFF", ss="#10244A",
                  grid="#10244A", gop=".06",
                  red="#E0393E", amber="#E58A00", teal="#0E9F88", blue="#2D6BEA", violet="#7C4DD6", pink="#D6307C"),
}
BOARD = dict(bg="#0E1A38", edge="#2A4075", tile="#1B2D5B", ink="#F4F7FF", mut="#9FB0D6", amber="#FFC247",
             red="#FF5A5F", teal="#19C3A6", blue="#4C8DFF", violet="#A26BFF", pink="#FF5FA2")

CSS = ("@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}"
       "@keyframes pop{from{opacity:0;transform:scale(.4)}to{opacity:1;transform:scale(1)}}"
       "@keyframes fade{from{opacity:0}to{opacity:1}}"
       ".ln{stroke-dasharray:1;animation:draw 1.5s cubic-bezier(.35,.7,.2,1) both}"
       ".pop{transform-box:fill-box;transform-origin:center;animation:pop .45s cubic-bezier(.3,1.4,.5,1) both}"
       ".fd{animation:fade .7s ease both}"
       "@media (prefers-reduced-motion:reduce){.ln,.pop,.fd{animation:none}}")


# ---------------------------------------------------------------- helpers
def wrap(w, h, title, desc, body, css=CSS):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">'
            f'<title id="t">{esc(title)}</title><desc id="d">{esc(desc)}</desc><style>{css}</style>{body}</svg>')


def txt(x, y, s, size=14, wt=400, fill="#000", anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{wt}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{esc(s)}</text>')


def unit(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy)
    return dx / n, dy / n


def offset_pts(pts, d):
    segs = [unit(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    out = []
    for i, p in enumerate(pts):
        if i in (0, len(pts) - 1):
            u = segs[0] if i == 0 else segs[-1]
            out.append((p[0] + u[1] * d, p[1] - u[0] * d))
        else:
            u1, u2 = segs[i - 1], segs[i]
            n1, n2 = (u1[1], -u1[0]), (u2[1], -u2[0])
            k = d / (1 + n1[0] * n2[0] + n1[1] * n2[1])
            out.append((p[0] + (n1[0] + n2[0]) * k, p[1] + (n1[1] + n2[1]) * k))
    return out


def rounded_path(pts, d, R=56):
    """Parallel line at signed offset d (positive = left of travel) with concentric rounded bends."""
    o = offset_pts(pts, d)
    cmd = [f"M{o[0][0]:.1f} {o[0][1]:.1f}"]
    for i in range(1, len(o) - 1):
        u1, u2 = unit(o[i - 1], o[i]), unit(o[i], o[i + 1])
        cross = u1[0] * u2[1] - u1[1] * u2[0]
        th = math.acos(max(-1, min(1, u1[0] * u2[0] + u1[1] * u2[1])))
        r = R + d if cross > 0 else R - d
        t = r * math.tan(th / 2)
        a = (o[i][0] - u1[0] * t, o[i][1] - u1[1] * t)
        b = (o[i][0] + u2[0] * t, o[i][1] + u2[1] * t)
        cmd.append(f"L{a[0]:.1f} {a[1]:.1f}Q{o[i][0]:.1f} {o[i][1]:.1f} {b[0]:.1f} {b[1]:.1f}")
    cmd.append(f"L{o[-1][0]:.1f} {o[-1][1]:.1f}")
    return "".join(cmd)


def panel(t, w, h, rx=24, grid=True):
    s = (f'<defs><clipPath id="c"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath></defs>'
         f'<rect width="{w}" height="{h}" rx="{rx}" fill="{t["panel"]}"/>')
    if grid:
        g = "".join(f'M{x} 0V{h}' for x in range(40, w, 40)) + "".join(f'M0 {y}H{w}' for y in range(40, h, 40))
        s += f'<path d="{g}" stroke="{t["grid"]}" stroke-opacity="{t["gop"]}" stroke-width="1" clip-path="url(#c)" fill="none"/>'
    return s


def write(name, svg):
    os.makedirs("assets", exist_ok=True)
    with open(f"assets/{name}.svg", "w", encoding="utf-8") as f:
        f.write(svg)


# ---------------------------------------------------------------- HERO
def hero(theme):
    t = T[theme]
    cols = [t["violet"], t["blue"], t["teal"], t["amber"], t["red"]]  # top to bottom
    H = 420
    P = [(-30, 346), (190, 346), (250, 286), (560, 286), (660, 186), (846, 186)]
    b = panel(t, W, H, 28)
    lines = ""
    for i, c in enumerate(cols):
        d = (2 - i) * 12
        lines += (f'<path class="ln" pathLength="1" style="animation-delay:{i*.14:.2f}s" d="{rounded_path(P, d)}" '
                  f'fill="none" stroke="{c}" stroke-width="9" stroke-linecap="butt"/>')
    b += f'<g clip-path="url(#c)">{lines}</g>'
    stops = [(95, 346, "Raw data"), (330, 286, "Clean"), (480, 286, "Explore"), (740, 186, "Model")]
    for k, (x, y, name) in enumerate(stops):
        dl = 1.0 + k * .22
        b += (f'<rect class="pop" style="animation-delay:{dl:.2f}s" x="{x-10}" y="{y-34}" width="20" height="68" rx="10" '
              f'fill="{t["sf"]}" stroke="{t["ss"]}" stroke-width="3.5"/>')
        b += txt(x, y + 54, name, 15, 700, t["ink"], "middle", f'class="fd" style="animation-delay:{dl+.2:.2f}s"')
    b += (f'<rect class="pop" style="animation-delay:1.9s" x="840" y="150" width="13" height="72" rx="6.5" fill="{t["ink"]}"/>')
    b += txt(872, 240, "Decision", 15, 700, t["ink"], "end", 'class="fd" style="animation-delay:2.1s"')
    b += txt(48, 138, "Parvathy M", 78, 800, t["ink"], extra='letter-spacing="-2.5"')
    b += txt(50, 184, "Aspiring Data Analyst", 28, 700, t["blue"])
    b += txt(50, 218, "BCA (Hons.) student in AI and Data Science", 16, 400, t["mut"])
    b += txt(50, 240, "Thrissur, Kerala, India", 16, 400, t["mut"])
    b += f'<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="27.5" fill="none" stroke="{t["faint"]}" stroke-width="1.5"/>'
    return wrap(W, H, "Parvathy M, Aspiring Data Analyst",
                "A metro map in which five coloured lines run together through the stations Raw data, Clean, Explore and Model to the terminus Decision.", b)


# ---------------------------------------------------------------- NAV
NAV = [("projects", "Projects", "blue"), ("skills", "Skills", "teal"), ("education-and-training", "Education", "amber"), ("contact", "Contact", "pink")]


def nav(theme, i):
    t = T[theme]
    slug, label, col = NAV[i]
    x0 = 110 if i == 0 else 0
    x1 = 110 if i == len(NAV) - 1 else 220
    b = f'<line x1="{x0}" y1="30" x2="{x1}" y2="30" stroke="{t[col]}" stroke-width="10"/>'
    b += f'<circle cx="110" cy="30" r="13" fill="{t["sf"]}" stroke="{t["ss"]}" stroke-width="4"/>'
    b += txt(110, 72, label, 18, 700, t["ink"], "middle")
    return wrap(220, 88, f"Go to {label}", f"A station on the line that jumps to the {label} section.", b, "")


# ---------------------------------------------------------------- DIVIDER
def divider(theme):
    t = T[theme]
    cols = [t["violet"], t["blue"], t["teal"], t["amber"], t["red"]]
    b = (f'<defs><linearGradient id="g"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".18" stop-color="#fff"/>'
         f'<stop offset=".82" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
         f'<mask id="m"><rect width="{W}" height="36" fill="url(#g)"/></mask></defs><g mask="url(#m)">')
    for i, c in enumerate(cols):
        b += f'<line x1="0" y1="{9+i*4.5:.1f}" x2="{W}" y2="{9+i*4.5:.1f}" stroke="{c}" stroke-width="3"/>'
    b += f'</g><rect x="{W/2-8}" y="1" width="16" height="34" rx="8" fill="{t["sf"]}" stroke="{t["ss"]}" stroke-width="3"/>'
    return wrap(W, 36, "Section divider", "Five thin coloured lines pass through a single station.", b, "")


# ---------------------------------------------------------------- PROJECT BOARD ROWS
PROJECTS = [
    ("row-redflag", "R", "red", "RedFlag", "Fraud detection in pure SQL",
     ("Transactions", "Window functions", "Fraud flags"), "12", "fraud patterns found", "https://github.com/ParvathyM155/redflag-sql"),
    ("row-sales", "S", "teal", "Sales forecasting", "Retail analytics, 8 stores",
     ("Sales data", "Holt-Winters", "Forecast"), "73K", "transactions cleaned", "https://github.com/ParvathyM155/retail-sales-forecasting"),
    ("row-phishing", "P", "violet", "Phishing detection", "NLP classification of emails",
     ("Emails", "Random Forest", "Verdict"), "98.41%", "accuracy on 82,486 emails", "https://github.com/ParvathyM155/phishing-email-detection"),
    ("row-reviewer", "A", "blue", "Project Reviewer", "Recruiter-style README scoring",
     ("README", "NLP scoring", "Score"), "3", "scores per README", "https://github.com/ParvathyM155/AI-Github-Project-Reviewer"),
]


def board_row(letter, col, title, sub, route, big, cap):
    B = BOARD
    c = B[col]
    h = 104
    b = f'<rect x="2" y="6" width="{W-4}" height="92" rx="18" fill="{B["bg"]}" stroke="{B["edge"]}" stroke-width="1.5"/>'
    b += f'<circle cx="56" cy="52" r="25" fill="{c}"/>' + txt(56, 62, letter, 27, 800, B["bg"], "middle")
    b += txt(100, 48, title, 24, 800, B["ink"]) + txt(100, 72, sub, 14, 400, B["mut"])
    xs = (384, 502, 620)
    b += f'<line x1="{xs[0]}" y1="46" x2="{xs[2]}" y2="46" stroke="{c}" stroke-width="5"/>'
    for k, (x, lab) in enumerate(zip(xs, route)):
        fill = c if k == 2 else B["bg"]
        b += f'<circle cx="{x}" cy="46" r="8" fill="{fill}" stroke="{c}" stroke-width="3.5"/>'
        b += txt(x, 74, lab, 12.5, 400, B["mut"], "middle")
    # split-flap tiles, right aligned
    widths = [19 if ch == "." else 32 for ch in big]
    total = sum(widths) + 4 * (len(big) - 1)
    x = 862 - total
    for ch, wd in zip(big, widths):
        b += f'<rect x="{x}" y="20" width="{wd}" height="46" rx="6" fill="{B["tile"]}"/>'
        b += f'<line x1="{x}" y1="43" x2="{x+wd}" y2="43" stroke="{B["bg"]}" stroke-width="1.6"/>'
        b += txt(x + wd / 2, 53, ch, 32, 800, B["amber"], "middle")
        x += wd + 4
    b += txt(862, 85, cap, 12.5, 400, B["mut"], "end")
    return wrap(W, h, f"{title}: {sub}. {big} {cap}.", f"Departures-board row for the project {title}, showing its route {' to '.join(route)} and the headline result {big} {cap}.", b, "")


# ---------------------------------------------------------------- SKILLS MAP
SKILLS = [
    ("Languages", "L", "blue", ["Python", "SQL", "R", "Java", "C", "Kotlin"]),
    ("Analysis", "A", "red", ["Cleaning", "SQL", "EDA", "Statistics", "Joins", "Excel", "Window fns", "Pivots"]),
    ("Visualisation", "V", "amber", ["Power BI", "Streamlit", "Plotly", "Matplotlib", "Seaborn", "Excel"]),
    ("ML and NLP", "M", "violet", ["scikit-learn", "Statsmodels", "KMeans", "PCA", "Holt-Winters", "SHAP", "TF-IDF", "spaCy"]),
    ("Tools", "T", "teal", ["Pandas", "NumPy", "MySQL", "BigQuery", "GCP", "Git", "GitHub", "Jupyter"]),
    ("Development", "D", "pink", ["Flask", "HTML", "CSS", "JavaScript", "APIs", "Android"]),
]
INTERCHANGE = [(0, 1, 1), (1, 2, 5)]  # (upper row, lower row, column)


def skills(theme):
    t = T[theme]
    X0, DX, Y0, DY = 238, 88, 64, 66
    H = Y0 + DY * 5 + 66
    b = ""
    ys = [Y0 + DY * r for r in range(len(SKILLS))]
    skip = {(lo, col) for _, lo, col in INTERCHANGE}
    for r, (name, letter, col, items) in enumerate(SKILLS):
        y = ys[r]
        x_end = X0 + DX * (len(items) - 1)
        b += (f'<path class="ln" pathLength="1" style="animation-delay:{r*.12:.2f}s" d="M206 {y}H{x_end}" stroke="{t[col]}" '
              f'stroke-width="8" stroke-linecap="butt" fill="none"/>')
        b += f'<circle cx="34" cy="{y}" r="17" fill="{t[col]}"/>' + txt(34, y + 6, letter, 17, 800, t["panel"] if theme == "dark" else "#FFFFFF", "middle")
        b += txt(62, y + 5.5, name, 15.5, 700, t["ink"])
        for c_i, item in enumerate(items):
            x = X0 + DX * c_i
            if (r, c_i) not in skip:
                b += f'<circle cx="{x}" cy="{y}" r="8.5" fill="{t["sf"]}" stroke="{t["ss"]}" stroke-width="3.2"/>'
            if (r, c_i) not in skip:
                b += txt(x, y - 18, item, 13, 500, t["ink"], "middle")
    for up, lo, c_i in INTERCHANGE:
        x = X0 + DX * c_i
        b += (f'<rect x="{x-10}" y="{ys[up]-10}" width="20" height="{ys[lo]-ys[up]+20}" rx="10" fill="{t["sf"]}" '
              f'stroke="{t["ss"]}" stroke-width="3.2"/>')
    b += txt(34, H - 16, "Where two lines meet, one skill serves both.", 13, 400, t["mut"])
    return wrap(W, H, "Skills as a metro map",
                "Six coloured lines for Languages, Analysis, Visualisation, ML and NLP, Tools and Development. SQL joins Languages and Analysis, and Excel joins Analysis and Visualisation.", b)


# ---------------------------------------------------------------- HOW I WORK (several routes, shared checkpoints)
ROUTES = [  # colour, tool, method
    ("red", "SQL", "Window functions"),
    ("teal", "pandas", "Holt-Winters"),
    ("violet", "TF-IDF", "Random Forest"),
    ("blue", "Excel", "Pivot tables"),
]
CHECKS = [  # x, title, subtitle
    (70, "The question", "picks the route"),
    (330, "Check the data", "before trusting it"),
    (590, "Compare options", "before concluding"),
]


def routes(theme):
    t = T[theme]
    H = 362
    ys = [120 + 58 * i for i in range(4)]
    b = ""
    for i, (c, tool, method) in enumerate(ROUTES):
        y = ys[i]
        b += (f'<path class="ln" pathLength="1" style="animation-delay:{i*.15:.2f}s" d="M70 {y}H800" stroke="{t[c]}" '
              f'stroke-width="9" fill="none"/>')
        for x, lab in ((200, tool), (460, method)):
            b += f'<circle class="pop" style="animation-delay:{1+i*.1:.2f}s" cx="{x}" cy="{y}" r="9" fill="{t["sf"]}" stroke="{t["ss"]}" stroke-width="3.5"/>'
            b += txt(x, y - 19, lab, 13, 500, t["ink"], "middle")
    top, bot = ys[0] - 22, ys[-1] + 22
    for x, title, sub in CHECKS:
        b += f'<rect class="pop" style="animation-delay:1.3s" x="{x-11}" y="{top}" width="22" height="{bot-top}" rx="11" fill="{t["sf"]}" stroke="{t["ss"]}" stroke-width="3.5"/>'
        b += txt(x, 44, title, 16, 800, t["ink"], "middle") + txt(x, 63, sub, 13, 400, t["mut"], "middle")
    b += f'<rect class="pop" style="animation-delay:1.5s" x="793" y="{top}" width="14" height="{bot-top}" rx="7" fill="{t["ink"]}"/>'
    b += txt(800, 44, "Something usable", 16, 800, t["ink"], "middle") + txt(800, 63, "not just a notebook", 13, 400, t["mut"], "middle")
    b += txt(24, H - 14, "Different questions, different routes. The checkpoints stay.", 13, 400, t["mut"])
    return wrap(W, H, "Several routes, shared checkpoints",
                "Four coloured routes, SQL, pandas, TF-IDF and Excel, each with its own methods. All of them pass through the same checkpoints: the question, checking the data, comparing options, and ending with something usable.", b)


# ---------------------------------------------------------------- JOURNEY
STOPS = [  # title, org, date, kind
    ("BCA (Hons.) begins", "Chinmaya Vishwa Vidyapeeth", "2024", "edu"),
    ("Introduction to Python", "IBM Career Education", "Jan 2025", "cert"),
    ("Remote Sensing Analytics", "ISRO, IIRS Dehradun", "Jun 2025", "cert"),
    ("AI Intern", "AICTE, Edunet, IBM", "Jun to Jul 2025", "job"),
    ("Data Analysis with LLMs", "VOIS virtual intern", "Sep to Oct 2025", "job"),
    ("AI and ML Intern", "IICT", "Jun to Jul 2026", "job"),
    ("BCA (Hons.) complete", "Chinmaya Vishwa Vidyapeeth", "Expected 2028", "edu"),
]
KIND = {"edu": ("blue", "Education"), "cert": ("amber", "Certification"), "job": ("teal", "Internship")}


def journey(theme):
    t = T[theme]
    H, Y = 296, 142
    xs = [90 + i * (700 / 6) for i in range(7)]
    b = (f'<path class="ln" pathLength="1" d="M{xs[0]:.1f} {Y}H{xs[5]:.1f}" stroke="{t["blue"]}" stroke-width="8" fill="none"/>'
         f'<line x1="{xs[5]:.1f}" y1="{Y}" x2="{xs[6]:.1f}" y2="{Y}" stroke="{t["blue"]}" stroke-width="8" stroke-dasharray="3 11" stroke-linecap="round"/>')
    for i, ((title, org, date, kind), x) in enumerate(zip(STOPS, xs)):
        col = t[KIND[kind][0]]
        up = i % 2 == 0
        wmax = max(len(title) * 8, len(org) * 6.8)
        anchor = "middle"
        tx = x
        if x - wmax / 2 < 10:
            anchor, tx = "start", 24
        elif x + wmax / 2 > W - 10:
            anchor, tx = "end", W - 24
        if up:
            b += f'<line x1="{x:.1f}" y1="{Y-14}" x2="{x:.1f}" y2="{Y-34}" stroke="{col}" stroke-width="2.5"/>'
            ty = Y - 98
        else:
            b += f'<line x1="{x:.1f}" y1="{Y+14}" x2="{x:.1f}" y2="{Y+34}" stroke="{col}" stroke-width="2.5"/>'
            ty = Y + 56
        b += txt(tx, ty, title, 14.5, 700, t["ink"], anchor) + txt(tx, ty + 19, org, 12.5, 400, t["mut"], anchor) + txt(tx, ty + 37, date, 12.5, 600, col, anchor)
        b += f'<circle class="pop" style="animation-delay:{.5+i*.18:.2f}s" cx="{x:.1f}" cy="{Y}" r="11" fill="{t["sf"]}" stroke="{col}" stroke-width="5"/>'
    lx = 30
    for k, (c, name) in KIND.items():
        b += f'<circle cx="{lx}" cy="{H-22}" r="6" fill="{t[c]}"/>' + txt(lx + 14, H - 17.5, name, 12.5, 400, t["mut"])
        lx += 32 + len(name) * 7
    b += txt(lx + 10, H - 17.5, "Dotted line: expected", 12.5, 400, t["mut"])
    return wrap(W, H, "Education, certifications and internships as a route",
                "A route from starting the BCA in 2024 through certifications and three internships to the expected completion in 2028.", b)


# ---------------------------------------------------------------- CONTACT BANNER + REPOS BUTTON
def banner():
    B = BOARD
    H = 164
    cols = [B["violet"], B["blue"], B["teal"], B["amber"], B["red"]]
    b = f'<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="26"/></clipPath></defs><rect width="{W}" height="{H}" rx="26" fill="{B["bg"]}"/>'
    b += '<g clip-path="url(#c)">'
    for i, c in enumerate(cols):
        y = 62 + i * 10
        b += f'<line x1="0" y1="{y}" x2="64" y2="{y}" stroke="{c}" stroke-width="7"/>'
    b += '</g>'
    b += f'<rect x="64" y="42" width="12" height="70" rx="6" fill="{B["ink"]}"/>'
    b += txt(104, 82, "Let’s turn messy data into", 34, 800, B["ink"]) + txt(104, 122, "clear decisions.", 34, 800, B["amber"])
    b += txt(104, 148, "Say hello, share a messy dataset, or ask about any project.", 15, 400, B["mut"])
    return wrap(W, H, "Let’s turn messy data into clear decisions.", "Closing banner: five lines end at a terminus bar beside the sentence.", b, "")


def repos_button():
    B = BOARD
    cols = [B["violet"], B["blue"], B["teal"], B["amber"], B["red"]]
    b = f'<rect x="1.5" y="1.5" width="327" height="57" rx="28.5" fill="{B["bg"]}" stroke="{B["edge"]}" stroke-width="1.5"/>'
    for i, c in enumerate(cols):
        b += f'<line x1="26" y1="{19+i*5.5:.1f}" x2="66" y2="{19+i*5.5:.1f}" stroke="{c}" stroke-width="3.2" stroke-linecap="round"/>'
    b += f'<rect x="66" y="14" width="9" height="32" rx="4.5" fill="{B["ink"]}"/>'
    b += txt(90, 36.5, "View all repositories", 17, 800, B["ink"])
    b += f'<path d="M290 30h16m-6-7l7 7-7 7" stroke="{B["amber"]}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return wrap(330, 60, "View all repositories", "Button that opens the full list of repositories.", b, "")


# ---------------------------------------------------------------- TICKETS (single theme, light paper)
PAPER, INK, MUT, EDGE = "#F4F8FF", "#10244A", "#53648A", "#C3D1EA"
RED, BLUE, AMB, TEAL, VIO = "#E0393E", "#2D6BEA", "#F0A100", "#0E9F88", "#7C4DD6"


def shadow(path_d):
    return f'<path d="{path_d}" transform="translate(2 4)" fill="#0B1630" opacity=".16"/>'


def ticket_email():
    b = ('<defs><pattern id="air" width="16" height="16" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
         f'<rect width="8" height="16" fill="{RED}"/><rect x="8" width="8" height="16" fill="{BLUE}"/></pattern>'
         '<path id="arc" d="M182 60A18 18 0 0 1 218 60"/></defs>')
    b += '<g transform="rotate(-1.6 150 70)">'
    b += '<rect x="10" y="14" width="284" height="120" rx="8" fill="#0B1630" opacity=".16"/>'
    b += f'<rect x="8" y="10" width="284" height="120" rx="8" fill="url(#air)"/>'
    b += f'<rect x="15" y="17" width="270" height="106" rx="3" fill="{PAPER}"/>'
    b += txt(30, 46, "Write to me", 21, 800, INK) + txt(30, 63, "by air mail", 11.5, 400, RED, extra='font-style="italic"')
    for k in range(4):
        y = 40 + k * 9
        b += f'<path d="M132 {y}q8 -5 16 0t16 0t16 0t16 0t16 0t16 0t16 0" stroke="{INK}" stroke-opacity=".32" stroke-width="1.6" fill="none"/>'
    b += f'<circle cx="200" cy="60" r="25" fill="{PAPER}" fill-opacity=".85" stroke="{INK}" stroke-opacity=".55" stroke-width="2"/>'
    b += (f'<text font-family="{FONT}" font-size="7.6" font-weight="700" fill="{INK}" fill-opacity=".7" letter-spacing=".9">'
          '<textPath href="#arc" startOffset="50%" text-anchor="middle">THRISSUR</textPath></text>')
    b += txt(200, 66, "KL", 13, 800, INK, "middle", 'fill-opacity=".7"')
    b += f'<rect x="238" y="24" width="38" height="46" fill="{VIO}"/><rect x="238" y="24" width="38" height="46" fill="none" stroke="{PAPER}" stroke-width="3.5" stroke-dasharray="3 3"/>'
    b += f'<path d="M244 58l8-10 7 5 11-14" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    b += txt(257, 66, "DATA", 7.5, 800, "#fff", "middle", 'letter-spacing=".8"')
    b += txt(30, 89, "Parvathy M", 17, 800, INK) + txt(30, 105, "parvathym155@gmail.com", 13.5, 600, BLUE) + txt(30, 118, "Thrissur, Kerala, India", 11.5, 400, MUT)
    b += '</g>'
    return wrap(300, 140, "Email Parvathy", "An addressed airmail envelope with a stamp and a Thrissur postmark. Opens an email to parvathym155@gmail.com.", b, "")


def ticket_pass():
    b = '<g transform="rotate(1.4 150 70)">'
    card = "M8 22Q8 10 20 10H280Q292 10 292 22V118Q292 130 280 130H20Q8 130 8 118Z"
    b += shadow(card)
    b += f'<rect x="136" y="-6" width="28" height="30" fill="#1D4FB8"/>'
    b += f'<path d="{card}" fill="{PAPER}"/><path d="M8 22Q8 10 20 10H280Q292 10 292 22V44H8Z" fill="{BLUE}"/>'
    b += f'<rect x="128" y="16" width="44" height="9" rx="4.5" fill="{PAPER}" stroke="#1D4FB8" stroke-width="1.5"/>'
    b += txt(24, 37, "Let’s connect", 13, 800, "#fff") + txt(276, 37, "LinkedIn", 13, 600, "#fff", "end", 'fill-opacity=".9"')
    b += f'<circle cx="62" cy="87" r="30" fill="{INK}"/><circle cx="62" cy="87" r="30" fill="none" stroke="{AMB}" stroke-width="3" stroke-dasharray="2 5"/>'
    b += txt(62, 96, "PM", 25, 800, "#fff", "middle", 'letter-spacing="-.5"')
    b += txt(108, 78, "Parvathy M", 21, 800, INK) + txt(108, 97, "Aspiring Data Analyst", 13, 400, MUT)
    b += f'<rect x="108" y="105" width="150" height="19" rx="9.5" fill="{BLUE}" fill-opacity=".12"/>' + txt(118, 118.5, "in/parvathym155", 13, 800, BLUE)
    b += '</g>'
    return wrap(300, 140, "Connect on LinkedIn", "A lanyard visitor pass for Parvathy M that opens the LinkedIn profile in/parvathym155.", b, "")


def ticket_portfolio():
    rnd = random.Random(7)
    d = ("M8 18Q8 10 16 10H205a9 9 0 0 0 18 0H284Q292 10 292 18V122Q292 130 284 130H223a9 9 0 0 0 -18 0H16Q8 130 8 122Z")
    b = f'<defs><clipPath id="tk"><path d="{d}"/></clipPath></defs><g transform="rotate(-1 150 70)">' + shadow(d)
    b += f'<path d="{d}" fill="{PAPER}"/><rect x="8" y="10" width="14" height="120" fill="{AMB}" clip-path="url(#tk)"/>'
    b += f'<line x1="214" y1="24" x2="214" y2="116" stroke="{INK}" stroke-opacity=".4" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round"/>'
    b += txt(38, 52, "Portfolio", 28, 800, INK) + txt(38, 73, "Browse every project", 13.5, 400, MUT)
    b += txt(38, 100, "FROM", 9, 700, MUT, extra='letter-spacing="1.2"') + txt(38, 116, "Raw data", 14, 800, INK)
    b += f'<path d="M104 111h26m-5 -5l5 5l-5 5" stroke="{TEAL}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    b += txt(142, 100, "TO", 9, 700, MUT, extra='letter-spacing="1.2"') + txt(142, 116, "Insight", 14, 800, INK)
    b += txt(253, 30, "ADMIT ONE", 8.5, 800, MUT, "middle", 'letter-spacing="1.4"')
    x = 229
    for i in range(14):
        wd = rnd.choice([2, 2, 3, 4]); h = 16 + i * 2.2 + rnd.randint(0, 9)
        b += f'<rect x="{x}" y="{112-h:.1f}" width="{wd}" height="{h:.1f}" fill="{INK}"/>'
        x += wd + 2
    b += '</g>'
    return wrap(300, 140, "Open the portfolio", "A perforated admit-one ticket from Raw data to Insight with a barcode drawn as a rising bar chart.", b, "")


# ---------------------------------------------------------------- build
if __name__ == "__main__":
    for th in T:
        write(f"hero-{th}", hero(th))
        write(f"divider-{th}", divider(th))
        write(f"skills-{th}", skills(th))
        write(f"routes-{th}", routes(th))
        for i, (slug, *_r) in enumerate(NAV):
            write(f"nav-{slug}-{th}", nav(th, i))
    for slug, letter, col, title, sub, route, big, cap, _url in PROJECTS:
        write(slug, board_row(letter, col, title, sub, route, big, cap))
    write("banner", banner())
    write("btn-repos", repos_button())
    write("ticket-email", ticket_email())
    write("ticket-linkedin", ticket_pass())
    write("ticket-portfolio", ticket_portfolio())
    print("wrote", len(os.listdir("assets")), "files to assets/")
