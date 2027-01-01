# How the images are made

Every picture in the README is an SVG drawn by the Python scripts in `scripts/`, using only the standard library.

| File | Draws |
|---|---|
| `svg.py` | themes, embedded fonts, a small canvas, the empty room |
| `posters.py` | every poster, each with its own paper, inks and typeface |
| `desk.py` | the desk, monitor, swinging charger and can shelf |
| `board.py` | the pinboard with my contribution graph, my bag and the lanyard |
| `cards.py` | my name, the stats strip and the project cards |
| `github_data.py` | reads my public activity from the GitHub GraphQL API |
| `build.py` | puts it together and writes `assets/` |

GitHub shows README images as plain `<img>` files, so they can't run scripts or load fonts. Movement is CSS inside each SVG and the fonts are embedded. Each image has a dark and a light version, and with reduced motion turned on it is a still frame.

## The clock

An image file can't know what time it is, so the clock on the wall stands at 10:10. `clock/` holds a small Vercel function that fixes that: `GET /api/desk?theme=dark` reads the latest desk image from this repo, turns the three hands to the current time in India, and sends it with caching switched off. From there CSS keeps the hands moving. If anything fails, it redirects to the plain image.

## Updates

`.github/workflows/redraw.yml` runs every three hours, saves the numbers in `data/github.json` and commits the new images as `github-actions[bot]`.

```
python scripts/build.py                   # redraw from the saved numbers
python -m unittest discover -s tests
node --test clock/test/*.test.mjs
```

The cans, the race car and the posters are my own drawings; NIGHT SHIFT is not a real drink. The fonts are Silkscreen, Anton, JetBrains Mono, Archivo Black, Barlow Condensed, DM Serif Display, Alfa Slab One and Racing Sans One, under the SIL Open Font License (texts in `scripts/fonts/`).
