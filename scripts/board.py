"""The board scene: my contribution graph on a pinned paper, next to four posters of the FQCP paper."""
from __future__ import annotations

import datetime as dt
import math

from svg import ANTON, Canvas, Theme, font_face, light_the_room, room

WIDTH, HEIGHT, FLOOR = 960, 330, 300
WEEKS = 20
CELL_W, CELL_H = 14, 15
EMPTY, BEST = "#e6dfcf", "#f0715f"
BLUES = ("#a8bdf0", "#7b97e3", "#566fd6")
# worst-client coverage from the paper: (dataset, best baseline, FQCP)
COVERAGE = (("UNSW-NB15", .851, .879), ("CIC-IDS2017", .841, .868))
TARGET = .90

CSS = """
.gate{animation:gate 3s infinite}
@keyframes gate{0%,100%{opacity:.55}8%{opacity:1}30%{opacity:.55}}
.pulse{animation:run 3s linear infinite}
@keyframes run{from{transform:translateX(0);opacity:1}90%{opacity:1}to{transform:translateX(124px);opacity:0}}
.noisy{animation:noisy 1.4s steps(2) infinite}
@keyframes noisy{50%{opacity:.45}}
.packet{animation:packet 3s linear infinite}
@keyframes packet{50%{transform:translate(var(--dx),var(--dy))}}
.bar{transform-box:fill-box;transform-origin:50% 100%;animation:grow 1s ease-out both}
@keyframes grow{from{transform:scaleY(0)}to{transform:scaleY(1)}}
.value{animation:value 1.4s both}
@keyframes value{0%,70%{opacity:0}100%{opacity:1}}
.target{animation:march 1.2s linear infinite}
@keyframes march{to{stroke-dashoffset:-10}}
.stamp{transform-box:fill-box;transform-origin:center;animation:stamp 6s infinite}
@keyframes stamp{0%,70%{transform:scale(1);opacity:1}74%{transform:scale(1.6);opacity:0}80%{transform:scale(.92);opacity:1}84%,100%{transform:scale(1)}}
.day{animation:draw .5s both}
@keyframes draw{from{opacity:0;transform:translateY(-2px)}to{opacity:1;transform:none}}
.bag{transform-box:fill-box;transform-origin:50% 0;animation:sway 5s ease-in-out infinite alternate}
@keyframes sway{from{transform:rotate(-2deg)}to{transform:rotate(2deg)}}
.corner{animation:flick 6s ease-in-out infinite}
@keyframes flick{0%,82%,100%{transform:none}90%{transform:translateY(-3px)}}
"""


# ---------------------------------------------------------------- FQCP posters
def circuit_poster(c: Canvas, theme: Theme) -> None:
    """The 4-qubit variational circuit, simplified."""
    c.poster(36, 26, 150, 112, "#10142a", theme)
    c.text(111, 46, "FQCP", 18, "#e6edf3")
    c.text(111, 58, "4-QUBIT VARIATIONAL CIRCUIT", 7, "#7c86ff")
    for q in range(4):
        y = 72 + q * 16
        c.rect(52, y, 122, 1.5, "#7d8590")
        c.text(49, y + 3, f"Q{q}", 6, "#7d8590", "end")
        for g, (x, colour) in enumerate(((56, "#566fd6"), (118, "#566fd6"), (158, "#f0715f"))):
            c.rect(x, y - 5, 12, 11, colour, 2, f'class="gate" style="animation-delay:{g * .7 + q * .12:.2f}s"')
        c.add(f'<circle class="pulse" style="animation-delay:{q * .12:.2f}s" cx="52" cy="{y + .75}" r="2" fill="#e6edf3"/>')
    for q in range(3):                                       # entangling CNOTs
        x, y = 84 + q * 12, 72 + q * 16
        c.add(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 16}" stroke="#e6edf3" stroke-width="1.2"/>'
              f'<circle cx="{x}" cy="{y}" r="2.5" fill="#e6edf3"/>'
              f'<circle cx="{x}" cy="{y + 16}" r="4" fill="none" stroke="#e6edf3" stroke-width="1.2"/>')


