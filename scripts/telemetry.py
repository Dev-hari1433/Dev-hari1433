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
    },
    "light": {
        "bg": "#e9eaf1", "empty": "#d5d6e2", "line": "#b7bbd2",
        "text": "#2f3a6b", "muted": "#565d85", "accent": "#2e7de9",
        "levels": ["#d5d6e2", "#a9c5f2", "#6ea6ee", "#2e7de9", "#1a56b0"],
        "series": ["#2e7de9", "#7847bd", "#007197", "#7aa7ec", "#a27fd6", "#4ba3bd"],
        "other": "#9197b8",
    },
}

# Copies of other repositories, which would count the same code twice, and a
# project that was started from someone else's code.
SKIP_LANGUAGES_OF = {"Vault", "Utility-tools", "RAG-TechXfluence"}
# Markup and build files say little about what was built.
SKIP_LANGUAGES = {"HTML", "CSS", "SCSS", "Shell", "Dockerfile", "Batchfile", "PowerShell"}

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"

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
            f'font-family="{FONT}"><title>{escape(label)}</title>'
            f'<rect width="{width}" height="{height}" rx="12" fill="{theme["bg"]}"/>'
            f'{"".join(body)}</svg>\n')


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
        body.append(text(x, y, f"{value:,}", theme["accent"], 32, 700))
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
            '<clipPath id="bar"><rect x="24" y="56" width="367" height="12" rx="6"/></clipPath>',
            '<g clip-path="url(#bar)">']
    x = 24.0
    for name, size, color in shown:
        width = 367 * size / total
        body.append(f'<rect x="{x:.2f}" y="56" width="{width + 0.5:.2f}" height="12" fill="{color}"/>')
        x += width
    body.append("</g>")
    for i, (name, size, color) in enumerate(shown):
        x, y = 24 + i % 2 * 192, 100 + i // 2 * 27
        body.append(f'<circle cx="{x + 5}" cy="{y - 5}" r="5" fill="{color}"/>')
        body.append(text(x + 18, y, name, theme["text"], 13, 500))
        body.append(text(x + 172, y, f"{100 * size / total:.1f}%", theme["muted"], 13, anchor="end"))
    label = "Languages by size of code: " + ", ".join(
        f"{name} {100 * size / total:.1f}%" for name, size, _ in shown)
    return card(415, 210, theme, label, body)


def activity(days, theme):
    days = days[-90:]
    left, right, top, bottom = 24, 806, 62, 164
    peak = max(max(count for _, count in days), 1)
    step = (right - left) / len(days)
    body = [text(24, 36, "Contributions per day, last 90 days", theme["text"], 16, 600),
            text(right, 36, f"busiest day: {peak}", theme["muted"], 13, anchor="end")]
    for i, (date, count) in enumerate(days):
        height = max((bottom - top) * count / peak, 3)
        color = theme["accent"] if count else theme["empty"]
        body.append(f'<rect x="{left + i * step:.2f}" y="{bottom - height:.2f}" '
                    f'width="{step - 2:.2f}" height="{height:.2f}" rx="1.5" fill="{color}"/>')
        if date.endswith("-01"):
            month = dt.date.fromisoformat(date).strftime("%B")
            body.append(text(left + i * step, bottom + 22, month, theme["muted"], 13))
    label = f"{sum(count for _, count in days)} contributions in the last 90 days, {peak} on the busiest day"
    return card(830, 204, theme, label, body)


def skyline(days, theme):
    """The year as blocks in isometric view: one block per day, one row per weekday."""
    first = dt.date.fromisoformat(days[0][0])
    offset = (first.weekday() + 1) % 7  # weeks start on Sunday
    peak = max(max(count for _, count in days), 1)
    dx, dy = 13.0, 4.4  # one week to the right
    ex, ey = -9.0, 6.2  # one weekday to the front
    blocks = []
    for i, (_, count) in enumerate(days):
        week, weekday = divmod(i + offset, 7)
        blocks.append((week, weekday, count))
    body = [text(24, 36, "The last year, one block per day", theme["text"], 16, 600)]
    for week, weekday, count in sorted(blocks, key=lambda b: (b[0] + b[1], b[1])):
        level = 0 if not count else min(4, 1 + int(3.999 * (count - 1) / max(peak - 1, 1)))
        height = 2 + 76 * count / peak
        x, y = 84 + week * dx + weekday * ex, 78 + week * dy + weekday * ey
        a, b = (x + dx * .86, y + dy * .86), (x + ex * .86, y + ey * .86)
        c = (a[0] + b[0] - x, a[1] + b[1] - y)
        color = theme["levels"][level]

        def face(points, opacity):
            path = " ".join(f"{px:.1f},{py:.1f}" for px, py in points)
            return f'<polygon points="{path}" fill="{color}" fill-opacity="{opacity}"/>'

        def up(point):
            return point[0], point[1] - height

        backing = " ".join(f"{px:.1f},{py:.1f}" for px, py in
                           [up((x, y)), up(a), a, c, b, up(b)])
        body.append(f'<polygon points="{backing}" fill="{theme["bg"]}"/>')
        body.append(face([up((x, y)), up(a), up(c), up(b)], 1))
        body.append(face([up(b), up(c), c, b], .75))
        body.append(face([up(a), up(c), c, a], .5))
    label = f"{sum(count for _, count in days)} contributions in the last year as an isometric chart"
    return card(830, 380, theme, label, body)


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
