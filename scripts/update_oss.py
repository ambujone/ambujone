#!/usr/bin/env python3
"""Regenerate the open-source section of README.md from GitHub.

Lists the profile owner's merged pull requests in repositories they do not own,
grouped by project, and links to the open ones. A PR counts as merged only when
someone other than the profile owner merged it.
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
    projects = {}
    for pr in merged:
        projects.setdefault(repo_of(pr), []).append(pr)
    order = sorted(projects, key=lambda r: (-len(projects[r]), r.lower()))

    today = datetime.date.today().isoformat()
    lines = [
        f"{len(merged)} pull requests merged by maintainers in {len(projects)} projects "
        f"<sub>(updated {today})</sub>",
    ]
    for r in order:
        lines += ["", f"**[{r}](https://github.com/{r})**", ""]
        for pr in projects[r]:
            lines.append(f"- [{pr['title']}]({pr['html_url']})")
    open_url = "https://github.com/search?q=" + urllib.parse.quote(
        f"author:{USER} is:pr is:open -user:{USER}"
    ) + "&type=pullrequests"
    lines += ["", f"Pull requests still in review are [listed on GitHub]({open_url})."]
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
