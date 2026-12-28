#!/usr/bin/env python3
"""Draw the profile's GitHub cards as SVG files, in a dark and a light version.

Run by .github/workflows/profile-assets.yml. Needs only the standard library and
GITHUB_TOKEN, which GitHub Actions provides.

    python scripts/telemetry.py --user Dev-hari1433 --out assets/generated
"""

import argparse
import datetime as dt
import json
import os
import pathlib
import urllib.request
from html import escape

# Tokyo Night and Tokyo Night Day.
THEMES = {
    "dark": {
        "bg": "#1a1b26", "empty": "#24283b", "line": "#414868",
        "text": "#c0caf5", "muted": "#9aa5ce", "accent": "#7aa2f7",
        "levels": ["#24283b", "#3d59a1", "#5a7dd0", "#7aa2f7", "#7dcfff"],
        "series": ["#7aa2f7", "#bb9af7", "#7dcfff", "#3d59a1", "#9d7cd8", "#2ac3de"],
        "other": "#565f89",
        "sky": ["#12132a", "#3a2f63"], "orb": "#fbe9c0", "window": "#ffd98a", "star": "#dfe6ff",
    },
    "light": {
        "bg": "#e9eaf1", "empty": "#d5d6e2", "line": "#b7bbd2",
        "text": "#2f3a6b", "muted": "#565d85", "accent": "#2e7de9",
        "levels": ["#d5d6e2", "#a9c5f2", "#6ea6ee", "#2e7de9", "#1a56b0"],
        "series": ["#2e7de9", "#7847bd", "#007197", "#7aa7ec", "#a27fd6", "#4ba3bd"],
        "other": "#9197b8",
        "sky": ["#a5d4f7", "#eef4fb"], "orb": "#fff3c4", "window": "#fff6d6", "star": None,
    },
}

# Copies of other repositories, which would count the same code twice, and a
# project that was started from someone else's code.
SKIP_LANGUAGES_OF = {"Vault", "Utility-tools", "RAG-TechXfluence"}
# Markup and build files say little about what was built.
SKIP_LANGUAGES = {"HTML", "CSS", "SCSS", "Shell", "Dockerfile", "Batchfile", "PowerShell"}

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"

