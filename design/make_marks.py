"""Build the htsecurity "ht" mark SVGs from Atkinson Hyperlegible Next ExtraBold outlines."""
import re
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

SIGNAL = "#FFC21A"
INK = "#0E1B3D"
TRACKING = -0.055
FONT = Path(__file__).parent / "fonts/atkinson-hyperlegible-next-latin-800-normal.woff2"
OUT = Path(__file__).parent.parent / "assets/brand"


def word_paths(text: str) -> tuple[str, tuple[float, float, float, float]]:
    font = TTFont(FONT)
    cmap, gs, upm = font.getBestCmap(), font.getGlyphSet(), font["head"].unitsPerEm
    x, parts = 0.0, []
    x0 = y0 = 1e9
    x1 = y1 = -1e9
    for ch in text:
        glyph = gs[cmap[ord(ch)]]
        pen, bp = SVGPathPen(gs), BoundsPen(gs)
        glyph.draw(pen)
        glyph.draw(bp)
        bx0, by0, bx1, by1 = bp.bounds
        x0, y0, x1, y1 = min(x0, bx0 + x), min(y0, by0), max(x1, bx1 + x), max(y1, by1)
        parts.append(f'<path transform="translate({x:.1f} 0)" d="{pen.getCommands()}"/>')
        x += glyph.width + TRACKING * upm
    return "".join(parts), (x0, y0, x1, y1)


def mark_svg(size: int, glyph_width: float, shape: str) -> str:
    paths, (x0, y0, x1, y1) = word_paths("ht")
    s = glyph_width / (x1 - x0)
    w, h = (x1 - x0) * s, (y1 - y0) * s
    tx = (size - w) / 2 - x0 * s
    baseline = (size + h) / 2 + y0 * s
    if shape == "square":
        bg = f'<rect width="{size}" height="{size}" fill="{SIGNAL}"/>'
    else:
        bg = f'<rect width="{size}" height="{size}" rx="{size * 0.24:.0f}" fill="{SIGNAL}"/>'
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">'
        f'<title>htsecurity</title>{bg}'
        f'<g fill="{INK}" transform="translate({tx:.1f} {baseline:.1f}) scale({s:.4f} {-s:.4f})">{paths}</g></svg>\n'
    )


OUT.mkdir(parents=True, exist_ok=True)
(OUT / "avatar.svg").write_text(mark_svg(1024, 600, "square"))
(OUT / "mark.svg").write_text(mark_svg(512, 330, "rounded"))
print("wrote", *(p.name for p in OUT.iterdir()))
