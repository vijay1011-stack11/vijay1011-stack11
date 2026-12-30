"""Read my public GitHub activity: contribution calendar, totals and latest commits."""
from __future__ import annotations

import json
import os
import urllib.request
from typing import Any

API = "https://api.github.com/graphql"
LATEST = 8

USER = """
query($login: String!) {
  user(login: $login) {
    id
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      contributionCalendar { weeks { contributionDays { date contributionCount } } }
    }
  }
}"""
COMMITS = """
query($login: String!, $author: ID!) {
  user(login: $login) {
    repositories(first: 10, privacy: PUBLIC, isFork: false, ownerAffiliations: OWNER,
                 orderBy: {field: PUSHED_AT, direction: DESC}) {
      nodes {
        defaultBranchRef { target { ... on Commit {
          history(first: 20, author: {id: $author}) { nodes { messageHeadline committedDate parents { totalCount } } }
        } } }
      }
    }
  }
}"""


def query(text: str, **variables: Any) -> dict[str, Any]:
    request = urllib.request.Request(
        API, data=json.dumps({"query": text, "variables": variables}).encode(),
        headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=30) as response:
        reply = json.load(response)
    if reply.get("errors"):
        raise RuntimeError(f"GitHub API: {reply['errors']}")
    return reply["data"]


def parse(user: dict[str, Any], repositories: list[dict[str, Any]]) -> dict[str, Any]:
    """Keep only what the images need. Merge commits are left off the monitor."""
    activity = user["contributionsCollection"]
    commits = [commit for repo in repositories if repo["defaultBranchRef"]
               for commit in repo["defaultBranchRef"]["target"]["history"]["nodes"]
               if commit["parents"]["totalCount"] < 2]
    commits.sort(key=lambda commit: commit["committedDate"], reverse=True)
    return {
        "commits": activity["totalCommitContributions"],
        "pull_requests": activity["totalPullRequestContributions"],
        "latest": [commit["messageHeadline"] for commit in commits[:LATEST]],
        "days": {day["date"]: day["contributionCount"]
                 for week in activity["contributionCalendar"]["weeks"] for day in week["contributionDays"]},
    }


def fetch(login: str) -> dict[str, Any]:
    user = query(USER, login=login)["user"]
    repositories = query(COMMITS, login=login, author=user["id"])["user"]["repositories"]["nodes"]
    data = parse(user, repositories)
    if not data["latest"] or not any(data["days"].values()):
        raise RuntimeError("GitHub returned no activity; keeping the images as they are")
    return data
