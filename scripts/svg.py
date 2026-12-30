"""Small SVG toolkit shared by every image: themes, embedded fonts and a canvas.

GitHub shows README images as plain <img> files, so an SVG can't run scripts or load
anything from outside. Fonts are embedded and all movement is CSS inside the file.
"""
from __future__ import annotations

import base64
import html
from dataclasses import dataclass
from pathlib import Path

FONTS = Path(__file__).parent / "fonts"
ANTON = ("Anton", "anton.woff2")
SILK = ("Silkscreen", "silkscreen.woff2")
SILK_BOLD = ("SilkscreenBold", "silkscreen-bold.woff2")
MONO = ("JetBrainsMono", "jetbrains-mono.woff2")

# With this setting on, every image is a still frame that shows its finished state.
REDUCED_MOTION = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


@dataclass(frozen=True)
class Theme:
    name: str
    # room
    wall: str
    stripe: str
    shadow: str       # behind posters
    vignette: float   # how dark the corners get
    lamp: float       # warm light from the lamp
    steam: str
    mug: str
    plate: str        # wall sockets
    cable: str
    # cards and text
    card: str
    line: str
    ink: str
    muted: str
    title: str
    blue: str
    coral: str
    green: str
    yellow: str


DARK = Theme("dark", wall="#1f2235", stripe="#23273c", shadow="#15172a", vignette=.35, lamp=.10,
             steam="#e6edf3", mug="#e9e4d6", plate="#e9e4d6", cable="#d9d9d9",
             card="#161b2e", line="#2a3150", ink="#e6edf3", muted="#8b93b0", title="#56d364",
             blue="#7c86ff", coral="#f0715f", green="#56d364", yellow="#f2c14e")
LIGHT = Theme("light", wall="#dfe3f0", stripe="#d6dbeb", shadow="#b4bad0", vignette=.10, lamp=.16,
              steam="#8088a3", mug="#5b67c9", plate="#fbfaf6", cable="#9aa0b4",
              card="#f6f8fc", line="#d0d7e5", ink="#1f2437", muted="#59617a", title="#1a7f37",
              blue="#4450d6", coral="#c2412d", green="#1a7f37", yellow="#8a6100")
THEMES = (DARK, LIGHT)


def font_face(*fonts: tuple[str, str]) -> str:
    return "".join(
        f'@font-face{{font-family:{family};src:url(data:font/woff2;base64,'
        f'{base64.b64encode((FONTS / file).read_bytes()).decode()}) format("woff2")}}'
        for family, file in fonts)


class Canvas:
    """Collects shapes in drawing order and wraps them into one SVG file."""

    def __init__(self, width: int, height: int):
        self.width, self.height = width, height
        self.parts: list[str] = []

    def add(self, markup: str) -> None:
        self.parts.append(markup)

    def rect(self, x: float, y: float, w: float, h: float, fill: str, rx: float = 0, extra: str = "") -> None:
        attrs = f" {extra}" if extra else ""
        self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx:g}" fill="{fill}"{attrs}/>')

    def text(self, x: float, y: float, value: str, size: float, fill: str, anchor: str = "middle",
             font: str = ANTON[0], extra: str = "") -> None:
        spacing = ' letter-spacing=".5"' if font == ANTON[0] else ""
        attrs = f" {extra}" if extra else ""
        self.add(f'<text x="{x:g}" y="{y:g}" font-family="{font}" font-size="{size:g}" fill="{fill}" '
                 f'text-anchor="{anchor}"{spacing}{attrs}>{html.escape(value)}</text>')

    def poster(self, x: float, y: float, w: float, h: float, fill: str, theme: Theme, border: bool = False) -> None:
        self.rect(x + 3, y + 4, w, h, theme.shadow, 3)
        self.rect(x, y, w, h, fill, 3)
        if border:
            self.rect(x + 3, y + 3, w - 6, h - 6, "none", 2, 'stroke="#ffffff22" stroke-width="1"')

    def svg(self, label: str, css: str = "") -> str:
        w, h = self.width, self.height
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
                f'role="img" aria-label="{html.escape(label)}"><style>{css}{REDUCED_MOTION}</style>'
                f'{"".join(self.parts)}</svg>\n')


def room(width: int, height: int, floor: int, theme: Theme) -> Canvas:
    """An empty room: striped wall, skirting board and a plank floor."""
    c = Canvas(width, height)
    c.rect(0, 0, width, height, theme.wall)
    for x in range(0, width, 24):
        c.rect(x, 0, 12, floor, theme.stripe)
    c.rect(0, floor - 4, width, 6, "#5a3a26")
    c.rect(0, floor + 2, width, height - floor, "#4a2f20")
    for row, y in enumerate(range(floor + 16, height, 16)):
        c.rect(0, y, width, 2, "#3b251a")
        for x in range((row * 70) % 140, width, 140):
            c.rect(x, y - 14, 2, 14, "#3b251a")
    return c


def light_the_room(c: Canvas, theme: Theme, cx: float, cy: float) -> None:
    """Warm light around (cx, cy), as fractions of the scene, with darker corners. Draw it last."""
    c.add(f'<defs><radialGradient id="room" cx="{cx}" cy="{cy}" r=".75">'
          f'<stop offset="0" stop-color="#ffd28a" stop-opacity="{theme.lamp}"/>'
          '<stop offset=".6" stop-color="#000" stop-opacity="0"/>'
          f'<stop offset="1" stop-color="#000" stop-opacity="{theme.vignette}"/></radialGradient></defs>')
    c.rect(0, 0, c.width, c.height, "url(#room)")
