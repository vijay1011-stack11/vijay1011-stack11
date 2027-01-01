"""The posters on both walls. Each is its own little print: own paper, inks and typeface.

Every function draws in local coordinates; `sheet` places it on the wall, tilts it and fixes it there.
"""
from __future__ import annotations

import math
from collections.abc import Iterator
from contextlib import contextmanager

from svg import Canvas, Theme

RACING = ("RacingSansOne", "racing-sans-one.woff2")
SLAB = ("AlfaSlabOne", "alfa-slab-one.woff2")
SERIF = ("DMSerifDisplay", "dm-serif-display.woff2")
BLACK = ("ArchivoBlack", "archivo-black.woff2")
NARROW = ("BarlowCondensed", "barlow-condensed.woff2")
FONTS = (RACING, SLAB, SERIF, BLACK, NARROW)

CREAM, INK = "#f1e8d3", "#211d1a"

# worst-client coverage from the paper: (dataset, best baseline, FQCP)
COVERAGE = (("UNSW-NB15", .851, .879), ("CIC-IDS2017", .841, .868))
TARGET = .90

CSS_DESK = """
.start-light{animation:start-light 5s steps(1) infinite both}
@keyframes start-light{0%{opacity:.12}10%,60%{opacity:1}70%,100%{opacity:.12}}
.capsule{animation:bob 3s ease-in-out infinite alternate}
@keyframes bob{from{transform:translateY(-1.5px)}to{transform:translateY(1.5px)}}
.gavel{transform-box:fill-box;transform-origin:10% 90%;animation:gavel 2.4s infinite}
@keyframes gavel{0%,60%,100%{transform:rotate(0)}75%{transform:rotate(-24deg)}85%{transform:rotate(4deg)}}
.moonglow{animation:moonglow 3s ease-in-out infinite alternate}
@keyframes moonglow{from{opacity:.08}to{opacity:.3}}
.star{animation:twinkle 2.1s ease-in-out infinite}
@keyframes twinkle{50%{opacity:.15}}
.model{transform-box:fill-box;transform-origin:0 100%;animation:shrink 5s ease-in-out infinite}
@keyframes shrink{0%,25%{transform:scale(1)}50%,78%{transform:scale(.552)}100%{transform:scale(1)}}
.message{animation:message 3s ease-in-out infinite}
@keyframes message{0%,100%{transform:translate(0,0)}28%{transform:translate(17px,-8px)}56%{transform:translate(35px,2px)}80%{transform:translate(53px,-7px)}}
.car{animation:drive 4s ease-in-out infinite alternate}
@keyframes drive{from{transform:translateX(-3px)}to{transform:translateX(4px)}}
.signal{animation:signal 6s steps(1) infinite}
@keyframes signal{0%{opacity:1}33%,100%{opacity:.16}}
.flashcard{transform-box:fill-box;transform-origin:center;animation:flip 3.5s ease-in-out infinite}
@keyframes flip{0%,40%{transform:scaleX(1)}50%{transform:scaleX(0)}60%,100%{transform:scaleX(1)}}
"""
CSS_BOARD = """
.pulse{animation:run 3.4s linear infinite}
@keyframes run{from{transform:translateX(0);opacity:1}92%{opacity:1}to{transform:translateX(104px);opacity:0}}
.noisy{transform-box:fill-box;transform-origin:center;animation:noisy .9s steps(2) infinite}
@keyframes noisy{50%{transform:rotate(18deg) scale(1.12)}}
.packet{animation:packet 3s linear infinite}
@keyframes packet{50%{transform:translate(var(--dx),var(--dy))}}
.bar{transform-box:fill-box;transform-origin:50% 100%;animation:grow 1s ease-out both}
@keyframes grow{from{transform:scaleY(0)}to{transform:scaleY(1)}}
.value{animation:value 1.4s both}
@keyframes value{0%,70%{opacity:0}100%{opacity:1}}
.stamp{transform-box:fill-box;transform-origin:center;animation:stamp 6s infinite}
@keyframes stamp{0%,70%{transform:scale(1);opacity:1}74%{transform:scale(1.5);opacity:0}80%{transform:scale(.94);opacity:1}84%,100%{transform:scale(1)}}
"""


