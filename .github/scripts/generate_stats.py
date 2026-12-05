"""Builds assets/stats.svg from the public GitHub API (no extra packages needed).

Usage: python generate_stats.py <github-username> [--offline]
"""
import json, os, sys, urllib.request
from collections import Counter
from datetime import datetime
from xml.sax.saxutils import escape

INK, PAPER, GRID, GRAPHITE = "#18245C", "#F3F6F1", "#D5E0DA", "#5B6572"
SEGMENT_COLORS = ["#18245C", "#2F5DA8", "#2A9D8F", "#E9B72B", "#C2255C", "#7B8794"]
SERIF = "'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif"


def api(path):
    req = urllib.request.Request("https://api.github.com" + path, headers={"User-Agent": "profile-stats"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def collect(user):
    repos = [r for r in api(f"/users/{user}/repos?per_page=100&sort=pushed") if not r["fork"]]
    langs = Counter(r["language"] or "Other" for r in repos)
    last_push = max((r["pushed_at"] for r in repos), default=None)
    return {"repos": len(repos), "langs": langs.most_common(5), "last_push": last_push}


def render(data):
    W, H = 900, 190
    o = []
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="t d">')
    o.append(f'<title id="t">GitHub activity summary</title><desc id="d">{data["repos"]} public repositories and their main languages.</desc>')
    o.append(f'''<defs><pattern id="g" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="{GRID}" stroke-width="1"/></pattern></defs>
<style>
.seg{{transform-box:fill-box;transform-origin:left center;animation:grow 1.1s cubic-bezier(.2,.7,.2,1) both}}
@keyframes grow{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
@media (prefers-reduced-motion:reduce){{.seg{{animation:none}}}}
</style>''')
    o.append(f'<rect width="{W}" height="{H}" rx="14" fill="{PAPER}"/><rect width="{W}" height="{H}" rx="14" fill="url(#g)"/>')
    o.append(f'<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="13.5" fill="none" stroke="#C9D6CF" stroke-width="1.5"/>')
    o.append(f'<line x1="36" y1="0" x2="36" y2="{H}" stroke="#E8A6B8" stroke-width="1.5"/>')
    o.append(f'<text x="64" y="58" font-family="{SERIF}" font-size="34" font-weight="700" fill="{INK}">{data["repos"]} public repositories</text>')
    if data.get("last_push"):
        dt = datetime.strptime(data["last_push"], "%Y-%m-%dT%H:%M:%SZ")
        sub = "Most recent push on " + dt.strftime("%d %b %Y").lstrip("0")
    else:
        sub = data.get("note", "")
    o.append(f'<text x="64" y="88" font-family="{SERIF}" font-size="20" font-style="italic" fill="{GRAPHITE}">{escape(sub)}</text>')
    langs = data.get("langs") or []
    if langs:
        total = sum(n for _, n in langs)
        x0, x1, y = 64, 836, 112
        span, x, lx = x1 - x0, x0, x0
        for i, (name, n) in enumerate(langs):
            w = span * n / total
            c = SEGMENT_COLORS[i % 6]
            o.append(f'<rect class="seg" style="animation-delay:{i*0.12:.2f}s" x="{x:.1f}" y="{y}" width="{max(w-3,2):.1f}" height="16" rx="4" fill="{c}"/>')
            x += w
            label = f"{name} {n}"
            o.append(f'<rect x="{lx:.1f}" y="{y+30}" width="12" height="12" rx="3" fill="{c}"/>')
            o.append(f'<text x="{lx+19:.1f}" y="{y+41}" font-family="{SERIF}" font-size="18" fill="{INK}">{escape(name)} <tspan fill="{GRAPHITE}">{n}</tspan></text>')
            lx += 19 + len(label) * 8.6 + 26
    else:
        o.append(f'<text x="64" y="140" font-family="{SERIF}" font-size="18" fill="{GRAPHITE}">The language breakdown appears after the first daily update.</text>')
    o.append('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    user = sys.argv[1]
    if "--offline" in sys.argv:
        data = {"repos": 16, "langs": [], "last_push": None,
                "note": "SQL, machine learning, NLP, EDA and dashboards"}
    else:
        data = collect(user)
    os.makedirs("assets", exist_ok=True)
    with open("assets/stats.svg", "w", encoding="utf-8") as f:
        f.write(render(data))
    print("wrote assets/stats.svg", data)
