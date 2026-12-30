"""The desk scene: project posters, a monitor with my latest commits, and the can shelf."""
from __future__ import annotations

import html

from svg import ANTON, Canvas, Theme, font_face, light_the_room, room

WIDTH, HEIGHT, FLOOR = 960, 360, 300
LINE_HEIGHT = 12        # terminal lines
MAX_CHARS = 32          # longest commit subject that fits the monitor
CAN_COLOURS = ("#8fdc9a", "#f2cf4a", "#c7c8d0", "#7fd6c8", "#3d5a99", "#b6e04a", "#f6a2b4",
               "#2a2f45", "#e9a93a", "#f08a4b", "#4fb3c9", "#3fa7b8", "#f5a03a")
LIGHT_INK_CANS = {"#2a2f45", "#3d5a99", "#4fb3c9", "#3fa7b8", "#f08a4b"}

CSS = """
.leaves{transform-box:fill-box;transform-origin:50% 100%;animation:sway 4s ease-in-out infinite alternate}
@keyframes sway{from{transform:rotate(-3deg)}to{transform:rotate(3deg)}}
.steam{opacity:.5;animation:steam 2.1s ease-out infinite both}
@keyframes steam{0%{opacity:0;transform:translateY(4px)}30%{opacity:.7}100%{opacity:0;transform:translateY(-10px)}}
.wheel{transform-box:fill-box;transform-origin:center;animation:spin 1.2s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.gavel{transform-box:fill-box;transform-origin:50% 100%;animation:gavel 2.4s infinite}
@keyframes gavel{0%,60%,100%{transform:rotate(0)}75%{transform:rotate(-28deg)}85%{transform:rotate(6deg)}}
.capsule{animation:bob 3s ease-in-out infinite alternate}
@keyframes bob{from{transform:translateY(-2px)}to{transform:translateY(2px)}}
.moonglow{animation:moonglow 3s ease-in-out infinite alternate}
@keyframes moonglow{from{opacity:.1}to{opacity:.4}}
.star{animation:twinkle 2.1s ease-in-out infinite}
@keyframes twinkle{50%{opacity:.15}}
.big-model{transform-box:fill-box;transform-origin:0 100%;animation:shrink 4s ease-in-out infinite}
@keyframes shrink{0%,20%{transform:scale(1)}50%,80%{transform:scale(.55)}100%{transform:scale(1)}}
.small-model{animation:appear 4s ease-in-out infinite}
@keyframes appear{0%,30%{opacity:.25}50%,80%{opacity:1}100%{opacity:.25}}
.node{animation:node 1.2s ease-in-out infinite alternate}
@keyframes node{from{opacity:.5}to{opacity:1}}
.message{animation:message 2.4s linear infinite}
@keyframes message{0%,100%{transform:translate(0,0)}29%{transform:translate(12px,12px)}58%{transform:translate(24px,0)}}
.car{animation:drive 4s ease-in-out infinite alternate}
@keyframes drive{from{transform:translateX(-3px)}to{transform:translateX(6px)}}
.signal{animation:signal 6s steps(1) infinite}
@keyframes signal{0%{opacity:1}33%,100%{opacity:.18}}
.flashcard{transform-box:fill-box;transform-origin:center;animation:flip 3.5s ease-in-out infinite}
@keyframes flip{0%,40%{transform:scaleX(1)}50%{transform:scaleX(0)}60%,100%{transform:scaleX(1)}}
.start-light{animation:start-light 5s steps(1) infinite both}
@keyframes start-light{0%{opacity:.15}10%,60%{opacity:1}70%,100%{opacity:.15}}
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


# ---------------------------------------------------------------- posters
def race_poster(c: Canvas, theme: Theme) -> None:
    c.poster(70, 30, 70, 96, "#141519", theme, border=True)
    for k in range(5):
        c.rect(76 + k * 12, 38, 10, 18, "#26272d", 2)
        c.add(f'<circle class="start-light" style="animation-delay:{k * .5:.1f}s" cx="{81 + k * 12}" cy="47" r="3.6" fill="#ff3b30"/>')
    c.text(105, 70, "LIGHTS", 14, "#f6f1e4")
    c.text(105, 84, "OUT", 14, "#ff3b30")
    c.add('<path d="M78 104h52l-4-6-16-3-6-5h-11l-4 6h-8z" fill="#e10600"/><rect x="124" y="94" width="4" height="10" fill="#e10600"/>'
          '<circle cx="88" cy="106" r="4.5" fill="#111"/><circle cx="120" cy="106" r="4.5" fill="#111"/>')
    for col in range(10):
        for row in range(2):
            c.rect(73 + col * 6.4, 114 + row * 4, 3.2, 4, "#f6f1e4" if (col + row) % 2 else "#141519")


def drug_of_the_day_poster(c: Canvas, theme: Theme) -> None:
    c.add('<g transform="translate(190 4) scale(.75) translate(-152 -22)">')
    c.poster(152, 22, 80, 64, "#10142a", theme, border=True)
    c.add('<g class="capsule"><g transform="rotate(-25 192 48)"><rect x="168" y="38" width="48" height="20" rx="10" fill="#f6f1e4"/>'
          '<path d="M178 38h14v20h-14a10 10 0 0 1 0-20z" fill="#2cd2bf"/>'
          '<rect x="172" y="41" width="30" height="3" rx="1.5" fill="#fff" opacity=".7"/></g></g>')
    c.text(192, 80, "DRUG OF THE DAY", 9, "#2cd2bf")
    c.add("</g>")


def pharm_court_poster(c: Canvas, theme: Theme) -> None:
    c.add('<g transform="translate(262 2) scale(.52) translate(-70 -30)">')
    c.poster(70, 30, 70, 96, "#8f1d1d", theme, border=True)
    c.add('<g transform="rotate(-35 105 76)"><g class="gavel"><rect x="101" y="62" width="6" height="40" rx="2" fill="#e9c38a"/>'
          '<rect x="89" y="54" width="30" height="14" rx="3" fill="#5a3214"/><rect x="92" y="54" width="4" height="14" fill="#c9a24a"/>'
          '<rect x="112" y="54" width="4" height="14" fill="#c9a24a"/></g></g>')
    c.rect(84, 104, 42, 5, "#5a3214", 2)
    c.text(105, 46, "PHARM", 13, "#f6f1e4")
    c.text(105, 122, "COURT", 13, "#f4c95d")
    c.add("</g>")


def wolf_poster(c: Canvas, theme: Theme) -> None:
    c.add('<g transform="translate(312 4) scale(.68) translate(-318 -24)">')
    c.poster(318, 24, 76, 70, "#1d2c4d", theme, border=True)
    c.add('<circle class="moonglow" cx="370" cy="44" r="20" fill="#f4e3b5" opacity=".25"/>')
    for x, y, r, delay in ((332, 36, 1.4, 0), (345, 50, 1.1, .7), (388, 70, 1.2, 1.4)):
        c.add(f'<circle class="star" style="animation-delay:{delay}s" cx="{x}" cy="{y}" r="{r}" fill="#fff"/>')
    c.add('<circle cx="370" cy="44" r="14" fill="#f4e3b5"/>'
          '<path d="M322 90v-10l18-6 6-14 4 4 2-8 4 12 10 8 20 6v8z" fill="#0d1526"/></g>')


def edge_ai_poster(c: Canvas, theme: Theme) -> None:
    """edge-skin-lesion-compression: 8,683 KB to 2,646 KB."""
    c.poster(406, 40, 56, 80, "#10142a", theme, border=True)
    c.text(434, 54, "EDGE AI", 10, "#9ece6a")
    c.rect(411, 62, 18, 30, "#566fd6", 2, 'class="big-model"')
    c.rect(443, 76, 10, 16, "#9ece6a", 2, 'class="small-model"')
    c.add('<path d="M433 82h6l-2-3m2 3l-2 3" stroke="#e6edf3" stroke-width="1.4" fill="none"/>')
    c.text(420, 103, "8.7 MB", 6.5, "#a8bdf0")
    c.text(448, 103, "2.6 MB", 6.5, "#9ece6a")
    c.text(434, 115, "3.3× SMALLER", 7, "#e6edf3")


def echo_poster(c: Canvas, theme: Theme) -> None:
    """ECHO: an offline mesh network, with a message going round the nodes."""
    nodes = ((160, 100), (172, 112), (184, 100))
    c.add('<g transform="translate(404 126) scale(.7) translate(-152 -94)">')
    c.poster(152, 94, 80, 26, "#16324a", theme, border=True)
    for (x1, y1), (x2, y2) in zip(nodes, nodes[1:] + nodes[:1]):
        c.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#7fd6c8" stroke-width="1"/>')
    for i, (x, y) in enumerate(nodes):
        c.add(f'<circle class="node" style="animation-delay:{i * .4:.1f}s" cx="{x}" cy="{y}" r="3" fill="#7fd6c8"/>')
    c.add('<circle class="message" cx="160" cy="100" r="1.6" fill="#fff"/>')
    c.text(212, 111, "ECHO", 14, "#e6edf3")
    c.add("</g>")


def traffic_poster(c: Canvas, theme: Theme) -> None:
    """Smart traffic: a detected car and a light that changes."""
    c.poster(610, 4, 60, 50, "#1b1d26", theme, border=True)
    c.add('<g class="car">')
    c.rect(616, 30, 26, 10, "#d6b04a", 3)
    c.add('<circle cx="621" cy="41" r="3" fill="#111"/><circle cx="637" cy="41" r="3" fill="#111"/>')
    c.rect(613, 25, 32, 19, "none", 1, 'stroke="#f0715f" stroke-width="1.5"')
    c.text(629, 23, "CAR 0.94", 6, "#f0715f")
    c.add("</g>")
    c.rect(653, 10, 11, 30, "#30344a", 3)
    for y, colour, delay in ((16, "#ff453a", -4), (25, "#ffd60a", -2), (34, "#56d364", 0)):
        c.add(f'<circle class="signal" style="animation-delay:{delay}s" cx="658.5" cy="{y}" r="3" fill="{colour}"/>')
    c.text(640, 51, "YOLOV8", 6, "#a8bdf0")


def pharmdaily_poster(c: Canvas, theme: Theme) -> None:
    c.poster(830, 26, 70, 90, "#0f3b36", theme, border=True)
    c.rect(848, 36, 34, 58, "#10142a", 5)
    c.rect(851, 41, 28, 46, "#e9fffb", 2)
    c.rect(854, 46, 22, 3, "#2cd2bf", 1)
    c.rect(854, 53, 18, 2, "#9aa0a8", 1)
    c.rect(854, 58, 20, 2, "#9aa0a8", 1)
    c.add('<g class="flashcard">')
    c.rect(854, 66, 22, 14, "#2cd2bf", 2)
    c.text(865, 76, "FLIP", 7, "#0f3b36")
    c.add("</g>")
    c.text(865, 104, "PHARMDAILY", 9, "#e9fffb")
    c.text(865, 113, "600+ FOLLOWERS", 6, "#2cd2bf")


# ---------------------------------------------------------------- furniture
def sockets(c: Canvas, theme: Theme) -> None:
    c.rect(40, 150, 34, 30, theme.plate, 3)
    c.rect(46, 158, 8, 8, "#b8b1a2", 2)
    c.rect(58, 158, 8, 8, "#b8b1a2", 2)
    c.rect(40, 186, 34, 26, theme.plate, 3)
    c.rect(52, 192, 6, 10, "#4a4a4a", 1)
    c.rect(54, 212, 2, 40, theme.cable)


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
    mono = 'font-family="ui-monospace,Menlo,Consolas,monospace" font-size="9"'
    lines = []
    for subject in commits:
        lines += [("$ git log -1 --oneline", "#7d8590"), (shorten(subject), "#9ece6a")]
    c.rect(280, 160, 10, 18, "#30344a")
    c.rect(175, 58, 220, 106, "#30344a", 6)
    c.rect(183, 66, 204, 90, "#0b1020", 3)
    c.add('<clipPath id="screen"><rect x="183" y="68" width="204" height="72"/></clipPath><g clip-path="url(#screen)"><g class="log">')
    for i, (line, colour) in enumerate(lines * 2):          # twice, so the loop has no gap
        c.add(f'<text x="190" y="{80 + i * LINE_HEIGHT}" fill="{colour}" {mono}>{html.escape(line)}</text>')
    c.add(f'</g></g><text x="190" y="151" fill="#7d8590" {mono}>$</text>')
    c.rect(201, 143, 5, 9, "#e6e6e6", 0, 'class="cursor"')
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
          '<circle class="lamp" cx="408" cy="160" r="46" fill="url(#glow)"/><circle cx="408" cy="168" r="13" fill="#fff1c8"/>')
    c.rect(398, 178, 20, 6, "#2d2f3d", 2)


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
    for poster in (race_poster, drug_of_the_day_poster, pharm_court_poster, wolf_poster,
                   edge_ai_poster, echo_poster, traffic_poster, pharmdaily_poster):
        poster(c, theme)
    sockets(c, theme)
    desk(c)
    plant(c)
    coffee(c, theme)
    log_height = monitor(c, commits)
    race_car(c)
    lamp(c)
    can_shelf(c)
    light_the_room(c, theme, .37, .5)
    css = font_face(ANTON) + CSS.replace("LOG_HEIGHT", str(log_height))
    return c.svg("My desk: posters of my projects, a shelf of cans, and my latest commits on the monitor", css)