# Everything ends in its final state, so a viewer who asked for less motion sees the same card.
STYLE = """
.x{animation:x 1s cubic-bezier(.16,1,.3,1) backwards}@keyframes x{from{transform:scaleX(0)}}
.y{animation:y .9s cubic-bezier(.16,1,.3,1) backwards}@keyframes y{from{transform:scaleY(0)}}
.f{animation:f .7s ease-out backwards}@keyframes f{from{opacity:0}}
.d{animation:d 1.6s cubic-bezier(.16,1,.3,1) backwards}@keyframes d{from{transform:none}}
.t{animation:t 4s ease-in-out infinite}@keyframes t{50%{opacity:.35}}
@media(prefers-reduced-motion:reduce){*{animation:none!important}}
"""

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes { name languages(first: 20) { edges { size node { name } } } }
    }
  }
}
"""


def fetch(user, token):
    """Return ([(date, count)], {language: bytes}, number of public repositories)."""
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": user}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-telemetry"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        answer = json.load(response)
    if answer.get("errors") or not answer.get("data", {}).get("user"):
        raise SystemExit(f"GitHub did not return the profile: {answer.get('errors')}")

    data = answer["data"]["user"]
    weeks = data["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = sorted((d["date"], d["contributionCount"]) for w in weeks for d in w["contributionDays"])
    languages = {}
    for repo in data["repositories"]["nodes"]:
        if repo["name"] in SKIP_LANGUAGES_OF:
            continue
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            if name not in SKIP_LANGUAGES:
                languages[name] = languages.get(name, 0) + edge["size"]
    return days, languages, data["repositories"]["totalCount"]


def longest_streak(days):
    best = run = 0
    for _, count in days:
        run = run + 1 if count else 0
        best = max(best, run)
    return best


def text(x, y, content, color, size=14, weight=400, anchor="start"):
    return (f'<text x="{x:g}" y="{y:g}" fill="{color}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(content))}</text>')


def card(width, height, theme, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img" aria-label="{escape(label, quote=True)}" '
            f'font-family="{FONT}"><title>{escape(label)}</title><style>{STYLE}</style>'
            f'<rect width="{width}" height="{height}" rx="12" fill="{theme["bg"]}"/>'
            f'{"".join(body)}</svg>\n')


def counter(x, y, value, color, size, delay, name):
    """A number whose digits roll into place like an odometer."""
    advance, body = size * .62, []
    body.append(f'<clipPath id="{name}"><rect x="{x - 2}" y="{y - size:g}" width="190" height="{size * 1.2:g}"/></clipPath>'
                f'<g clip-path="url(#{name})">')
    left = x
    for i, char in enumerate(f"{value:,}"):
        if not char.isdigit():
            body.append(text(left, y, char, color, size, 800))
            left += advance * .5
            continue
        digit = int(char)
        column = "".join(text(left + advance / 2, y + k * size * 1.2, k, color, size, 800, "middle")
                         for k in range(digit + 1))
        body.append(f'<g class="d" style="transform:translateY({-digit * size * 1.2:g}px);'
                    f'animation-delay:{delay + i * .12:.2f}s">{column}</g>')
        left += advance
    return "".join(body) + "</g>"


def overview(days, repositories, theme):
    stats = [
        (sum(count for _, count in days), "contributions"),
        (sum(1 for _, count in days if count), "active days"),
        (longest_streak(days), "days in the longest streak"),
        (repositories, "public repositories"),
    ]
    body = [text(24, 36, "Last 12 months", theme["text"], 16, 600)]
    for i, (value, label) in enumerate(stats):
        x, y = 24 + i % 2 * 192, 92 + i // 2 * 72
        body.append(counter(x, y, value, theme["series"][[0, 1, 2, 5][i]], 40, .2 + i * .15, f"n{i}"))
        body.append(text(x, y + 22, label, theme["muted"], 13))
    label = "Last 12 months: " + ", ".join(f"{value:,} {name}" for value, name in stats)
    return card(415, 210, theme, label, body)


def language_card(languages, theme):
    total = sum(languages.values()) or 1
    ranked = sorted(languages.items(), key=lambda item: -item[1])
    shown = [(name, size, theme["series"][i]) for i, (name, size) in enumerate(ranked[:6])]
    rest = sum(size for _, size in ranked[6:])
    if rest / total >= 0.001:
        shown.append(("Other", rest, theme["other"]))

    body = [text(24, 36, "Languages, by size of code", theme["text"], 16, 600),
            '<clipPath id="bar"><rect x="24" y="54" width="367" height="18" rx="9"/></clipPath>',
            '<g clip-path="url(#bar)">']
    x = 24.0
    for name, size, color in shown:
        width = 367 * size / total
        body.append(f'<rect class="x" style="transform-origin:{x:.2f}px 0;animation-delay:{.2 + (x - 24) / 400:.2f}s" '
                    f'x="{x:.2f}" y="54" width="{width + 0.5:.2f}" height="18" fill="{color}"/>')
        x += width
    body.append("</g>")
    for i, (name, size, color) in enumerate(shown):
        x, y = 24 + i % 2 * 192, 104 + i // 2 * 27
        body.append(f'<g class="f" style="animation-delay:{.6 + i * .12:.2f}s">')
        body.append(f'<circle cx="{x + 5}" cy="{y - 5}" r="5" fill="{color}"/>')
        body.append(text(x + 18, y, name, theme["text"], 13, 500))
        body.append(text(x + 172, y, f"{100 * size / total:.1f}%", theme["muted"], 13, anchor="end"))
        body.append("</g>")
    label = "Languages by size of code: " + ", ".join(
        f"{name} {100 * size / total:.1f}%" for name, size, _ in shown)
    return card(415, 210, theme, label, body)


def level(count, peak):
    return 0 if not count else min(4, 1 + int(3.999 * (count - 1) / max(peak - 1, 1)))


def activity(days, theme):
    days = days[-90:]
    left, right, top, bottom = 24, 806, 62, 164
    peak = max(max(count for _, count in days), 1)
    step = (right - left) / len(days)
    body = [text(24, 36, "Contributions per day, last 90 days", theme["text"], 16, 600),
            text(right, 36, f"busiest day: {peak}", theme["muted"], 13, anchor="end")]
    for i, (date, count) in enumerate(days):
        height = max((bottom - top) * count / peak, 3)
        color = theme["levels"][level(count, peak)]
        body.append(f'<rect class="y" style="transform-origin:0 {bottom}px;animation-delay:{.1 + i * .012:.2f}s" x="{left + i * step:.2f}" y="{bottom - height:.2f}" '
                    f'width="{step - 2:.2f}" height="{height:.2f}" rx="1.5" fill="{color}"/>')
        if date.endswith("-01"):
            month = dt.date.fromisoformat(date).strftime("%B")
            body.append(text(left + i * step, bottom + 22, month, theme["muted"], 13))
    label = f"{sum(count for _, count in days)} contributions in the last 90 days, {peak} on the busiest day"
    return card(830, 204, theme, label, body)


def skyline(days, theme):
    """The year as a small city in isometric view: one plot per day, one building per active day."""
    first = dt.date.fromisoformat(days[0][0])
    offset = (first.weekday() + 1) % 7  # weeks start on Sunday
    peak = max(max(count for _, count in days), 1)
    dx, dy = 13.0, 4.4  # one week to the right
    ex, ey = -9.0, 6.2  # one weekday to the front
    plots = [(*divmod(i + offset, 7), count) for i, (_, count) in enumerate(days)]

    body = [f'<linearGradient id="sky" x2="0" y2="1"><stop stop-color="{theme["sky"][0]}"/>'
            f'<stop offset="1" stop-color="{theme["sky"][1]}"/></linearGradient>'
            '<rect width="830" height="400" rx="12" fill="url(#sky)"/>'
            f'<circle cx="700" cy="78" r="38" fill="{theme["orb"]}"/>']
    if theme["star"]:
        for i in range(60):  # fixed pseudo-random places, so an unchanged year gives an unchanged file
            cx, cy = (i * 379 + 53) % 810 + 10, (i * 167 + 31) % 190 + 8
            if cx < 420 and cy < 76:
                continue  # keep the heading clear
            body.append(f'<circle class="t" style="animation-delay:-{i % 9 * .45:.2f}s" cx="{cx}" '
                        f'cy="{cy}" r="{1 + i % 3 * .3:.1f}" fill="{theme["star"]}"/>')
    body.append(text(24, 40, "A year of contributions as a city", theme["text"], 20, 700))
    body.append(text(24, 62, "One plot per day. The busier the day, the taller the building.", theme["muted"], 13))

    def face(points, color, opacity=1):
        path = " ".join(f"{px:.1f},{py:.1f}" for px, py in points)
        return f'<polygon points="{path}" fill="{color}"' + (f' fill-opacity="{opacity}"/>' if opacity < 1 else "/>")

    for week, weekday, count in sorted(plots, key=lambda b: (b[0] + b[1], b[1])):
        height = 2 + 96 * (count / peak) ** .7 if count else 2
        x, y = 84 + week * dx + weekday * ex, 96 + week * dy + weekday * ey
        a, b = (x + dx * .86, y + dy * .86), (x + ex * .86, y + ey * .86)
        c = (a[0] + b[0] - x, a[1] + b[1] - y)
        color = theme["levels"][level(count, peak)]

        def up(point, by=height):
            return point[0], point[1] - by

        if count:
            body.append(f'<g class="y" style="transform-origin:0 {c[1]:.1f}px;animation-delay:{.2 + week * .025:.2f}s">')
        body.append(face([up((x, y)), up(a), a, c, b, up(b)], theme["bg"]))
        body.append(face([up((x, y)), up(a), up(c), up(b)], color))
        body.append(face([up(b), up(c), c, b], color, .75))
        body.append(face([up(a), up(c), c, a], color, .5))
        if count:
            for floor in range(int((height - 5) // 8)):
                if (floor * 5 + week * 3 + weekday) % 4 == 0:
                    continue  # nobody home
                base = 4 + floor * 8
                for start, end in ((b, c), (c, a)):
                    p, q = ((start[0] + (end[0] - start[0]) * k, start[1] + (end[1] - start[1]) * k) for k in (.28, .72))
                    body.append(face([up(p, base + 4), up(q, base + 4), up(q, base), up(p, base)], theme["window"]))
            body.append("</g>")
    label = f"{sum(count for _, count in days)} contributions in the last year, drawn as a city with one building per active day"
    return card(830, 400, theme, label, body)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--user", required=True)
    parser.add_argument("--out", type=pathlib.Path, required=True)
    args = parser.parse_args()

    days, languages, repositories = fetch(args.user, os.environ["GITHUB_TOKEN"])
    write_cards(args.out, days, languages, repositories)


def write_cards(out, days, languages, repositories):
    out.mkdir(parents=True, exist_ok=True)
    for name, theme in THEMES.items():
        (out / f"overview-{name}.svg").write_text(overview(days, repositories, theme))
        (out / f"languages-{name}.svg").write_text(language_card(languages, theme))
        (out / f"activity-{name}.svg").write_text(activity(days, theme))
        (out / f"skyline-{name}.svg").write_text(skyline(days, theme))


if __name__ == "__main__":
    main()
