"""The desk scene: a monitor with my latest commits, a charger that swings, and the can shelf."""
from __future__ import annotations

import html

import posters
from svg import ANTON, Canvas, Theme, font_face, light_the_room, room

WIDTH, HEIGHT, FLOOR = 960, 420, 360
POSTER_SCALE = .88
WALL = 60               # wall above the furniture, so the posters have room
LINE_HEIGHT = 13        # terminal lines
MAX_CHARS = 35          # longest commit subject that fits the monitor
CAN_COLOURS = ("#8fdc9a", "#f2cf4a", "#c7c8d0", "#7fd6c8", "#3d5a99", "#b6e04a", "#f6a2b4",
               "#2a2f45", "#e9a93a", "#f08a4b", "#4fb3c9", "#3fa7b8", "#f5a03a")
LIGHT_INK_CANS = {"#2a2f45", "#3d5a99", "#4fb3c9", "#3fa7b8", "#f08a4b"}
CLOCK = (562, 82)       # centre of the wall clock
CLOCK_HANDS = (("hour", 305, 4, 16, 3, "#14161f"), ("minute", 60, 2.6, 25, 3, "#14161f"), ("second", 0, 1.2, 26, 7, "#d93a3a"))

CSS = """
.charger{transform-origin:55px 211px;animation:swing 2.6s ease-in-out infinite alternate}
@keyframes swing{from{transform:rotate(-11deg)}to{transform:rotate(11deg)}}
.live .hand{transform-origin:CLOCK_CENTRE;animation:turn 60s steps(60) infinite}
.live .minute{animation:turn 3600s linear infinite}
.live .hour{animation:turn 43200s linear infinite}
@keyframes turn{to{transform:rotate(360deg)}}
.leaves{transform-box:fill-box;transform-origin:50% 100%;animation:sway 4s ease-in-out infinite alternate}
@keyframes sway{from{transform:rotate(-3deg)}to{transform:rotate(3deg)}}
.steam{opacity:.5;animation:steam 2.1s ease-out infinite both}
@keyframes steam{0%{opacity:0;transform:translateY(4px)}30%{opacity:.7}100%{opacity:0;transform:translateY(-10px)}}
.wheel{transform-box:fill-box;transform-origin:center;animation:spin 1.2s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.log{animation:scroll 20s linear infinite}
@keyframes scroll{to{transform:translateY(-LOG_HEIGHTpx)}}
.cursor{animation:blink 1s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
.lamp{animation:pulse 2.8s ease-in-out infinite alternate}
@keyframes pulse{from{opacity:.5}to{opacity:1}}
.glint{opacity:0;animation:glint 8s linear infinite}
@keyframes glint{0%,70%{transform:skewX(-12deg) translateX(0);opacity:0}73%{opacity:.22}
92%{transform:skewX(-12deg) translateX(200px);opacity:.15}93%,100%{opacity:0}}
"""


def shade(colour: str, factor: float) -> str:
    channels = (int(colour[i:i + 2], 16) for i in (1, 3, 5))
    return "#" + "".join(f"{min(255, int(v * factor)):02x}" for v in channels)


def shorten(subject: str) -> str:
    return subject if len(subject) <= MAX_CHARS else subject[:MAX_CHARS].rstrip() + "…"


# ---------------------------------------------------------------- furniture
def sockets(c: Canvas, theme: Theme) -> None:
    c.rect(40, 150, 34, 30, theme.plate, 3)
    c.rect(46, 158, 8, 8, "#b8b1a2", 2)
    c.rect(58, 158, 8, 8, "#b8b1a2", 2)
    c.rect(40, 186, 34, 26, theme.plate, 3)
    # the charger hangs from the socket and swings
    c.rect(49, 189, 12, 19, "#c3c8d2", 2)
    c.rect(53, 207, 4, 4, "#8f96a3")
    c.add(f'<g class="charger"><path d="M55 211q-3 22 0 44" stroke="{theme.cable}" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
          f'<rect x="51.5" y="254" width="7" height="12" rx="2" fill="{theme.plate}"/><rect x="53" y="266" width="4" height="5" fill="#8f96a3"/></g>')


