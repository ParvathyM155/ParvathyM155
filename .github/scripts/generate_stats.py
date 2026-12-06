"""Builds transparent light and dark stats cards (assets/stats-dark.svg and assets/stats-light.svg)
from the public GitHub API. No extra packages needed.

Usage: python generate_stats.py <github-username> [--offline]
"""
import json, os, sys, urllib.request
from collections import Counter
from datetime import datetime
from xml.sax.saxutils import escape

THEMES = {
    "dark":  dict(fg="#E6EDF3", mut="#8B949E", faint="#30363D", seg=["#58A6FF", "#FF8A4C", "#3FB950", "#A371F7", "#8B949E"]),
    "light": dict(fg="#1F2328", mut="#59636E", faint="#D0D7DE", seg=["#0969DA", "#E8590C", "#1A7F37", "#8250DF", "#59636E"]),
}
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'Helvetica Neue',Arial,sans-serif"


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


def render(data, t):
    W, H = 640, 170
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">',
         f'<title id="t">GitHub activity summary</title><desc id="d">{data["repos"]} public repositories and their main languages.</desc>',
         '<style>.seg{transform-box:fill-box;transform-origin:left center;animation:grow 1.1s cubic-bezier(.2,.7,.2,1) both}'
         '@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}@media (prefers-reduced-motion:reduce){.seg{animation:none}}</style>']
    o.append(f'<text x="2" y="42" font-family="{SANS}" font-size="34" font-weight="700" letter-spacing="-.5" fill="{t["fg"]}">{data["repos"]} public repositories</text>')
    if data.get("last_push"):
        dt = datetime.strptime(data["last_push"], "%Y-%m-%dT%H:%M:%SZ")
        sub = "Most recent push on " + dt.strftime("%d %b %Y").lstrip("0")
    else:
        sub = data.get("note", "")
    o.append(f'<text x="2" y="70" font-family="{SANS}" font-size="18" fill="{t["mut"]}">{escape(sub)}</text>')
    langs = data.get("langs") or []
    if langs:
        total = sum(n for _, n in langs)
        x0, x1, y = 2, 636, 92
        x, lx = x0, x0
        for i, (name, n) in enumerate(langs):
            w = (x1 - x0) * n / total
            c = t["seg"][i % 5]
            o.append(f'<rect class="seg" style="animation-delay:{i*0.12:.2f}s" x="{x:.1f}" y="{y}" width="{max(w-3,2):.1f}" height="10" rx="5" fill="{c}"/>')
            x += w
            o.append(f'<circle cx="{lx+5:.1f}" cy="{y+34}" r="5" fill="{c}"/>')
            o.append(f'<text x="{lx+16:.1f}" y="{y+40}" font-family="{SANS}" font-size="16" fill="{t["fg"]}">{escape(name)} <tspan fill="{t["mut"]}">{n}</tspan></text>')
            lx += 16 + len(f"{name} {n}") * 8.4 + 22
    else:
        o.append(f'<text x="2" y="124" font-family="{SANS}" font-size="16" fill="{t["mut"]}">The language breakdown appears after the first automatic update.</text>')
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
