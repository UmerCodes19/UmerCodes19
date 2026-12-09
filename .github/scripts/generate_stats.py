#!/usr/bin/env python3
"""Generate theme-aware GitHub activity and language distribution SVGs."""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "UmerCodes19")
TOKEN = os.environ.get("GITHUB_TOKEN", "")

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
            }
          }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
            contributionLevel
          }
        }
      }
    }
  }
}
"""

THEMES = {
    "dark": {
        "bg_start": "#0D1117",
        "bg_end": "#131922",
        "border": "#30363D",
        "text_primary": "#F0F6FC",
        "text_secondary": "#9DA7B3",
        "text_muted": "#8B949E",
        "accent": "#6E8EFB",
        "levels": {
            "NONE": "#161B22",
            "FIRST_QUARTILE": "#25345E",
            "SECOND_QUARTILE": "#3B5399",
            "THIRD_QUARTILE": "#5270CC",
            "FOURTH_QUARTILE": "#6E8EFB",
        },
        "lang_palette": [
            "#6E8EFB",
            "#9BB1FC",
            "#4C69C4",
            "#8B949E",
            "#6E7681",
            "#484F58",
        ],
    },
    "light": {
        "bg_start": "#FFFFFF",
        "bg_end": "#F6F8FA",
        "border": "#D0D7DE",
        "text_primary": "#1F2328",
        "text_secondary": "#424A53",
        "text_muted": "#59636E",
        "accent": "#2B59C3",
        "levels": {
            "NONE": "#EBEDF0",
            "FIRST_QUARTILE": "#C6D5F5",
            "SECOND_QUARTILE": "#8EACED",
            "THIRD_QUARTILE": "#5681DF",
            "FOURTH_QUARTILE": "#2B59C3",
        },
        "lang_palette": [
            "#2B59C3",
            "#5681DF",
            "#1E3F8F",
            "#59636E",
            "#8C959F",
            "#AFB8C1",
        ],
    },
}


def fetch_github_data(username: str, token: str) -> dict:
    if not token:
        raise RuntimeError("GITHUB_TOKEN environment variable is required.")

    payload = json.dumps(
        {"query": GRAPHQL_QUERY, "variables": {"login": username}}
    ).encode("utf-8")

    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "UmerCodes19-Profile-Stats",
        },
        method="POST",
    )

    with urllib.request.urlopen(req, timeout=20) as resp:
        body = json.loads(resp.read().decode("utf-8"))

    if "errors" in body:
        raise RuntimeError(f"GraphQL error: {body['errors']}")

    return body["data"]["user"]


def compute_languages(repo_nodes: list[dict], limit: int = 6) -> list[tuple[str, float]]:
    totals: dict[str, int] = {}
    for repo in repo_nodes:
        for edge in repo.get("languages", {}).get("edges", []):
            name = edge["node"]["name"]
            size = edge["size"]
            totals[name] = totals.get(name, 0) + size

    grand_total = sum(totals.values())
    if grand_total == 0:
        return []

    sorted_langs = sorted(totals.items(), key=lambda x: x[1], reverse=True)
    top = sorted_langs[: limit - 1] if len(sorted_langs) > limit else sorted_langs
    other_bytes = sum(size for _, size in sorted_langs[len(top) :])

    result = [(name, (size / grand_total) * 100.0) for name, size in top]
    if other_bytes > 0:
        result.append(("Other", (other_bytes / grand_total) * 100.0))

    return result


def render_svg(user_data: dict, theme_name: str, updated_date: str) -> str:
    t = THEMES[theme_name]
    repos = user_data["repositories"]
    contrib = user_data["contributionsCollection"]
    cal = contrib["contributionCalendar"]

    repo_count = repos["totalCount"]
    total_contribs = cal["totalContributions"]
    total_commits = contrib["totalCommitContributions"]
    total_prs = contrib["totalPullRequestContributions"]

    weeks = cal["weeks"][-26:]  # Last 26 weeks (~6 months)
    languages = compute_languages(repos["nodes"], limit=6)

    # Build heatmap squares (26 cols x 7 rows)
    heatmap_rects: list[str] = []
    start_x, start_y = 28, 128
    cell, gap = 9, 3.5
    for col_idx, week in enumerate(weeks):
        for row_idx, day in enumerate(week["contributionDays"]):
            level = day.get("contributionLevel", "NONE")
            fill = t["levels"].get(level, t["levels"]["NONE"])
            x = start_x + col_idx * (cell + gap)
            y = start_y + row_idx * (cell + gap)
            heatmap_rects.append(
                f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="2" fill="{fill}" />'
            )

    # Build language bar & legend
    bar_x, bar_y, bar_w, bar_h = 436, 70, 336, 8
    lang_bar_rects: list[str] = []
    lang_legend: list[str] = []
    cursor_x = float(bar_x)
    palette = t["lang_palette"]

    for idx, (name, pct) in enumerate(languages):
        color = palette[idx % len(palette)]
        seg_w = max(2.0, (pct / 100.0) * bar_w)
        if idx == len(languages) - 1:
            seg_w = max(0.0, (bar_x + bar_w) - cursor_x)
        lang_bar_rects.append(
            f'<rect x="{cursor_x:.2f}" y="{bar_y}" width="{seg_w:.2f}" height="{bar_h}" fill="{color}" />'
        )
        cursor_x += seg_w

        col = idx % 2
        row = idx // 2
        lx = 436 + col * 174
        ly = 108 + row * 34
        safe_name = html.escape(name)
        lang_legend.append(
            f'<circle cx="{lx + 4}" cy="{ly}" r="4" fill="{color}" />'
            f'<text x="{lx + 14}" y="{ly + 4}" fill="{t["text_primary"]}" '
            f'font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Helvetica, Arial, sans-serif" '
            f'font-size="12" font-weight="500">{safe_name}</text>'
            f'<text x="{lx + 158}" y="{ly + 4}" text-anchor="end" fill="{t["text_muted"]}" '
            f'font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" '
            f'font-size="11">{pct:.1f}%</text>'
        )

    stats_items = [
        ("Contributions", str(total_contribs)),
        ("Commits", str(total_commits)),
        ("Pull Requests", str(total_prs)),
        ("Public Repos", str(repo_count)),
    ]
    stats_svg: list[str] = []
    for idx, (label, val) in enumerate(stats_items):
        sx = 28 + idx * 92
        stats_svg.append(
            f'<text x="{sx}" y="82" fill="{t["text_primary"]}" '
            f'font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Helvetica, Arial, sans-serif" '
            f'font-size="22" font-weight="700">{html.escape(val)}</text>'
            f'<text x="{sx}" y="100" fill="{t["text_muted"]}" '
            f'font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Helvetica, Arial, sans-serif" '
            f'font-size="11" font-weight="500">{html.escape(label)}</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 236" width="800" height="236" role="img" aria-label="GitHub Activity and Language Distribution for {html.escape(USERNAME)}">
  <defs>
    <linearGradient id="stats-bg-{theme_name}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg_start']}" />
      <stop offset="100%" stop-color="{t['bg_end']}" />
    </linearGradient>
    <clipPath id="lang-bar-clip-{theme_name}">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="4" />
    </clipPath>
  </defs>

  <rect x="0.5" y="0.5" width="799" height="235" rx="10" fill="url(#stats-bg-{theme_name})" stroke="{t['border']}" />

  <!-- Left Panel: GitHub Activity -->
  <text x="28" y="38" fill="{t['text_muted']}" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11" font-weight="600" letter-spacing="1.6">
    GITHUB ACTIVITY (12M)
  </text>
  {''.join(stats_svg)}
  {''.join(heatmap_rects)}

  <!-- Center Divider -->
  <line x1="406" y1="24" x2="406" y2="212" stroke="{t['border']}" stroke-width="1" />

  <!-- Right Panel: Language Distribution -->
  <text x="436" y="38" fill="{t['text_muted']}" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="11" font-weight="600" letter-spacing="1.6">
    LANGUAGE DISTRIBUTION
  </text>
  <g clip-path="url(#lang-bar-clip-{theme_name})">
    {''.join(lang_bar_rects)}
  </g>
  {''.join(lang_legend)}

  <text x="772" y="216" text-anchor="end" fill="{t['text_muted']}" font-family="ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace" font-size="10">
    Updated {html.escape(updated_date)} UTC
  </text>
</svg>
"""


def main() -> None:
    user_data = fetch_github_data(USERNAME, TOKEN)
    updated_date = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    assets_dir = Path("assets")
    assets_dir.mkdir(parents=True, exist_ok=True)

    for theme_name in ("dark", "light"):
        svg = render_svg(user_data, theme_name, updated_date)
        out_path = assets_dir / f"stats-{theme_name}.svg"
        out_path.write_text(svg, encoding="utf-8")
        print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
