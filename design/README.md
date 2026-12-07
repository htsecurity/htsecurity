# Profile design sources

Everything in `../assets/brand`, `../assets/buttons` and `../assets/icons` is generated from these files.
Rendering uses headless Google Chrome; the mark is drawn from font outlines, so it needs no web font.

| Output | Command |
| --- | --- |
| `brand/avatar.svg`, `brand/mark.svg` | `uv run --with fonttools --with brotli python make_marks.py` |
| `icons/<tool>.svg` (CLI tools) | `python3 make_icons.py` |
| `brand/hero-en.png`, `brand/hero-es.png` | `./render.sh "hero.html?lang=en" 1280 400 "$PWD/../assets/brand/hero-en.png" 2` |
| `buttons/*.png` | `./render.sh "button.html?v=primary&i=globe&t=Visit%20the%20portfolio" 420 70 <out> 2`, then crop to content |

The AbueloOS cards come from `abueloos-video` (`pnpm cards`), the freevibe cards from `freevibe-launch/social`.

## Palette

| Token | Hex | Use |
| --- | --- | --- |
| signal | `#FFC21A` | the mark, primary buttons, flagship keys |
| signal-deep | `#C98F00` | key edges |
| ink | `#0E1B3D` | text on signal, dark surfaces |
| edge | `#2C3D70` | outlines on ink |
| haze | `#B4BED3` | secondary text on ink |
| slate | `#5A6478` | secondary text on white |

Type: Atkinson Hyperlegible Next (Braille Institute, SIL OFL 1.1, see `fonts/OFL.txt`), the same family AbueloOS uses.