@contextmanager
def sheet(c: Canvas, theme: Theme, name: str, x: float, y: float, w: float, h: float, paper: str,
          tilt: float = 0, fix: str = "tape") -> Iterator[None]:
    """A sheet of paper on the wall. Anything drawn inside is cut off at its edges."""
    c.add(f'<g transform="translate({x} {y}) rotate({tilt} {w / 2:g} {h / 2:g})">')
    c.rect(1.5, 3, w, h, theme.shadow)
    c.add(f'<clipPath id="{name}"><rect width="{w}" height="{h}"/></clipPath><g clip-path="url(#{name})">')
    c.rect(0, 0, w, h, paper)
    yield
    c.add(f'<path d="M0 0H{w}V{h}z" fill="#fff" opacity=".05"/></g>')       # light falling across the paper
    if fix == "tape":
        for tx, angle in ((0, -42), (w, 42)):
            c.add(f'<rect x="{tx - 9}" y="-3" width="18" height="6.5" fill="#e9dfb9" opacity=".82" transform="rotate({angle} {tx} 0)"/>')
    else:
        for px in ((w / 2,) if fix == "pin" else (5, w - 5)):
            c.add(f'<circle cx="{px + .8:g}" cy="5.2" r="2.6" fill="#000" opacity=".25"/><circle cx="{px:g}" cy="4" r="2.6" fill="#d9a441"/>'
                  f'<circle cx="{px - .8:g}" cy="3.2" r=".8" fill="#fff" opacity=".7"/>')
    c.add("</g>")


def label(c: Canvas, x: float, y: float, value: str, size: float, fill: str, font: tuple[str, str] = NARROW,
          anchor: str = "start", extra: str = "") -> None:
    c.text(x, y, value, size, fill, anchor, font[0], extra)


# ---------------------------------------------------------------- above the desk
def lights_out(c: Canvas, theme: Theme, x: float, y: float) -> None:
    """Race start: five red lights, then an open-wheel car coming straight at you."""
    with sheet(c, theme, "lights-out", x, y, 88, 128, CREAM, -1.2):
        c.rect(0, 0, 88, 84, "#1c1b20")
        c.add('<path d="M36 40h16l50 44h-116z" fill="#34323a"/><path d="M36 40l-50 44h10l42-44zM52 40l50 44h-10l-42-44z" fill="#c9341f"/>')
        c.rect(6, 15, 76, 4, "#0c0b0e")
        for k in range(5):
            lx = 8 + k * 15
            c.rect(lx, 9, 12, 23, "#0c0b0e", 2)
            c.add(f'<circle cx="{lx + 6}" cy="15" r="3.9" fill="#3a1713"/><circle cx="{lx + 6}" cy="25.5" r="3.9" fill="#3a1713"/>'
                  f'<circle class="start-light" style="animation-delay:{k * .5:.1f}s" cx="{lx + 6}" cy="25.5" r="3.9" fill="#ff3d2a"/>')
        # the car, head on
        c.add('<path d="M27 50h34v4h-34z" fill="#0c0b0e"/><path d="M38 52h12l3 12 2 13h-22l2-13z" fill="#e23a24"/>'
              '<path d="M41 55h6l1.5 7h-9z" fill="#0c0b0e"/><path d="M40 62q4-5 8 0" stroke="#f1e8d3" stroke-width="1.5" fill="none"/>'
              '<path d="M42 65h4l1.5 12h-7z" fill="#f1e8d3"/>')
        for wx in (15, 61):
            c.rect(wx, 58, 12, 19, "#0c0b0e", 3)
            c.rect(wx + 2, 60, 2, 15, "#4a4852", 1)
        c.rect(27, 66, 34, 1.6, "#0c0b0e")
        c.rect(13, 77, 62, 3.4, "#e23a24", 1)
        label(c, 6, 103, "LIGHTS", 22, "#c9341f", RACING)
        label(c, 6, 122, "OUT", 22, INK, RACING)
        for col in range(6):
            for row in range(3):
                if (col + row) % 2 == 0:
                    c.rect(50 + col * 6, 107 + row * 5, 6, 5, INK)


