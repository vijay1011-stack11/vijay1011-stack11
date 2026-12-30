# How the images are made

Every picture in the README is an SVG drawn by the Python scripts in `scripts/`, using only the standard library.

| File | Draws |
|---|---|
| `svg.py` | themes, embedded fonts, a small canvas, the empty room |
| `desk.py` | the desk, project posters, monitor and can shelf |
| `board.py` | the pinboard with my contribution graph, and the FQCP posters |
| `cards.py` | my name, the stats strip and the project cards |
| `github_data.py` | reads my public activity from the GitHub GraphQL API |
| `build.py` | puts it together and writes `assets/` |

GitHub shows README images as plain `<img>` files, so they can't run scripts or load fonts. Movement is CSS inside each SVG and the fonts are embedded. Each image has a dark and a light version, and with reduced motion turned on it is a still frame.

`.github/workflows/redraw.yml` runs every night (Indian time), saves the numbers in `data/github.json` and commits the new images as `github-actions[bot]`.

```
python scripts/build.py                   # redraw from the saved numbers
python -m unittest discover -s tests
```

The cans, the race car and the posters are my own drawings; NIGHT SHIFT is not a real drink. The fonts are Silkscreen, Anton and JetBrains Mono, under the SIL Open Font License (texts in `scripts/fonts/`).
