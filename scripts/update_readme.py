#!/usr/bin/env python3
"""Refresh the auto-generated blocks of the profile README.

Only text between matching marker pairs is replaced, for example

    <!-- AUTO-GENERATED:RECENT:START -->
    ...
    <!-- AUTO-GENERATED:RECENT:END -->

Everything outside the markers is written by hand and is never touched. If a
marker pair is missing or duplicated, the script stops without writing.

Data comes only from the public GitHub REST API. Standard library only.
Environment:
    GITHUB_TOKEN   optional; raises the API rate limit (the workflow passes it)
    PROFILE_USER   GitHub login, default "ahmetefeerz"
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USER = os.environ.get("PROFILE_USER", "ahmetefeerz")
API = "https://api.github.com"
README = Path(__file__).resolve().parent.parent / "README.md"

# Repositories that never appear in generated lists.
EXCLUDED_REPOS = {USER}  # the profile repository itself


def api(path: str, params: dict | None = None):
    url = f"{API}{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params)
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "profile-readme-updater",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as resp:
        return json.load(resp)


def parse_time(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def fmt_date(value: str) -> str:
    return parse_time(value).strftime("%Y-%m-%d")


def clean(text: str | None, limit: int = 110) -> str:
    text = " ".join((text or "").split()).replace("|", "\\|")
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def public_repos() -> list[dict]:
    repos = api(f"/users/{USER}/repos", {"per_page": 100, "sort": "pushed", "type": "owner"})
    return [r for r in repos if not r["fork"] and not r["archived"] and r["name"] not in EXCLUDED_REPOS]


def block_recent(repos: list[dict]) -> str:
    rows = ["| Repository | Last push | Language | Summary |", "|---|---|---|---|"]
    for r in repos[:5]:
        rows.append(
            f"| [{r['name']}]({r['html_url']}) | {fmt_date(r['pushed_at'])} | "
            f"{r['language'] or '—'} | {clean(r['description'], 90)} |"
        )
    return "\n".join(rows)


def block_releases(repos: list[dict]) -> str:
    releases = []
    for r in repos:
        for rel in api(f"/repos/{USER}/{r['name']}/releases", {"per_page": 5}):
            if rel["draft"] or not rel.get("published_at"):
                continue
            releases.append((rel["published_at"], r["name"], rel))
    releases.sort(key=lambda item: item[0], reverse=True)
    if not releases:
        return "_No published releases yet._"
    lines = []
    for published, name, rel in releases[:5]:
        tag = rel["tag_name"]
        kind = " (pre-release)" if rel["prerelease"] else ""
        lines.append(f"- **[{name} {tag}]({rel['html_url']})**{kind} · {fmt_date(published)}")
    return "\n".join(lines)


def block_commits(repos: list[dict]) -> str:
    """Latest commits authored by USER across the most recently pushed repos."""
    commits = []
    for r in repos[:4]:
        # Filter on the linked account here; the API's own author= filter
        # silently misses commits made with the noreply address.
        for c in api(f"/repos/{USER}/{r['name']}/commits", {"per_page": 10}):
            if (c.get("author") or {}).get("login") != USER:
                continue
            headline = c["commit"]["message"].splitlines()[0]
            commits.append((c["commit"]["author"]["date"], r["name"], headline, c["html_url"]))
    commits.sort(key=lambda item: item[0], reverse=True)
    # At most two per repository, so one busy project does not fill the list.
    per_repo: dict[str, int] = {}
    picked = []
    for item in commits:
        if per_repo.get(item[1], 0) < 2:
            per_repo[item[1]] = per_repo.get(item[1], 0) + 1
            picked.append(item)
    commits = picked
    if not commits:
        return "_No recent commits._"
    return "\n".join(
        f"- [{clean(headline, 80)}]({url}) in `{name}` · {fmt_date(date)}"
        for date, name, headline, url in commits[:6]
    )


def block_languages(repos: list[dict]) -> str:
    # Primary language per repository. Byte counts are not used because
    # vendored libraries (for example bundled JavaScript) would distort them.
    counts: dict[str, int] = {}
    for r in repos:
        counts[r["language"] or "Other"] = counts.get(r["language"] or "Other", 0) + 1
    parts = [f"{lang} ({n})" for lang, n in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))]
    return f"**{len(repos)}** public repositories · primary language: " + " · ".join(parts)


def replace_block(text: str, name: str, body: str) -> str:
    start, end = f"<!-- AUTO-GENERATED:{name}:START -->", f"<!-- AUTO-GENERATED:{name}:END -->"
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) > text.index(end):
        raise SystemExit(f"marker pair for {name} is missing or duplicated; README left unchanged")
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    return pattern.sub(lambda _: f"{start}\n{body}\n{end}", text, count=1)


def main() -> int:
    repos = public_repos()
    original = README.read_text(encoding="utf-8")
    updated = original
    blocks = {
        "RECENT": block_recent(repos),
        "RELEASES": block_releases(repos),
        "COMMITS": block_commits(repos),
        "LANGUAGES": block_languages(repos),
    }
    for name, body in blocks.items():
        updated = replace_block(updated, name, body)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    updated = replace_block(updated, "STAMP", f"<sub>Generated sections refreshed {stamp} by a scheduled GitHub Action.</sub>")

    # Ignore the date stamp when deciding whether anything really changed,
    # so the workflow does not commit just to bump the date.
    strip = lambda s: re.sub(r"refreshed \d{4}-\d{2}-\d{2}", "", s)
    if strip(updated) == strip(original):
        print("README content unchanged")
        return 0
    README.write_text(updated, encoding="utf-8", newline="\n")
    print("README updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