def federated_poster(c: Canvas, theme: Theme) -> None:
    """Eight clients trading updates with the server; two of them are noisy."""
    cx, cy = 116, 226
    c.poster(56, 160, 120, 120, "#1d2540", theme)
    c.text(cx, 178, "8 CLIENTS · FEDAVG", 9, "#e6edf3")
    for k in range(8):
        angle = k * math.pi / 4 - math.pi / 2
        x, y = round(cx + 38 * math.cos(angle), 1), round(cy + 38 * math.sin(angle), 1)
        noisy = k in (2, 5)
        css_class, fill = (' class="noisy"', BEST) if noisy else ("", "#566fd6")
        c.add(f'<line x1="{cx}" y1="{cy}" x2="{x}" y2="{y}" stroke="#7c86ff" stroke-width="1" opacity=".6"/>'
              f'<circle{css_class} cx="{x}" cy="{y}" r="7" fill="{fill}"/>'
              f'<circle class="packet" style="--dx:{cx - x:.1f}px;--dy:{cy - y:.1f}px;animation-delay:{k * .18:.2f}s" '
              f'cx="{x}" cy="{y}" r="2.2" fill="#e6edf3"/>')
    c.add(f'<circle cx="{cx}" cy="{cy}" r="10" fill="#e6edf3"/>')
    c.text(cx, 229, "AVG", 6, "#10142a")


def coverage_poster(c: Canvas, theme: Theme) -> None:
    low, base, scale = .80, 122, 70 / .12                   # the axis starts at 0.80
    c.poster(752, 24, 150, 112, "#10142a", theme)
    c.text(827, 40, "WORST-CLIENT COVERAGE", 9, "#e6edf3")
    for d, (dataset, baseline, fqcp) in enumerate(COVERAGE):
        x = 772 + d * 66
        for k, (value, colour) in enumerate(((baseline, "#566fd6"), (fqcp, BEST))):
            h, delay = (value - low) * scale, (d * 2 + k) * .25
            c.rect(x + k * 22, round(base - h, 1), 18, round(h, 1), colour, 1, f'class="bar" style="animation-delay:{delay}s"')
            c.text(x + k * 22 + 9, round(base - h - 3, 1), f"{value:.3f}", 6, "#e6edf3", extra=f'class="value" style="animation-delay:{delay}s"')
        c.text(x + 20, base + 9, dataset, 6, "#a8bdf0")
    y = round(base - (TARGET - low) * scale, 1)
    c.add(f'<line class="target" x1="762" y1="{y}" x2="896" y2="{y}" stroke="#e6edf3" stroke-width="1" stroke-dasharray="3 2"/>')
    c.text(896, y - 3, f"TARGET {TARGET:.2f}", 6, "#e6edf3", "end")
    c.rect(764, 48, 6, 6, BEST, 1)
    c.text(773, 54, "FQCP", 6, "#e6edf3", "start")
    c.rect(800, 48, 6, 6, "#566fd6", 1)
    c.text(809, 54, "BEST BASELINE", 6, "#e6edf3", "start")


def paper_poster(c: Canvas, theme: Theme) -> None:
    c.poster(770, 156, 116, 128, "#f6f1e4", theme)
    for k, w in enumerate((92, 84, 96, 60)):
        c.rect(782, 170 + k * 7, w, 3, "#2a2f45" if k < 2 else "#9aa0a8", 1)
    for k in range(6):
        c.rect(782, 206 + k * 6, 92 - (k % 3) * 10, 2, "#c4c4cc", 1)
    c.add('<g transform="rotate(-10 828 258)"><g class="stamp">')
    c.rect(790, 246, 76, 22, "none", 3, 'stroke="#d93a3a" stroke-width="2.5"')
    c.text(828, 262, "UNDER REVIEW", 11, "#d93a3a")
    c.add("</g></g>")
    c.text(828, 280, "WILEY · IJCS", 7, "#7d8590")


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
    px, py, pw, ph = x + 92, y + 30, WEEKS * CELL_W + 24, 7 * CELL_H + 64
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
    # tote bag
    c.add('<g class="bag">')
    c.rect(x + 6, y - 20, 4, 110, "#a68b62")
    c.rect(x + 46, y - 20, 4, 110, "#a68b62")
    c.rect(x + 6, y - 22, 44, 4, "#a68b62", 2)
    c.rect(x - 14, y + 88, 84, 110, "#cdb48c", 6)
    c.rect(x - 14, y + 88, 84, 9, "#b49a72", 4)
    c.rect(x + 42, y + 160, 16, 16, "#a9875a", 2)
    c.add("</g>")


def draw(theme: Theme, days: dict[str, int]) -> str:
    c = room(WIDTH, HEIGHT, FLOOR, theme)
    for poster in (circuit_poster, federated_poster, coverage_poster, paper_poster):
        poster(c, theme)
    c.rect(920, 0, 40, FLOOR, "#d9b47c")                    # the door
    c.rect(926, 150, 14, 7, "#a7a7a7", 2)
    pinboard(c, days)
    light_the_room(c, theme, .5, .45)
    return c.svg("My pinboard: my GitHub contribution graph on a pinned paper, next to posters of my FQCP paper",
                 font_face(ANTON) + CSS)