def clock(c: Canvas, theme: Theme) -> None:
    """A plain wall clock standing at 10:10. clock/api/desk.mjs turns the hands to the real time and adds "live", which starts them."""
    x, y = CLOCK
    c.add(f'<circle cx="{x + 2}" cy="{y + 4}" r="37" fill="{theme.shadow}"/><circle cx="{x}" cy="{y}" r="37" fill="#8a5530"/>'
          f'<circle cx="{x}" cy="{y}" r="35" fill="#a2683c"/><circle cx="{x}" cy="{y}" r="32" fill="#f6f1e4"/><g id="clock">')
    for name, angle, width, length, tail, colour in CLOCK_HANDS:
        c.add(f'<g id="{name}" transform="rotate({angle} {x} {y})">')
        c.rect(x - width / 2, y - length, width, length + tail, colour, width / 2, f'class="hand {name}"')
        c.add("</g>")
    c.add(f'</g><circle cx="{x}" cy="{y}" r="2.6" fill="#d93a3a"/>')


def desk(c: Canvas) -> None:
    c.rect(90, 226, 400, 12, "#9a5a2c", 3)
    c.rect(100, 238, 380, 62, "#7d4823", 2)
    c.rect(110, 252, 360, 3, "#663a1c")
    c.rect(130, 214, 320, 10, "#252836", 3)                  # desk mat
    c.rect(152, 208, 220, 12, "#121420", 3)                  # keyboard
    for x in range(158, 366, 9):
        c.rect(x, 211, 6, 3, "#2c3044", 1)
    c.rect(386, 209, 18, 11, "#121420", 6)                   # mouse
    c.rect(140, 186, 300, 8, "#5a3a26", 2)                   # riser
    c.rect(148, 194, 8, 20, "#3b251a")
    c.rect(424, 194, 8, 20, "#3b251a")
    c.rect(210, 178, 150, 8, "#a9afb8", 2)                   # laptop
    c.rect(210, 177, 150, 2, "#d0d4da")


def plant(c: Canvas) -> None:
    c.add('<path d="M104 210h26l-3 16h-20z" fill="#c0643a"/><rect x="102" y="207" width="30" height="5" rx="2" fill="#d97848"/>'
          '<rect x="107" y="207" width="20" height="2" fill="#5a3a26" opacity=".6"/>'
          '<g class="leaves"><path d="M117 208q-14-6-16-20q12 2 16 20z" fill="#3fa564"/>'
          '<path d="M117 208q13-8 13-23q-12 4-13 23z" fill="#4fbf74"/><path d="M117 208q-4-16 2-28q5 12-2 28z" fill="#2f8f55"/>'
          '<path d="M117 208q-10-2-18-10q10-2 18 10z" fill="#5fcf84"/><path d="M117 208q9-3 17-12q-10 0-17 12z" fill="#36a05e"/></g>')


def coffee(c: Canvas, theme: Theme) -> None:
    c.add(f'<rect x="438" y="206" width="20" height="20" rx="3" fill="{theme.mug}"/><rect x="438" y="206" width="20" height="4" rx="2" fill="#f6f1e4"/>'
          f'<path d="M458 210q8 0 8 6t-8 6" stroke="{theme.mug}" stroke-width="3" fill="none"/>'
          '<ellipse cx="448" cy="207.5" rx="8" ry="1.6" fill="#5a3214"/><rect x="442" y="214" width="12" height="6" rx="1" fill="#7c86ff" opacity=".85"/>')
    for i, x in enumerate((443, 448, 453)):
        c.add(f'<path class="steam" style="animation-delay:{i * .7:.1f}s" d="M{x} 203q-3-5 0-10t0-10" stroke="{theme.steam}" '
              'stroke-width="1.6" fill="none" stroke-linecap="round"/>')


