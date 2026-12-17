#!/usr/bin/env python3
"""Regenerate the open-source section of README.md from GitHub.

Lists the projects where the profile owner has merged pull requests in repositories they do not own,
with a star badge and the number of fixes. A PR counts as merged only when
someone other than the profile owner merged it.
Uses GITHUB_TOKEN when set (higher rate limit); works without it.
"""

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
# Repos left out because the merged pull request is not a fix.
EXCLUDED_REPOS = ("jaywcjlove/awesome-mac",)
# Display name and a few words on what each project is. Unlisted repos use their full name.
PROJECTS = {
    "llvm/llvm-project": ("LLVM", "miscompiles and crashes in the optimizer"),
    "JuliaLang/julia": ("Julia", "the compiler and codegen"),
    "morluto/rea": ("REA", "reverse engineering for agents"),
    "NousResearch/hermes-agent": ("Hermes Agent", "Nous Research's agent"),
    "astral-sh/ruff": ("ty", "Astral's Python type checker"),
    "iree-org/iree": ("IREE", "compiler for machine learning models"),
    "ruvnet/ruflo": ("ruflo", "memory for AI agents"),
    "EnzymeAD/Enzyme.jl": ("Enzyme.jl", "automatic differentiation"),
    "JuliaSymbolics/SymbolicUtils.jl": ("SymbolicUtils.jl", "symbolic computing"),
    "SciML/NonlinearSolve.jl": ("NonlinearSolve.jl", "SciML solvers"),
    "JuliaBayes/Wren.jl": ("Wren.jl", "probabilistic programming"),
    "SciML/DataInterpolations.jl": ("DataInterpolations.jl", "SciML interpolation"),
}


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
    base += "".join(f" -repo:{repo}" for repo in EXCLUDED_REPOS)
    merged = [pr for pr in search(base + " is:merged") if merged_by_other(pr)]
    projects = {}
    for pr in merged:
        projects.setdefault(repo_of(pr), []).append(pr)
    stars = {r: api(f"https://api.github.com/repos/{r}").get("stargazers_count", 0) for r in projects}
    order = sorted(projects, key=lambda r: (-len(projects[r]), -stars[r], r.lower()))

    lines = []
    for r in order:
        name, what = PROJECTS.get(r, (r, ""))
        n = len(projects[r])
        badge = (
            f"[![stars](https://img.shields.io/github/stars/{r}?style=flat&color=gold&label=%E2%98%85)]"
            f"(https://github.com/{r})"
        )
        prs = f"[{n} fixes](https://github.com/{r}/pulls?q=is%3Apr+author%3A{USER}+is%3Amerged)"
        if n == 1:
            prs = f"[1 fix]({projects[r][0]['html_url']})"
        line = f"- **[{name}](https://github.com/{r})** {badge} {prs}"
        lines.append(line + (f": {what}" if what else ""))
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
