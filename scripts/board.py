"""The board scene: my contribution graph on a pinned paper, next to four posters of the FQCP paper."""
from __future__ import annotations

import datetime as dt

import posters
from svg import Canvas, Theme, font_face, light_the_room, room

WIDTH, HEIGHT, FLOOR = 960, 330, 300
WEEKS = 20
CELL_W, CELL_H = 14, 15
EMPTY, BEST = "#e6dfcf", "#f0715f"
BLUES = ("#a8bdf0", "#7b97e3", "#566fd6")

CSS = """
.day{animation:draw .5s both}
@keyframes draw{from{opacity:0;transform:translateY(-2px)}to{opacity:1;transform:none}}
.bag{animation:sway 5s ease-in-out infinite alternate}
@keyframes sway{from{transform:rotate(-2deg)}to{transform:rotate(2deg)}}
.corner{animation:flick 6s ease-in-out infinite}
@keyframes flick{0%,82%,100%{transform:none}90%{transform:translateY(-3px)}}
"""


# ---------------------------------------------------------------- pinboard
def day_colour(count: int, busiest: int) -> str:
    if count == 0:
        return EMPTY
    if count >= busiest * .6:
        return BEST
    return BLUES[min(2, count // 3)]


def graph(c: Canvas, days: dict[str, int], x0: int, y0: int) -> None:
    """The last WEEKS weeks, one column per week, Monday at the top."""
    counts = {dt.date.fromisoformat(d): n for d, n in days.items()}
    today = max(counts)
    first = today - dt.timedelta(days=today.weekday() + 7 * (WEEKS - 1))
    shown = [first + dt.timedelta(days=i) for i in range((today - first).days + 1)]
    busiest = max(counts.get(day, 0) for day in shown)
    for i, day in enumerate(shown):
        week, weekday = divmod(i, 7)
        c.rect(x0 + week * CELL_W, y0 + weekday * CELL_H, CELL_W - 3, CELL_H - 4, day_colour(counts.get(day, 0), busiest), 2,
               f'class="day" style="animation-delay:{i * .04:.2f}s"')


def pinboard(c: Canvas, days: dict[str, int]) -> None:
    x, y, w, h = 250, 34, 480, 244
    c.rect(x, y, w, h, "#b8bdc4", 6)
    c.rect(x + 8, y + 8, w - 16, h - 16, "#1f4f40", 3)
    px, py, pw, ph = x + 104, y + 30, WEEKS * CELL_W + 24, 7 * CELL_H + 64
    c.rect(px, py, pw, ph, "#f6f1e4", 2)
    c.rect(px + 12, py + 12, 110, 5, "#6d6d7a", 2)
    c.rect(px + 12, py + ph - 16, 150, 3, "#c4c4cc", 1)
    c.add(f'<circle cx="{px + pw // 2}" cy="{py}" r="6" fill="#d93a3a"/>'
          f'<polygon class="corner" points="{px + pw - 16},{py + ph} {px + pw},{py + ph} {px + pw},{py + ph - 16}" fill="#e2dccb"/>')
    graph(c, days, px + 12, py + 30)
    # lanyard with a blank badge
    c.rect(x + w - 34, y + 8, 4, 130, "#2f6fb5")
    c.rect(x + w - 24, y + 8, 4, 130, "#2f6fb5")
    c.rect(x + w - 44, y + 136, 34, 42, "#f2efe6", 3)
    c.rect(x + w - 39, y + 141, 24, 8, "#2f6fb5", 1)
    c.rect(x + w - 39, y + 154, 24, 3, "#c9c4b6", 1)


def bag(c: Canvas, x: float, y: float) -> None:
    """My canvas messenger bag, hanging by its strap. (x, y) is the hook."""
    canvas, fold, strap, leather = "#9d8b75", "#84735f", "#7c6c59", "#9a5226"
    c.add(f'<g class="bag" style="transform-origin:{x}px {y}px"><g transform="translate({x} {y})">'
          f'<path d="M-45 92Q-34 40 0 2Q34 40 47 92" stroke="{strap}" stroke-width="5" fill="none" stroke-linejoin="round"/>'
          f'<path d="M-52 86q2-6 8-5q5 12 15 17q5 3 12 3h34q8 0 13-3q9-5 14-17q6-1 8 5q4 32 5 62q0 15-14 17h-86q-14-2-14-17q1-30 5-62z" fill="{canvas}"/>'
          f'<path d="M-57 148q0 15 14 17h86q14-2 14-17q-3 9-14 10h-86q-11-1-14-10z" fill="{fold}"/>'
          f'<path d="M-54.5 116h109" stroke="{fold}" stroke-width="1.6"/><path d="M-17 101h34" stroke="{fold}" stroke-width="1.4"/>')
    c.rect(-42, 115, 4, 13, leather, 1, 'transform="rotate(12 -40 115)"')       # zip pull
    c.add('<circle cx="-39" cy="115.5" r="1.8" fill="#c9cdd3"/>')
    c.rect(28, 140, 14, 16, leather, 1)                                          # leather patch
    c.rect(29.5, 141.5, 11, 13, "none", .5, 'stroke="#c98a55" stroke-width=".6" stroke-dasharray="1.5 1"')
    c.add(f'<rect x="33" y="62" width="7" height="6" rx="1" fill="none" stroke="#c9cdd3" stroke-width="1.5" transform="rotate(66 36 65)"/></g></g>'
          f'<circle cx="{x}" cy="{y}" r="3.5" fill="#8f96a3"/>')


def draw(theme: Theme, days: dict[str, int]) -> str:
    c = room(WIDTH, HEIGHT, FLOOR, theme)
    posters.circuit(c, theme, 14, 14)
    posters.federated(c, theme, 110, 152)
    posters.coverage(c, theme, 744, 12)
    posters.paper(c, theme, 812, 164)
    c.rect(920, 0, 40, FLOOR, "#d9b47c")                    # the door
    c.rect(926, 150, 14, 7, "#a7a7a7", 2)
    pinboard(c, days)
    bag(c, 288, 26)
    light_the_room(c, theme, .5, .45)
    return c.svg("My pinboard: my GitHub contribution graph on a pinned paper, next to posters of my FQCP paper",
                 font_face(*posters.FONTS) + CSS + posters.CSS_BOARD)
