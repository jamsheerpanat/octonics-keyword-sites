"""Convert text to SVG path data with fontTools, so logos render identically everywhere (no webfont needed)."""
from functools import lru_cache
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTS = {
    "inter-black": "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf",
    "inter-xbold": "/usr/share/fonts/opentype/inter/InterDisplay-ExtraBold.otf",
    "inter-bold": "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf",
    "inter-semi": "/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf",
    "inter-med": "/usr/share/fonts/opentype/inter/Inter-Medium.otf",
    "inter-reg": "/usr/share/fonts/opentype/inter/Inter-Regular.otf",
    "montserrat": ("/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf", {"wght": 800}),
    "montserrat-black": ("/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf", {"wght": 900}),
    "montserrat-semi": ("/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf", {"wght": 600}),
    "dmsans-bold": ("/usr/share/fonts/truetype/google-fonts/ofl/dmsans/DMSans[opsz,wght].ttf", {"wght": 700, "opsz": 24}),
    "dmsans-black": ("/usr/share/fonts/truetype/google-fonts/ofl/dmsans/DMSans[opsz,wght].ttf", {"wght": 900, "opsz": 24}),
    "dmsans-med": ("/usr/share/fonts/truetype/google-fonts/ofl/dmsans/DMSans[opsz,wght].ttf", {"wght": 500, "opsz": 24}),
}


@lru_cache(maxsize=None)
def _font(key):
    spec = FONTS[key]
    if isinstance(spec, tuple):
        path, loc = spec
        f = TTFont(path)
        from fontTools.varLib import instancer
        f = instancer.instantiateVariableFont(f, loc)
        return f
    return TTFont(spec)


def text_path(text, key, size, x=0, y=0, tracking=0):
    """Return (path_d, width) for text rendered at baseline (x, y) with given font size (SVG units)."""
    f = _font(key)
    upem = f["head"].unitsPerEm
    scale = size / upem
    cmap = f.getBestCmap()
    glyphs = f.getGlyphSet()
    hmtx = f["hmtx"]
    kern = None
    pen_parts = []
    cursor = 0.0
    for ch in text:
        gname = cmap.get(ord(ch))
        if gname is None:
            cursor += 0.3 * upem
            continue
        pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}")
        tp = TransformPen(pen, (scale, 0, 0, -scale, x + cursor * scale, y))
        glyphs[gname].draw(tp)
        d = pen.getCommands()
        if d:
            pen_parts.append(d)
        cursor += hmtx[gname][0] + tracking / scale
    return " ".join(pen_parts), cursor * scale


if __name__ == "__main__":
    d, w = text_path("knx", "inter-xbold", 40)
    print(w, d[:120])