def monitor(c: Canvas, commits: list[str]) -> int:
    """Terminal scrolling through the commits. Returns the height of one full pass."""
    mono = 'font-family="ui-monospace,Menlo,Consolas,monospace" font-size="10"'
    lines = []
    for subject in commits:
        lines += [("$ git log -1 --oneline", "#7d8590"), (shorten(subject), "#9ece6a")]
    c.rect(280, 160, 10, 18, "#30344a")
    c.rect(157, 40, 252, 126, "#30344a", 6)
    c.rect(165, 48, 236, 110, "#0b1020", 3)
    c.add('<clipPath id="screen"><rect x="165" y="50" width="236" height="90"/></clipPath><g clip-path="url(#screen)"><g class="log">')
    for i, (line, colour) in enumerate(lines * 2):          # twice, so the loop has no gap
        c.add(f'<text x="173" y="{63 + i * LINE_HEIGHT}" fill="{colour}" {mono}>{html.escape(line)}</text>')
    c.add(f'</g></g><text x="173" y="152" fill="#7d8590" {mono}>$</text>')
    c.rect(185, 143, 6, 10, "#e6e6e6", 0, 'class="cursor"')
    return len(lines) * LINE_HEIGHT


def race_car(c: Canvas) -> None:
    c.add('<path d="M150 176h6l2-6h3l1 4h10l4-3h8l6 4h8l3 3v3h-51z" fill="#d61f1f"/>'
          '<path d="M172 171h7l2 3h-11z" fill="#1b1d24"/><path d="M170 171q5-4 11 0" stroke="#2a2d36" stroke-width="1.4" fill="none"/>')
    c.rect(148, 164, 9, 2.5, "#1b1d24", 1)                   # rear wing
    c.rect(152, 166, 2, 6, "#1b1d24")
    c.rect(197, 178, 9, 2, "#1b1d24", 1)                     # front wing
    c.rect(160, 175, 30, 1.5, "#f6f1e4", .5, 'opacity=".85"')
    for x, y, r, hub in ((158, 181, 5, 2), (194, 182, 4, 1.6)):
        c.add(f'<g class="wheel"><circle cx="{x}" cy="{y}" r="{r}" fill="#111"/><circle cx="{x}" cy="{y}" r="{hub}" fill="#555"/>'
              f'<rect x="{x - .5}" y="{y - r + .5}" width="1" height="{r - hub}" fill="#888"/></g>')


def lamp(c: Canvas) -> None:
    c.add('<defs><radialGradient id="glow"><stop offset="0" stop-color="#ffe9a8" stop-opacity=".75"/>'
          '<stop offset="1" stop-color="#ffcf70" stop-opacity="0"/></radialGradient></defs>'
          '<circle class="lamp" cx="422" cy="160" r="46" fill="url(#glow)"/><circle cx="422" cy="168" r="13" fill="#fff1c8"/>')
    c.rect(412, 178, 20, 6, "#2d2f3d", 2)


def can_shelf(c: Canvas) -> None:
    """Thirteen cans of NIGHT SHIFT, an energy drink that doesn't exist."""
    x0 = 620
    c.add('<defs><linearGradient id="alu" x1="0" x2="1"><stop offset="0" stop-color="#8d929c"/><stop offset=".35" stop-color="#eef0f4"/>'
          '<stop offset=".7" stop-color="#b9bec7"/><stop offset="1" stop-color="#7d828c"/></linearGradient>')
    for i, colour in enumerate(CAN_COLOURS):
        stops = ((0, .55), (.28, 1.15), (.45, 1), (.85, .7), (1, .45))
        c.add(f'<linearGradient id="can{i}" x1="0" x2="1">'
              + "".join(f'<stop offset="{at}" stop-color="{shade(colour, f)}"/>' for at, f in stops) + "</linearGradient>")
    c.add("</defs>")
    i = 0
    for shelf, count in ((112, 4), (182, 5), (252, 4)):
        c.rect(x0, shelf, 170, 8, "#8a5530", 2)
        c.rect(x0 + 6, shelf + 8, 158, 3, "#5a3a26")
        for n in range(count):
            can(c, x0 + 12 + n * 31, shelf, i)
            i += 1
    c.rect(x0 - 30, 50, 10, 230, "#fff", 0, 'class="glint"')
    c.rect(x0 + 145, 232, 18, 20, "#c0392b", 8)              # small red figure at the end
    c.rect(x0 + 149, 238, 4, 4, "#fff", 2)
    c.rect(x0 + 156, 238, 4, 4, "#fff", 2)


