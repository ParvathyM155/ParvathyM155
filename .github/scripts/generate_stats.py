"""Builds the GitHub activity card (assets/stats.svg) from the public GitHub API,
in the same style as the rest of the profile. No extra packages needed.

Usage: python generate_stats.py <github-username> [--offline]
"""
import json, os, sys, urllib.request
from collections import Counter
from datetime import datetime
from xml.sax.saxutils import escape

INK, MUT, PAPER, RULE, FAINT = "#1B1F2A", "#5D6272", "#FBF8F1", "#D8CDB5", "#8E93A2"
SEG = ["#E4572E", "#0F766E", "#2F55B5", "#B7791F", "#7A3E9D"]
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,'Helvetica Neue',Arial,sans-serif"
SERIF = "Georgia,'Iowan Old Style','Palatino Linotype',Palatino,'Times New Roman',serif"


def api(path):
    req = urllib.request.Request("https://api.github.com" + path, headers={"User-Agent": "profile-stats"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def collect(user):
    count = api(f"/users/{user}")["public_repos"]  # same number GitHub shows on the profile
    repos = [r for r in api(f"/users/{user}/repos?per_page=100&sort=pushed") if not r["fork"]]
    langs = Counter(r["language"] or "Other" for r in repos)
    last_push = max((r["pushed_at"] for r in repos), default=None)
    return {"repos": count, "langs": langs.most_common(5), "last_push": last_push}


def text(x, y, s, size, wt, fill, anchor="start", font=FONT, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{wt}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{escape(str(s))}</text>')


def render(d):
    W, H = 1200, 200
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
         f'<title id="t">GitHub activity</title><desc id="d">{d["repos"]} public repositories and their main languages.</desc>',
         '<style>.b{transform-box:fill-box;transform-origin:left center;animation:g 7s ease-in-out infinite}'
         '@keyframes g{0%{transform:scaleX(0)}25%,88%{transform:scaleX(1)}100%{transform:scaleX(0)}}'
         '.n{animation:r .8s ease both}@keyframes r{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}'
         '@media (prefers-reduced-motion:reduce){.b,.n{animation:none}}</style>',
         f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="22" fill="{PAPER}" stroke="{RULE}"/>']
    o.append(text(48, 112, d["repos"], 80, 700, SEG[0], font=SERIF, extra='class="n"'))
    nx = 48 + 44 * len(str(d["repos"])) + 20
    o.append(text(nx, 80, "public", 20, 700, INK, font=SERIF))
    o.append(text(nx, 106, "repositories", 20, 700, INK, font=SERIF))
    if d.get("last_push"):
        dt = datetime.strptime(d["last_push"], "%Y-%m-%dT%H:%M:%SZ")
        sub = "Latest push " + dt.strftime("%d %b %Y").lstrip("0")
    else:
        sub = d.get("note", "")
    o.append(text(48, 158, sub, 14, 400, MUT, font=SERIF, extra='font-style="italic"'))
    o.append(f'<line x1="400" y1="36" x2="400" y2="164" stroke="{RULE}"/>')
    langs = d.get("langs") or []
    x0, x1, y = 440, 1152, 82
    if langs:
        o.append(text(x0, 54, "Main languages across my repositories", 14, 400, MUT, font=SERIF, extra='font-style="italic"'))
        total = sum(n for _, n in langs)
        x, lx = x0, x0
        for i, (name, n) in enumerate(langs):
            w = (x1 - x0) * n / total
            c = SEG[i % 5]
            o.append(f'<rect class="b" style="animation-delay:{i*.15:.2f}s" x="{x:.1f}" y="{y}" width="{max(w-4,6):.1f}" height="14" rx="4" fill="{c}"/>')
            x += w
            label = f"{name} {n}"
            o.append(f'<rect x="{lx:.1f}" y="{y+50}" width="12" height="12" rx="3" fill="{c}"/>')
            o.append(text(lx + 20, y + 61, label, 14, 600, INK))
            lx += 40 + len(label) * 8
    else:
        o.append(f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="14" rx="4" fill="#F3EEE2" stroke="{RULE}"/>')
        o.append(f'<rect class="b" x="{x0}" y="{y}" width="220" height="14" rx="4" fill="{SEG[0]}" fill-opacity=".5"/>')
        o.append(text(x0, y + 54, "The language breakdown appears after the first automatic update.", 14, 400, MUT, font=SERIF, extra='font-style="italic"'))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    user = sys.argv[1]
    if "--offline" in sys.argv:
        data = {"repos": 17, "langs": [], "last_push": None, "note": "Updates automatically every few hours"}
    else:
        data = collect(user)
    os.makedirs("assets", exist_ok=True)
    with open("assets/stats.svg", "w", encoding="utf-8") as f:
        f.write(render(data))
    print("wrote assets/stats.svg", data)
