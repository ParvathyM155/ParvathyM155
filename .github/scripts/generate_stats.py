"""Builds the GitHub activity card (assets/stats-dark.svg and assets/stats-light.svg)
from the public GitHub API, in the same metro-map style as the rest of the profile.
No extra packages needed.

Usage: python generate_stats.py <github-username> [--offline]
"""
import json, os, sys, urllib.request
from collections import Counter
from datetime import datetime
from xml.sax.saxutils import escape

THEMES = {
    "dark":  dict(ink="#EAF0FF", mut="#9FB0D6", sf="#0D1117", ss="#EAF0FF", seg=["#4C8DFF", "#FF5A5F", "#19C3A6", "#FFB020", "#A26BFF"]),
    "light": dict(ink="#10244A", mut="#4F6086", sf="#FFFFFF", ss="#10244A", seg=["#2D6BEA", "#E0393E", "#0E9F88", "#E58A00", "#7C4DD6"]),
}
FONT = "'Helvetica Neue',Helvetica,Arial,'Segoe UI',Roboto,sans-serif"


def api(path):
    req = urllib.request.Request("https://api.github.com" + path, headers={"User-Agent": "profile-stats"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def collect(user):
    # public_repos is the same number GitHub shows on the profile, so the card always matches it
    count = api(f"/users/{user}")["public_repos"]
    repos = [r for r in api(f"/users/{user}/repos?per_page=100&sort=pushed") if not r["fork"]]
    langs = Counter(r["language"] or "Other" for r in repos)
    last_push = max((r["pushed_at"] for r in repos), default=None)
    return {"repos": count, "langs": langs.most_common(5), "last_push": last_push}


def text(x, y, s, size, wt, fill, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{wt}" '
            f'fill="{fill}" text-anchor="{anchor}">{escape(str(s))}</text>')


def render(data, t):
    W, H = 880, 160
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
         f'<title id="t">GitHub activity summary</title><desc id="d">{data["repos"]} public repositories and their main languages.</desc>',
         '<style>.seg{stroke-dasharray:1;animation:draw 1.2s cubic-bezier(.35,.7,.2,1) both}'
         '@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}'
         '@media (prefers-reduced-motion:reduce){.seg{animation:none}}</style>']
    o.append(text(4, 84, data["repos"], 84, 800, t["ink"]))
    num_w = 50 * len(str(data["repos"])) + 14
    o.append(text(num_w, 54, "public", 19, 700, t["ink"]))
    o.append(text(num_w, 78, "repositories", 19, 700, t["ink"]))
    if data.get("last_push"):
        dt = datetime.strptime(data["last_push"], "%Y-%m-%dT%H:%M:%SZ")
        sub = "Latest push " + dt.strftime("%d %b %Y").lstrip("0")
    else:
        sub = data.get("note", "")
    o.append(text(4, 120, sub, 14, 400, t["mut"]))
    langs = data.get("langs") or []
    x0, x1, y = 360, 860, 62
    if langs:
        total = sum(n for _, n in langs)
        o.append(text(x0, 34, "Main languages across my repositories", 14, 400, t["mut"]))
        x, lx = x0, x0
        for i, (name, n) in enumerate(langs):
            w = (x1 - x0) * n / total
            c = t["seg"][i % 5]
            o.append(f'<path class="seg" pathLength="1" style="animation-delay:{i*.15:.2f}s" d="M{x:.1f} {y}H{x+max(w-8,6):.1f}" '
                     f'stroke="{c}" stroke-width="10" fill="none"/>')
            o.append(f'<circle cx="{x+5:.1f}" cy="{y}" r="8" fill="{t["sf"]}" stroke="{t["ss"]}" stroke-width="3"/>')
            x += w
            o.append(f'<circle cx="{lx+6:.1f}" cy="{y+50}" r="6" fill="{c}"/>')
            o.append(text(lx + 18, y + 55, f"{name} {n}", 14, 600, t["ink"]))
            lx += 30 + len(f"{name} {n}") * 8
    else:
        o.append(f'<path d="M{x0} {y}H{x1}" stroke="{t["seg"][0]}" stroke-width="10" stroke-dasharray="3 14" stroke-linecap="round" fill="none"/>')
        o.append(text(x0, y + 44, "The language breakdown appears after the first automatic update.", 14, 400, t["mut"]))
    o.append("</svg>")
    return "\n".join(o)


if __name__ == "__main__":
    user = sys.argv[1]
    if "--offline" in sys.argv:
        data = {"repos": 17, "langs": [], "last_push": None, "note": "Updates automatically every few hours"}
    else:
        data = collect(user)
    os.makedirs("assets", exist_ok=True)
    for name, t in THEMES.items():
        with open(f"assets/stats-{name}.svg", "w", encoding="utf-8") as f:
            f.write(render(data, t))
    print("wrote assets/stats-dark.svg and assets/stats-light.svg", data)