def drug_of_the_day(c: Canvas, theme: Theme, x: float, y: float) -> None:
    with sheet(c, theme, "drug", x, y, 74, 100, "#e7a928", .8, "pins"):
        c.add('<circle cx="58" cy="14" r="34" fill="#f0bd4b"/><g class="capsule"><g transform="translate(0 -4) rotate(-38 38 38)">'
              '<path d="M38 21h22a17 17 0 0 1 0 34h-22z" fill="#d4452a"/><path d="M38 21h-22a17 17 0 0 0 0 34h22z" fill="#fbf3de"/>'
              '<path d="M38 47h24a17 17 0 0 0 13-6a17 17 0 0 1-15 14h-22z" fill="#a93119"/>'
              '<path d="M38 47h-24a17 17 0 0 1-13-6a17 17 0 0 0 15 14h22z" fill="#e5d8b6"/>'
              '<rect x="42" y="25.5" width="19" height="3.6" rx="1.8" fill="#fff" opacity=".55"/></g></g>')
        for i, line in enumerate(("Drug", "of the", "Day")):
            label(c, 6, 72 + i * 11.5, line, 13, INK, BLACK)


def pharm_court(c: Canvas, theme: Theme, x: float, y: float) -> None:
    cx, cy = 37, 54
    with sheet(c, theme, "court", x, y, 74, 100, CREAM, -1):
        c.add('<clipPath id="rays"><rect x="4" y="24" width="66" height="52"/></clipPath><g clip-path="url(#rays)">')
        c.rect(4, 24, 66, 52, "#8c2420")
        for k in range(14):
            a, b = (k * 2 * math.pi / 14 + d for d in (-.11, .11))
            c.add(f'<path d="M{cx} {cy}L{cx + 70 * math.cos(a):.1f} {cy + 70 * math.sin(a):.1f}L{cx + 70 * math.cos(b):.1f} {cy + 70 * math.sin(b):.1f}z" fill="#b8402f"/>')
        c.add(f'<circle cx="{cx}" cy="{cy}" r="19" fill="{CREAM}"/>'
              '<g transform="rotate(38 37 54)"><g class="gavel">'
              f'<rect x="34.8" y="50" width="4.4" height="27" rx="2" fill="{INK}"/><rect x="26" y="42" width="22" height="12" rx="1.5" fill="{INK}"/>'
              '<rect x="23.5" y="40.5" width="4" height="15" rx="1.5" fill="#8c2420"/><rect x="46.5" y="40.5" width="4" height="15" rx="1.5" fill="#8c2420"/></g></g></g>')
        label(c, cx, 19, "PHARM", 15.5, INK, SLAB, "middle")
        label(c, cx, 92, "COURT", 16, "#8c2420", SLAB, "middle")


def wolf(c: Canvas, theme: Theme, x: float, y: float) -> None:
    with sheet(c, theme, "wolf", x, y, 104, 82, "#f4efe2", 1, "pins"):
        c.add('<clipPath id="night"><rect x="5" y="5" width="94" height="72"/></clipPath><g clip-path="url(#night)">')
        c.rect(5, 5, 94, 72, "#27406f")
        c.add('<circle class="moonglow" cx="62" cy="34" r="33" fill="#f3d9a0" opacity=".2"/><circle cx="62" cy="34" r="25" fill="#f3d9a0"/>'
              '<circle cx="71" cy="24" r="4.5" fill="#e6c684"/><circle cx="52" cy="20" r="2.6" fill="#e6c684"/><circle cx="78" cy="36" r="2.2" fill="#e6c684"/>')
        for sx, sy, r, delay in ((16, 15, 1, 0), (27, 27, .8, .7), (92, 13, 1, 1.4), (14, 36, .7, 1)):
            c.add(f'<circle class="star" style="animation-delay:{delay}s" cx="{sx}" cy="{sy}" r="{r}" fill="#fff"/>')
        c.add('<path d="M5 54l14-10 12 8 16-13 14 12 13-7 25 14v20h-94z" fill="#1d3159"/>'
              '<path d="M5 66q20-9 38-5t30-1 26 3v15h-94z" fill="#0e1a33"/>'
              # a sitting wolf, head up
              '<path d="M49 63C47 56 48 50 52 46C55 43 57 40 58 35L57 30.5L54.5 27.5L58 27.8L59.8 25.8L66 17.5L67.6 18.3L65.2 24.2'
              'L67.3 23.8L65.4 27L64.3 30.5C66 35 66 40 65.4 45L66.2 63H62.8L61.4 53C59 55.5 58 59 58 63Z" fill="#0e1a33"/>'
              '<path d="M51 62.5C45 63.5 41 61 39.5 56.5C43 59.5 47 59 50 57Z" fill="#0e1a33"/></g>')