def can(c: Canvas, x: int, shelf: int, i: int) -> None:
    ink = "#f6f1e4" if CAN_COLOURS[i] in LIGHT_INK_CANS else "#14161f"
    cx = x + 12
    c.rect(x, shelf - 50, 24, 48, f"url(#can{i})", 3)
    c.add(f'<path d="M{x} {shelf - 50}q2-4 5-5h14q3 1 5 5z" fill="url(#alu)"/>')
    c.rect(x + 4, shelf - 57, 16, 3, "url(#alu)", 1.5)
    c.rect(x + 9, shelf - 58, 6, 2.4, "none", 1.2, 'stroke="#6d727c" stroke-width=".9"')
    c.rect(x + 1, shelf - 3, 22, 3, "url(#alu)", 1.5)
    c.add(f'<text x="{cx}" y="{shelf - 32}" font-family="{ANTON[0]}" font-size="5.4" fill="{ink}" text-anchor="middle" '
          f'dominant-baseline="middle" transform="rotate(-90 {cx} {shelf - 32})" letter-spacing=".4">NIGHT SHIFT</text>')
    c.add(f'<path d="M{cx + .6} {shelf - 11.6}a3.6 3.6 0 1 0 2.9 5.8a2.9 2.9 0 1 1 -2.9-5.8z" fill="{ink}"/>'
          f'<circle cx="{cx + 3.4}" cy="{shelf - 11}" r=".7" fill="{ink}"/>')
    c.rect(x, shelf - 44, 24, 2, ink, 0, 'opacity=".35"')
    c.rect(x + 5, shelf - 47, 2.5, 40, "#fff", 1.2, 'opacity=".35"')
    for dx, dy in ((17, 20), (19, 31), (15, 37)):            # condensation
        c.add(f'<circle cx="{x + dx}" cy="{shelf - dy}" r=".9" fill="#fff" opacity=".45"/>')


def draw(theme: Theme, commits: list[str]) -> str:
    c = room(WIDTH, HEIGHT, FLOOR, theme)
    for poster, x, y in ((posters.lights_out, 32, 70), (posters.drug_of_the_day, 146, 8), (posters.pharm_court, 224, 8),
                         (posters.wolf, 304, 14), (posters.edge_ai, 428, 12), (posters.echo, 436, 120),
                         (posters.smart_traffic, 654, 18), (posters.pharmdaily, 826, 72)):
        c.add(f'<g transform="translate({x} {y}) scale({POSTER_SCALE})">')
        poster(c, theme, 0, 0)
        c.add("</g>")
    clock(c, theme)
    c.add(f'<g transform="translate(0 {WALL})">')
    sockets(c, theme)
    desk(c)
    plant(c)
    coffee(c, theme)
    log_height = monitor(c, commits)
    race_car(c)
    lamp(c)
    can_shelf(c)
    c.add("</g>")
    light_the_room(c, theme, .37, .5)
    css = CSS.replace("LOG_HEIGHT", str(log_height)).replace("CLOCK_CENTRE", f"{CLOCK[0]}px {CLOCK[1]}px")
    css = font_face(ANTON, *posters.FONTS) + css + posters.CSS_DESK
    return c.svg("My desk: posters of my projects, a shelf of cans, and my latest commits on the monitor", css)
