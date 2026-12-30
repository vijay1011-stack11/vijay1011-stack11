"""Redraw every image in assets/.

    python scripts/build.py            use the saved numbers in data/github.json
    python scripts/build.py --fetch    read GitHub first (needs GITHUB_TOKEN)

Standard library only. Runs daily in .github/workflows/redraw.yml.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import board
import cards
import desk
import github_data
from svg import THEMES

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "github.json"
LOGIN = "vijay1011-stack11"
PROJECTS = {
    "card-edge": ("edge-skin-lesion-compression", ("MobileNetV2 on HAM10000, 3.3× smaller", "with no measurable accuracy loss"),
                  "Python", "#3572A5", "#f0715f"),
    "card-pharmdaily": ("pharmdaily", ("Free pharmacology study site for", "BDS & MBBS students · pharmdaily.in"),
                        "Astro", "#ff5a03", "#2cd2bf"),
}


def images(data: dict[str, Any]) -> dict[str, str]:
    """File name -> SVG, for every image in every theme."""
    out = {}
    for theme in THEMES:
        drawn = {
            "name": cards.name(theme),
            "desk": desk.draw(theme, data["latest"]),
            "stats": cards.stats(theme, data["commits"], data["pull_requests"], data["days"]),
            "board": board.draw(theme, data["days"]),
            **{file: cards.project(theme, *project) for file, project in PROJECTS.items()},
        }
        out |= {f"{file}-{theme.name}.svg": svg for file, svg in drawn.items()}
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Redraw the profile README images.")
    parser.add_argument("--fetch", action="store_true", help="read GitHub first and save the numbers")
    if parser.parse_args().fetch:
        data = github_data.fetch(LOGIN)
        DATA.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    data = json.loads(DATA.read_text(encoding="utf-8"))
    for file, svg in images(data).items():
        (ROOT / "assets" / file).write_text(svg, encoding="utf-8")
    print(f"drew {len(images(data))} images: {data['commits']} commits, {data['pull_requests']} pull requests, "
          f"latest \"{data['latest'][0]}\"")


if __name__ == "__main__":
    main()
