"""Builds the GitHub activity card (assets/stats-dark.svg and assets/stats-light.svg)
from the public GitHub API, in the same style as the rest of the profile.
No extra packages needed.

Usage: python generate_stats.py <github-username> [--offline]
"""
import json, os, sys, urllib.request
from collections import Counter
from datetime import datetime
from xml.sax.saxutils import escape

SERIF = "Georgia,'Times New Roman',serif"
SANS = "'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
THEMES = {
    "dark":  dict(ink="#F6F2FF", mut="#ABA5C9", panel="#FFFFFF", pop=".075", line="#FFFFFF", lop=".16", shadow="#000000", shop=".34",
                  seg=["#93A4FF", "#FF7B8C", "#4EDDB2", "#FFB46B", "#FF7CC0"]),
    "light": dict(ink="#1E1838", mut="#675F88", panel="#FFFFFF", pop=".80", line="#1E1838", lop=".10", shadow="#5A4B8A", shop=".22",
                  seg=["#4B5FE0", "#E5445A", "#0C9F78", "#E08418", "#D6368F"]),
}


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


def text(x, y, s, size, wt, fill, anchor="start", fam=SANS):
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{wt}" '
            f'fill="{fill}" text-anchor="{anchor}">{escape(str(s))}</text>')


def render(data, t):
    W, H = 880, 200
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
         f'<title id="t">GitHub activity summary</title><desc id="d">{data["repos"]} public repositories and their main languages.</desc>',
         f'<defs><filter id="s" x="-10%" y="-30%" width="120%" height="180%"><feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="{t["shadow"]}" flood-opacity="{t["shop"]}"/></filter></defs>',
         '<style>@keyframes g{from{transform:scaleX(0)}to{transform:scaleX(1)}}.b{transform-box:fill-box;transform-origin:left;animation:g 1.2s cubic-bezier(.3,.7,.2,1) both}'
         '@media (prefers-reduced-motion:reduce){.b{animation:none}}</style>',
         f'<rect x="12" y="12" width="{W-24}" height="{H-34}" rx="26" fill="{t["panel"]}" fill-opacity="{t["pop"]}" filter="url(#s)"/>',
         f'<rect x="12.5" y="12.5" width="{W-25}" height="{H-35}" rx="25.5" fill="none" stroke="{t["line"]}" stroke-opacity="{t["lop"]}"/>']
    o.append(text(46, 106, data["repos"], 70, 700, t["ink"], fam=SERIF))
    nx = 46 + 40 * len(str(data["repos"])) + 18
    o.append(text(nx, 74, "public", 18, 700, t["ink"], fam=SERIF))
    o.append(text(nx, 98, "repositories", 18, 700, t["ink"], fam=SERIF))
    if data.get("last_push"):
        dt = datetime.strptime(data["last_push"], "%Y-%m-%dT%H:%M:%SZ")
        sub = "Latest push " + dt.strftime("%d %b %Y").lstrip("0")
    else:
        sub = data.get("note", "")
    o.append(text(48, 136, sub, 13, 400, t["mut"]))
    langs = data.get("langs") or []
    x0, x1, y = 380, 836, 62
    o.append(text(x0, 46, "Main languages across my repositories", 13, 600, t["mut"]))
    if langs:
        total = sum(n for _, n in langs)
        x, lx, ly = x0, x0, y + 40
        for i, (name, n) in enumerate(langs):
            w = max((x1 - x0) * n / total - 4, 8)
            c = t["seg"][i % 5]
            o.append(f'<rect class="b" style="animation-delay:{i*.12:.2f}s" x="{x:.1f}" y="{y}" width="{w:.1f}" height="14" rx="7" fill="{c}"/>')
            x += w + 4
            label = f"{name} {n}"
            cw = len(label) * 7.4 + 38
            if lx + cw > x1 + 10:
                lx, ly = x0, ly + 34
            o.append(f'<rect x="{lx}" y="{ly}" width="{cw:.0f}" height="26" rx="13" fill="{c}" fill-opacity=".16"/>'
                     f'<circle cx="{lx+14}" cy="{ly+13}" r="4.5" fill="{c}"/>')
            o.append(text(lx + 26, ly + 17.5, label, 12.5, 600, t["ink"]))
            lx += cw + 8
    else:
        o.append(f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="14" rx="7" fill="{t["seg"][0]}" fill-opacity=".25"/>')
        o.append(text(x0, y + 46, "The language breakdown appears after the first automatic update.", 13, 400, t["mut"]))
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