def edge_ai(c: Canvas, theme: Theme, x: float, y: float) -> None:
    """edge-skin-lesion-compression. The squares are to scale: 8.7 MB and 2.6 MB by area."""
    with sheet(c, theme, "edge-ai", x, y, 76, 104, "#ebe7dc", -.8):
        label(c, 6, 17, "EDGE AI", 14, "#2340b8", BLACK)
        c.rect(6.4, 24.4, 57.2, 57.2, "none", 0, 'stroke="#2340b8" stroke-width=".8" stroke-dasharray="2 2"')
        c.add('<g class="model">')
        c.rect(6, 24, 58, 58, "#2340b8")
        label(c, 60, 34, "8.7 MB", 9.5, "#ebe7dc", anchor="end")
        c.add("</g>")
        c.rect(6, 50, 32, 32, "#ff5b35")
        label(c, 10, 78, "2.6 MB", 9.5, INK)
        label(c, 6, 97, "3.3× smaller", 13, INK)


def echo(c: Canvas, theme: Theme, x: float, y: float) -> None:
    """ECHO: an offline mesh network, with a message hopping from phone to phone."""
    nodes = ((10, 65), (27, 57), (45, 67), (63, 58))
    with sheet(c, theme, "echo", x, y, 74, 74, "#efa79b", 1.2, "pin"):
        for dy, opacity in ((33, .16), (20.5, .4), (8, 1)):
            label(c, 6, 13 + dy, "ECHO", 18, "#1c2b4d", BLACK, extra=f'opacity="{opacity}"')
        points = " ".join(f"{nx},{ny}" for nx, ny in nodes)
        c.add(f'<polyline points="{points}" stroke="#1c2b4d" stroke-width="1.3" fill="none"/>')
        for nx, ny in nodes:
            c.add(f'<circle cx="{nx}" cy="{ny}" r="4" fill="#1c2b4d"/>')
        c.add('<circle class="message" cx="10" cy="65" r="2" fill="#fff6e6"/>')


def smart_traffic(c: Canvas, theme: Theme, x: float, y: float) -> None:
    with sheet(c, theme, "traffic", x, y, 108, 92, "#f2c521", -.8):
        c.rect(0, 50, 108, 28, INK)
        for k in range(5):
            c.rect(2 + k * 18, 72, 10, 1.8, "#f2c521")
        label(c, 6, 19, "SMART", 14.5, INK, BLACK)
        label(c, 6, 32, "TRAFFIC", 14.5, INK, BLACK)
        c.add('<g class="car"><path d="M16 64v-6q0-2 2-2l4-.5 5-6q1-1 2.5-1h12q1.5 0 2.5 1l5 6 5 1q2 .5 2 2.5v5z" fill="#f4efe2"/>'
              f'<path d="M25 55.5l4-5h6v5zM37 50.5h5l4 5h-9z" fill="#5f7f95"/><circle cx="24" cy="64" r="4" fill="#f4efe2"/><circle cx="24" cy="64" r="2.4" fill="{INK}"/>'
              f'<circle cx="48" cy="64" r="4" fill="#f4efe2"/><circle cx="48" cy="64" r="2.4" fill="{INK}"/>'
              '<path d="M11 51v-6h6M55 45h6v6M61 64v6h-6M17 70h-6v-6" stroke="#ff4b2b" stroke-width="2" fill="none"/></g>')
        c.rect(11, 35.5, 36, 9, "#ff4b2b")
        label(c, 13, 42.8, "CAR 0.94", 8.5, "#fff6e6")
        label(c, 6, 88, "YOLOv8", 9.5, INK)
        c.rect(80, 6, 22, 66, INK, 11)
        c.rect(89, 72, 4, 20, INK)
        for cy, colour, delay in ((17, "#ff4b2b", -4), (39, "#ffb01f", -2), (61, "#3fbf6a", 0)):
            c.add(f'<circle cx="91" cy="{cy}" r="8" fill="#3a3530"/><circle class="signal" style="animation-delay:{delay}s" cx="91" cy="{cy}" r="8" fill="{colour}"/>')


