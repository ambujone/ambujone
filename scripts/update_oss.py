#!/usr/bin/env python3
"""Regenerate the open-source section of README.md from GitHub.

Lists public pull requests by the profile owner in repositories they do not own,
grouped by project: merged PRs and PRs still open. Closed, unmerged PRs are left out,
and a PR counts as merged only when someone other than the profile owner merged it.
Uses GITHUB_TOKEN when set (higher rate limit); works without it.
"""

import datetime
import json
import os
import re
import sys
import urllib.parse
import urllib.request

USER = "ambujone"
README = os.path.join(os.path.dirname(__file__), "..", "README.md")
START, END = "<!-- oss:start -->", "<!-- oss:end -->"
RECENT_PER_PROJECT = 3
# Organizations left out of the section for now.
EXCLUDED_ORGS = ("JuliaComputing",)


def search(query):
    items, page = [], 1
    while True:
        url = "https://api.github.com/search/issues?" + urllib.parse.urlencode(
            {"q": query, "per_page": 100, "page": page, "sort": "updated"}
        )
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
        token = os.environ.get("GITHUB_TOKEN")
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        with urllib.request.urlopen(req) as resp:
            batch = json.load(resp)["items"]
        items += batch
        if len(batch) < 100 or len(items) >= 1000:
            return items
        page += 1


def api(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req) as resp:
        return json.load(resp)


def merged_by_other(pr):
    merged_by = api(pr["pull_request"]["url"]).get("merged_by") or {}
    return merged_by.get("login") != USER


def repo_of(pr):
    return pr["repository_url"].removeprefix("https://api.github.com/repos/")


def render():
    base = f"author:{USER} is:pr is:public -user:{USER}"
    base += "".join(f" -org:{org}" for org in EXCLUDED_ORGS)
    merged = [pr for pr in search(base + " is:merged") if merged_by_other(pr)]
    open_ = search(base + " is:open")
    projects = {}
    for state, prs in (("merged", merged), ("open", open_)):
        for pr in prs:
            p = projects.setdefault(repo_of(pr), {"merged": [], "open": []})
            p[state].append(pr)
    order = sorted(projects, key=lambda r: (-len(projects[r]["merged"]), -len(projects[r]["open"]), r.lower()))

    def link(pr):
        title = pr["title"].replace("|", "\\|")
        return f"[{title}]({pr['html_url']})"

    today = datetime.date.today().isoformat()
    lines = [
        f"**{len(merged)} merged · {len(open_)} in review · {len(projects)} projects** "
        f"<sub>(updated {today})</sub>",
        "",
        "| Project | Merged | In review | Recent work |",
        "|---|:---:|:---:|---|",
    ]
    for r in order:
        p = projects[r]
        recent = (p["merged"] + p["open"])[:RECENT_PER_PROJECT]
        marks = [("✅ " if pr in p["merged"] else "🔍 ") + link(pr) for pr in recent]
        lines.append(
            f"| [{r}](https://github.com/{r}) | {len(p['merged'])} | {len(p['open'])} | "
            + "<br>".join(marks)
            + " |"
        )
    return "\n".join(lines)


def main():
    with open(README, encoding="utf-8") as f:
        text = f.read()
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if not pattern.search(text):
        sys.exit(f"README.md has no {START} ... {END} section")
    new = pattern.sub(lambda _: f"{START}\n{render()}\n{END}", text)
    if new != text:
        with open(README, "w", encoding="utf-8") as f:
            f.write(new)


if __name__ == "__main__":
    main()
