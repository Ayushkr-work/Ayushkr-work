#!/usr/bin/env python3
"""Regenerate the Featured Projects section of README.md.

Manual control stays in data/featured-projects.json: you decide which
projects are featured and how they are described. With --fetch, the script
also tries the GitHub API for each linked repository's description/language
and appends a small "GitHub:" line when available. Any network/API failure
falls back silently to the JSON fields, so offline runs always work.

Usage:
    python3 scripts/update_featured_projects.py [--fetch] [--check]
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
DATA = ROOT / "data" / "featured-projects.json"
START = "<!-- FEATURED:START -->"
END = "<!-- FEATURED:END -->"


def fetch_repo(full_name: str) -> dict | None:
    req = urllib.request.Request(
        f"https://api.github.com/repos/{full_name}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "profile-readme-updater"},
    )
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception:
        return None


def render(projects: list[dict], fetch: bool) -> str:
    blocks: list[str] = []
    for project in projects:
        links = project.get("links", [])
        primary = links[0]["url"] if links else "#"
        lines = [f"### [{project['name']}]({primary})", "", project["description"], ""]
        stack = project.get("stack", [])
        if stack:
            lines.append("**Stack:** " + " · ".join(stack))
            lines.append("")
        if links:
            lines.append(" · ".join(f"[{link['label']}]({link['url']})" for link in links))
            lines.append("")
        if fetch:
            notes = []
            for link in links:
                repo = link.get("repo")
                if not repo:
                    continue
                info = fetch_repo(repo)
                if not info:
                    continue
                bits = []
                if info.get("language"):
                    bits.append(f"primary language {info['language']}")
                if info.get("description"):
                    bits.append(info["description"].strip())
                if bits:
                    notes.append(f"{link['label']}: " + " — ".join(bits))
            if notes:
                lines.append("<sub>GitHub: " + " | ".join(notes) + "</sub>")
                lines.append("")
        blocks.append("\n".join(lines).rstrip())
    return "\n\n".join(blocks)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fetch", action="store_true", help="Try the GitHub API for repo metadata (graceful offline fallback).")
    parser.add_argument("--check", action="store_true", help="Exit 1 if README would change; write nothing.")
    args = parser.parse_args()

    data = json.loads(DATA.read_text(encoding="utf-8"))
    projects = data.get("projects", [])
    if not projects:
        print("No featured projects in data/featured-projects.json", file=sys.stderr)
        return 1

    readme = README.read_text(encoding="utf-8")
    if START not in readme or END not in readme:
        print(f"Markers {START} / {END} not found in README.md", file=sys.stderr)
        return 1

    before, rest = readme.split(START, 1)
    _, after = rest.split(END, 1)
    section = render(projects, fetch=args.fetch)
    updated = f"{before}{START}\n\n{section}\n\n{END}{after}"

    if args.check:
        if updated != readme:
            print("README.md featured section is out of date.")
            return 1
        print("README.md featured section is up to date.")
        return 0

    if updated == readme:
        print("No change.")
    else:
        README.write_text(updated, encoding="utf-8")
        print(f"Updated featured section with {len(projects)} project(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