def pharmdaily(c: Canvas, theme: Theme, x: float, y: float) -> None:
    with sheet(c, theme, "pharmdaily", x, y, 98, 136, "#0f6a60", 1):
        c.add('<circle cx="49" cy="52" r="41" fill="#f3b8a0"/><g transform="rotate(-9 49 56)">')
        c.rect(25, 15, 48, 92, INK, 7)
        c.rect(28.5, 20, 41, 82, "#fbf6ea", 3)
        c.rect(33, 27, 22, 3.5, "#0f6a60", 1)
        for i, w in enumerate((32, 27, 30)):
            c.rect(33, 35 + i * 5, w, 2, "#c9c0ab", 1)
        c.add('<g class="flashcard">')
        c.rect(32, 53, 34, 27, "#e2573a", 3)
        label(c, 49, 70.5, "flip", 14, "#fbf6ea", SERIF, "middle")
        c.add("</g></g>")
        c.rect(0, 98, 98, 38, "#fbf6ea")
        label(c, 49, 115, "PharmDaily", 17, "#0f6a60", SERIF, "middle")
        label(c, 49, 128, "600+ followers", 10.5, INK, anchor="middle")


# ---------------------------------------------------------------- around the pinboard: the FQCP paper
def circuit(c: Canvas, theme: Theme, x: float, y: float) -> None:
    """The 4-qubit variational circuit, simplified."""
    blue, red = "#1f3a8a", "#d8452e"
    with sheet(c, theme, "circuit", x, y, 106, 142, CREAM, -1.4):
        for q in range(4):
            wy = 20 + q * 20
            c.rect(0, wy - .8, 106, 1.6, INK)
            c.rect(10, wy - 7, 14, 14, blue)
            c.add(f'<circle cx="75" cy="{wy}" r="7.5" fill="{blue}"/><path d="M88 {wy - 7}a7 7 0 0 1 0 14z" fill="{red}"/>')
        for q in range(3):                                   # entangling CNOTs
            wx, wy = 34 + q * 12, 20 + q * 20
            c.add(f'<path d="M{wx} {wy}v25" stroke="{INK}" stroke-width="1.6"/><circle cx="{wx}" cy="{wy}" r="3" fill="{INK}"/>'
                  f'<circle cx="{wx}" cy="{wy + 20}" r="5" fill="none" stroke="{INK}" stroke-width="1.6"/>')
        for q in range(4):
            c.add(f'<circle class="pulse" style="animation-delay:{q * .2:.1f}s" cx="0" cy="{20 + q * 20}" r="2.4" fill="#f2a51f"/>')
        label(c, 6, 120, "FQCP", 30, INK, BLACK)
        label(c, 7, 134, "4-qubit variational circuit", 9.6, INK)


