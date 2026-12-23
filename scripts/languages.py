"""Build a language chart from GitHub's public repository byte counts."""
import json
import math
import os
from collections import Counter
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen


def github(path):
    headers = {"Accept": "application/vnd.github+json"}
    if token := os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    with urlopen(Request("https://api.github.com" + path, headers=headers), timeout=30) as response:
        return json.load(response)


def languages():
    totals = Counter()
    page = 1
    while True:
        repos = github(f"/users/Erickx00/repos?per_page=100&page={page}")
        for repo in repos:
            if not repo["fork"] and not repo["private"]:
                totals.update(github(f"/repos/{repo['full_name']}/languages"))
        if len(repos) < 100:
            return totals
        page += 1


def chart(totals):
    if not totals or sum(totals.values()) <= 0:
        raise ValueError("No language data available")
    rows = sorted(totals.items(), key=lambda row: (-row[1], row[0]))
    if len(rows) > 6:
        rows = rows[:5] + [("Other / Outras", sum(n for _, n in rows[5:]))]
    colors = ["#85efd1", "#ffac80", "#b9a4ff", "#74baff", "#ffe081", "#f18bb1"]
    # Distribute remaining tenths by largest remainder so the labels add to 100%.
    units, rest = zip(*(divmod(n * 1000, sum(totals.values())) for _, n in rows))
    extra = sorted(range(len(rows)), key=rest.__getitem__, reverse=True)[:1000 - sum(units)]
    arcs, labels, description = [], [], []
    circumference = math.tau * 94
    offset = 0
    for i, (name, size) in enumerate(rows):
        name = escape(name)
        pct = (units[i] + (i in extra)) / 10
        length = size * circumference / sum(totals.values())
        value = f"{pct:.1f}%" if pct else "&lt;0.1%"
        description.append(f"{name} {value}")
        arcs.append(f'<circle r="94" stroke="{colors[i]}" '
                    f'stroke-dasharray="{length:.6f} {circumference:.6f}" stroke-dashoffset="{-offset:.6f}"/>')
        offset += length
        y = 152 + (i - (len(rows) - 1) / 2) * 39
        labels.append(f'<circle cx="310" cy="{y-7}" r="7" fill="{colors[i]}"/>'
                      f'<text x="330" y="{y}">{name}</text>'
                      f'<text x="638" y="{y}" text-anchor="end" fill="{colors[i]}">{value}</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 290" role="img">
<title>{", ".join(description)}</title>
<rect width="680" height="290" rx="20" fill="#0c1429"/>
<g transform="translate(145 145) rotate(-90)" fill="none" stroke-width="32">
{chr(10).join(arcs)}
</g>
<g font-family="Segoe UI,Arial,sans-serif" font-size="22" font-weight="600" fill="#f5f7ff">
<text x="145" y="143" text-anchor="middle" font-size="32">100%</text>
<text x="145" y="169" text-anchor="middle" font-size="17" fill="#bfcae2">BYTES</text>
{chr(10).join(labels)}
</g>
</svg>
"""


if __name__ == "__main__":
    Path("languages.svg").write_text(chart(languages()), encoding="utf-8")
