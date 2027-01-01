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


def draw(theme: Theme, days: dict[str, int]) -> str:
    c = room(WIDTH, HEIGHT, FLOOR, theme)
    posters.circuit(c, theme, 14, 14)
    posters.federated(c, theme, 110, 152)
    posters.coverage(c, theme, 744, 12)
    posters.paper(c, theme, 812, 164)
    c.rect(920, 0, 40, FLOOR, "#d9b47c")                    # the door
    c.rect(926, 150, 14, 7, "#a7a7a7", 2)
    pinboard(c, days)
    light_the_room(c, theme, .5, .45)
    return c.svg("My pinboard: my GitHub contribution graph on a pinned paper, next to posters of my FQCP paper",
                 font_face(*posters.FONTS) + CSS + posters.CSS_BOARD)