def federated(c: Canvas, theme: Theme, x: float, y: float) -> None:
    """Eight clients trading updates with the server; two of them are noisy."""
    cx, cy, cream = 52, 52, "#fbeed6"
    with sheet(c, theme, "federated", x, y, 104, 130, "#c94f30", 1.3, "pins"):
        c.add(f'<circle cx="{cx}" cy="{cy}" r="60" fill="#d5613f"/>')
        for k in range(8):
            angle = k * math.pi / 4 - math.pi / 2
            nx, ny = cx + 36 * math.cos(angle), cy + 36 * math.sin(angle)
            c.add(f'<path d="M{cx} {cy}L{nx:.1f} {ny:.1f}" stroke="{cream}" stroke-width="1.6"/>')
            if k in (2, 5):
                star = " ".join(f"{nx + r * math.cos(a):.1f},{ny + r * math.sin(a):.1f}"
                                for i in range(16) for r, a in ((9.5 if i % 2 else 5.5, i * math.pi / 8),))
                c.add(f'<polygon class="noisy" points="{star}" fill="#f6c02c"/>')
            else:
                c.add(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="7" fill="{cream}"/>')
            c.add(f'<circle class="packet" style="--dx:{cx - nx:.1f}px;--dy:{cy - ny:.1f}px;animation-delay:{k * .18:.2f}s" '
                  f'cx="{nx:.1f}" cy="{ny:.1f}" r="2.2" fill="{INK}"/>')
        c.add(f'<circle cx="{cx}" cy="{cy}" r="11.5" fill="{INK}"/>')
        label(c, cx, cy + 3, "AVG", 8.5, cream, NARROW, "middle")
        label(c, 6, 114, "FedAvg", 20, cream, BLACK)
        label(c, 6, 125, "8 clients", 10, cream)


def coverage(c: Canvas, theme: Theme, x: float, y: float) -> None:
    low, base, scale = .80, 124, 66 / .10                   # the axis starts at 0.80, and says so
    with sheet(c, theme, "coverage", x, y, 112, 146, "#f7f2e6", 1.2):
        label(c, 7, 17, "Worst-client", 15, INK, SERIF)
        label(c, 7, 31, "coverage", 15, INK, SERIF)
        for lx, text, colour in ((7, "FQCP", "#d8452e"), (36, "best baseline", "#9fb0bd")):
            c.rect(lx, 38, 6, 6, colour)
            label(c, lx + 8, 44, text, 8.5, INK)
        for d, (dataset, baseline, fqcp) in enumerate(COVERAGE):
            bx = 7 + d * 51
            for k, (value, colour) in enumerate(((baseline, "#9fb0bd"), (fqcp, "#d8452e"))):
                h, delay = (value - low) * scale, (d * 2 + k) * .25
                c.rect(bx + k * 23, round(base - h, 1), 22, round(h, 1), colour, 0, f'class="bar" style="animation-delay:{delay}s"')
                c.text(bx + k * 23 + 11, round(base - h + 10, 1), f"{value:.3f}", 9, INK if k == 0 else "#fff", font=NARROW[0],
                       extra=f'class="value" style="animation-delay:{delay}s"')
            label(c, bx, base + 9, dataset, 8, INK)
        ty = round(base - (TARGET - low) * scale, 1)
        c.add(f'<path d="M7 {ty}h98" stroke="{INK}" stroke-width="1" stroke-dasharray="2.5 2"/>')
        label(c, 105, ty - 2.5, f"target {TARGET:.2f}", 8, INK, anchor="end")
        label(c, 105, base + 18, "axis from 0.80", 6.5, "#8a8172", anchor="end")


def paper(c: Canvas, theme: Theme, x: float, y: float) -> None:
    """The first page of the paper, with its status stamped on it."""
    with sheet(c, theme, "paper", x, y, 100, 128, "#fdfbf4", -1.6, "pin"):
        for i, line in enumerate(("Federated Quantum", "Conformal Prediction")):
            label(c, 50, 20 + i * 9.5, line, 9.2, INK, SERIF, "middle")
        c.rect(32, 34, 36, 1.8, "#8a8172")
        c.rect(14, 41, 72, 1.4, "#c9c3b5")
        c.rect(14, 44.5, 64, 1.4, "#c9c3b5")
        for col in (9, 52):
            for k in range(19):
                c.rect(col, 52 + k * 3.4, 39 if k % 6 != 5 else 24, 1.3, "#d3cec2")
        c.rect(52, 52, 39, 20, "#e8e3d6")                    # a figure
        c.add('<path d="M55 69l8-7 7 3 9-9 9 4" stroke="#8a8172" stroke-width="1.2" fill="none"/>'
              '<g transform="rotate(-13 50 92)"><g class="stamp"><rect x="8" y="81" width="84" height="21" rx="2" fill="#fdfbf4" opacity=".75"/>'
              '<rect x="8" y="81" width="84" height="21" rx="2" fill="none" stroke="#c22f2f" stroke-width="2"/>')
        label(c, 50, 95.5, "UNDER REVIEW", 11.5, "#c22f2f", SLAB, "middle", 'textLength="76" lengthAdjust="spacingAndGlyphs"')
        c.add("</g></g>")
        label(c, 50, 123, "Wiley · IJCS", 8, "#6d6555", anchor="middle")
