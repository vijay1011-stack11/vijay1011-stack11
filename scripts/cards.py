"""The name, the stats strip and the project cards."""
from __future__ import annotations

import datetime as dt
import hashlib

from svg import MONO, SILK, SILK_BOLD, Canvas, Theme, font_face

CSS_STATS = """
.stat{animation:rise .5s ease-out both}
@keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}
"""
CSS_CARD = """
.pixel{animation:glimmer 3.2s ease-in-out infinite}
@keyframes glimmer{50%{filter:brightness(1.6)}}
"""


def name(theme: Theme) -> str:
    c = Canvas(900, 110)
    c.add(f'<text x="0" y="80" font-family="{SILK[0]}" font-size="80" fill="{theme.title}" textLength="900" '
          'lengthAdjust="spacingAndGlyphs">VIJAYABALAGUROO</text>')
    return c.svg("Vijayabalaguroo", font_face(SILK))


def best_streak(days: dict[str, int]) -> int:
    """Longest run of days in a row with at least one contribution."""
    best = run = 0
    previous = None
    for day in sorted(dt.date.fromisoformat(d) for d, n in days.items() if n):
        run = run + 1 if previous and day - previous == dt.timedelta(days=1) else 1
        best, previous = max(best, run), day
    return best


def stats(theme: Theme, commits: int, pull_requests: int, days: dict[str, int]) -> str:
    items = ((str(commits), "COMMITS", theme.blue), (str(pull_requests), "PULL REQS", theme.coral),
             (str(sum(1 for n in days.values() if n)), "ACTIVE DAYS", theme.green),
             (f"{best_streak(days)}D", "BEST STREAK", theme.yellow))
    c = Canvas(900, 96)
    c.rect(1, 1, 898, 94, theme.card, 12, f'stroke="{theme.line}"')
    for i, (value, label, colour) in enumerate(items):
        x = 28 + i * 215
        c.add(f'<g class="stat" style="animation-delay:{i * .15:.2f}s">')
        c.text(x, 56, value, 40, theme.ink, "start", SILK_BOLD[0])
        c.text(x, 80, label, 13, colour, "start", SILK[0], 'letter-spacing="1.5"')
        c.add("</g>")
    label = "My GitHub in the last year: " + ", ".join(f"{value} {what.lower()}" for value, what, _ in items)
    return c.svg(label, font_face(SILK, SILK_BOLD) + CSS_STATS)


def badge(c: Canvas, repo: str, colour: str, x0: int, y0: int, size: int = 78) -> None:
    """A symmetric 7x7 pixel pattern made from the repo's name, so it never changes."""
    digest = hashlib.sha256(repo.encode()).digest()
    cell = size / 7
    c.rect(x0, y0, size, size, colour, 8, 'opacity=".22"')
    lit = 0
    for row in range(7):
        for col in range(4):
            i = row * 4 + col
            if digest[i] <= 110:
                continue
            opacity = .55 + digest[(i + 7) % 32] / 255 * .45
            for mirrored in sorted({col, 6 - col}):
                c.rect(round(x0 + mirrored * cell + 1, 1), round(y0 + row * cell + 1, 1), round(cell - 2, 1), round(cell - 2, 1),
                       colour, 1.5, f'class="pixel" style="animation-delay:{lit % 9 * .35:.2f}s" opacity="{opacity:.2f}"')
                lit += 1


def project(theme: Theme, repo: str, lines: tuple[str, str], language: str, dot: str, colour: str) -> str:
    c = Canvas(440, 132)
    c.rect(1, 1, 438, 130, theme.card, 12, f'stroke="{theme.line}"')
    badge(c, repo, colour, 18, 26)
    c.text(114, 40, repo, 16, theme.ink, "start", MONO[0], 'font-weight="800"')
    for i, line in enumerate(lines):
        c.text(114, 62 + i * 17, line, 11.5, theme.muted, "start", MONO[0])
    c.add(f'<circle cx="119" cy="109" r="5" fill="{dot}"/>')
    c.text(131, 113, language, 12, theme.muted, "start", MONO[0])
    return c.svg(f"{repo}: {' '.join(lines)}", font_face(MONO) + CSS_CARD)
