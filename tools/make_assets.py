#!/usr/bin/env python3
"""Generate logo.svg, mark.svg, favicon.svg, og.svg and hero.svg for each site (text converted to paths)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from textpath import text_path  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITES = ROOT / "sites"


def wordmark(word1, word2, c1, c2, mark_svg, mark_w, gap=10, size=34, font1="inter-xbold", font2="inter-med"):
    """Horizontal lock-up: mark + bold word1 + light word2, returns (svg, width, height)."""
    d1, w1 = text_path(word1, font1, size, x=mark_w + gap, y=size * 0.72 + 6, tracking=-0.6)
    d2, w2 = text_path(word2, font2, size * 0.92, x=mark_w + gap + w1 + size * 0.18, y=size * 0.72 + 6, tracking=0)
    total = mark_w + gap + w1 + size * 0.18 + w2 + 2
    h = size + 12
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {total:.0f} {h:.0f}" width="{total:.0f}" height="{h:.0f}" role="img" aria-label="{word1}{word2}">'
           f'{mark_svg}<path fill="{c1}" d="{d1}"/><path fill="{c2}" d="{d2}"/></svg>')
    return svg, total, h


def badge(grad_id, c1, c2, inner, size=44):
    return (f'<defs><linearGradient id="{grad_id}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<rect x="0" y="1" width="{size}" height="{size}" rx="{size*0.26:.0f}" fill="url(#{grad_id})"/>{inner}')


def og_svg(site, logo_svg_white, title, sub, domain, c_dark, c_dark2, c_acc, deco):
    t1, _ = text_path(title, "inter-xbold", 58, x=80, y=330, tracking=-1.2)
    t2, _ = text_path(sub, "inter-med", 28, x=80, y=390)
    t3, _ = text_path(domain, "inter-semi", 26, x=80, y=560)
    t4, _ = text_path("Published by Octonics Innovations · Kuwait", "inter-reg", 22, x=80, y=600)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" width="1200" height="630">'
            f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c_dark}"/><stop offset="1" stop-color="{c_dark2}"/></linearGradient>'
            f'<radialGradient id="gl" cx="0.85" cy="0.2" r="0.6"><stop offset="0" stop-color="{c_acc}" stop-opacity="0.55"/><stop offset="1" stop-color="{c_acc}" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="1200" height="630" fill="url(#bg)"/><rect width="1200" height="630" fill="url(#gl)"/>{deco}'
            f'<g transform="translate(80,90) scale(1.6)">{logo_svg_white}</g>'
            f'<path fill="#ffffff" d="{t1}"/><path fill="#ffffff" fill-opacity="0.85" d="{t2}"/>'
            f'<rect x="80" y="520" width="56" height="4" rx="2" fill="{c_acc}"/>'
            f'<path fill="{c_acc}" d="{t3}"/><path fill="#ffffff" fill-opacity="0.7" d="{t4}"/></svg>')


def strip_outer(svg):
    """Return inner content of an <svg> (for embedding) and its width/height."""
    import re
    m = re.match(r'<svg[^>]*viewBox="0 0 ([\d.]+) ([\d.]+)"[^>]*>(.*)</svg>$', svg, re.S)
    return m.group(3), float(m.group(1)), float(m.group(2))


def write(site, name, content):
    d = SITES / site / "static"
    d.mkdir(parents=True, exist_ok=True)
    (d / name).write_text(content, encoding="utf-8")


def whiten(inner):
    import re
    inner = re.sub(r'fill="#(?!fff)[0-9a-fA-F]{6}"', 'fill="#ffffff"', inner)
    inner = re.sub(r'fill="url\(#[^)]+\)"', 'fill="rgba(255,255,255,0.18)"', inner)
    inner = re.sub(r'stroke="#(?!fff)[0-9a-fA-F]{6}"', 'stroke="#ffffff"', inner)
    return inner


# ---------------------------------------------------------------- KNX KUWAIT
def knx():
    c1, c2, acc, ink = "#0E6B4E", "#0A523C", "#7ED957", "#0F1F1A"
    inner = ('<path d="M9 28 H35" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
             '<path d="M22 28 V15" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
             '<circle cx="12" cy="28" r="3.6" fill="#7ED957"/><circle cx="32" cy="28" r="3.6" fill="#7ED957"/><circle cx="22" cy="13" r="4" fill="#fff"/>')
    mark = badge("gk", c1, c2, inner)
    svg, w, h = wordmark("knx", "kuwait", ink, c1, mark, 44)
    write("knxkuwait", "logo.svg", svg)
    write("knxkuwait", "logo-dark.svg", wordmark("knx", "kuwait", "#ffffff", "#7ED957", mark, 44)[0])
    write("knxkuwait", "mark.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 46">{mark}</svg>')
    write("knxkuwait", "favicon.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 46">{mark}</svg>')
    inner_logo, lw, lh = strip_outer(svg)
    deco = ''.join(f'<circle cx="{1000+i*40}" cy="{120+ (i%2)*30}" r="5" fill="{acc}" fill-opacity="{0.9-i*0.15}"/>' for i in range(5))
    deco += f'<path d="M940 135 H1180" stroke="{acc}" stroke-opacity="0.5" stroke-width="3" stroke-dasharray="8 10"/>'
    write("knxkuwait", "og.svg", og_svg("knxkuwait", whiten(inner_logo), "KNX in Kuwait, explained properly", "Costs · wired vs wireless · choosing an integrator · villa design", "knxkuwait.com", "#0A3B2C", "#0E6B4E", acc, deco))
    # hero: villa section with a separate KNX line per floor
    floors = ""
    for i, y in enumerate((300, 210, 120)):
        floors += (f'<rect x="150" y="{y}" width="300" height="80" rx="8" fill="#fff" stroke="{c1}" stroke-opacity=".18"/>'
                   f'<path class="dash" d="M165 {y+60} H435" stroke="{c1}" stroke-width="3" stroke-linecap="round" fill="none"/>'
                   + ''.join(f'<g><circle cx="{190+k*60}" cy="{y+60}" r="6" fill="{c1}"/><circle class="pulse" cx="{190+k*60}" cy="{y+60}" r="11" fill="{acc}" fill-opacity=".35"/></g>' for k in range(5))
                   + f'<rect x="166" y="{y+12}" width="46" height="26" rx="5" fill="{acc}" fill-opacity=".35"/>'
                   + f'<rect x="222" y="{y+12}" width="26" height="26" rx="5" fill="{c1}" fill-opacity=".15"/>'
                   + f'<rect x="258" y="{y+12}" width="26" height="26" rx="5" fill="{c1}" fill-opacity=".15"/>'
                   + f'<text x="420" y="{y+30}" font-family="Inter,Arial" font-size="12" font-weight="700" fill="{c1}" text-anchor="end">LINE {3-i}</text>')
    hero = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="600" height="480" aria-hidden="true">'
            f'<defs><linearGradient id="hg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<path d="M110 120 L300 20 L490 120 Z" fill="{c1}" fill-opacity=".12"/>'
            f'<path d="M135 118 L300 32 L465 118" stroke="{c1}" stroke-width="4" fill="none" stroke-linecap="round"/>'
            f'{floors}'
            f'<rect x="150" y="392" width="300" height="60" rx="10" fill="url(#hg)"/>'
            f'<text x="170" y="418" font-family="Inter,Arial" font-size="12" font-weight="700" fill="#fff" fill-opacity=".9">KNX MAIN CABINET</text>'
            f'<text x="170" y="438" font-family="Inter,Arial" font-size="11" fill="#fff" fill-opacity=".7">Line couplers · surge protection · load balancing</text>'
            f'<g class="drift"><rect x="470" y="330" width="44" height="36" rx="6" fill="#fff" fill-opacity=".92"/><circle cx="492" cy="348" r="6" fill="{acc}"/></g>'
            f'<path d="M300 392 V382" stroke="{c1}" stroke-width="3"/>'
            f'<path d="M300 382 Q300 372 290 372 H165 Q160 372 160 366 V360 M300 382 Q300 372 290 372 H165 Q160 372 160 366 V270 M300 382 Q300 372 290 372 H165 Q160 372 160 366 V180" stroke="{c1}" stroke-width="2" fill="none" stroke-opacity=".5"/>'
            f'<g class="drift" style="animation-delay:-3s"><rect x="470" y="200" width="110" height="64" rx="12" fill="#fff" stroke="{c1}" stroke-opacity=".2"/><text x="485" y="226" font-family="Inter,Arial" font-size="11" fill="{ink}" fill-opacity=".6">Bus load</text><text x="485" y="250" font-family="Inter,Arial" font-size="18" font-weight="800" fill="{c1}">Balanced</text></g>'
            f'<g class="drift" style="animation-delay:-5s"><rect x="20" y="250" width="110" height="64" rx="12" fill="#fff" stroke="{c1}" stroke-opacity=".2"/><text x="35" y="276" font-family="Inter,Arial" font-size="11" fill="{ink}" fill-opacity=".6">Per floor</text><text x="35" y="300" font-family="Inter,Arial" font-size="18" font-weight="800" fill="{c1}">1 line</text></g>'
            f'</svg>')
    write("knxkuwait", "hero.svg", hero)


# ---------------------------------------------------------------- SMART HOMES KUWAIT
def smart():
    c1, c2, acc, ink = "#1E40AF", "#172E8A", "#F59E0B", "#0B1220"
    inner = ('<path d="M10 23 L22 12 L34 23 V34 H10 Z" fill="none" stroke="#fff" stroke-width="3" stroke-linejoin="round"/>'
             '<circle cx="22" cy="26" r="3.5" fill="#F59E0B"/><path d="M16 21.5 Q22 16 28 21.5" stroke="#F59E0B" stroke-width="2" fill="none" stroke-linecap="round"/>')
    mark = badge("gs", c1, c2, inner)
    svg, w, h = wordmark("smarthomes", "kuwait", ink, c1, mark, 44)
    write("smarthomeskuwait", "logo.svg", svg)
    write("smarthomeskuwait", "logo-dark.svg", wordmark("smarthomes", "kuwait", "#ffffff", "#F59E0B", mark, 44)[0])
    write("smarthomeskuwait", "mark.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 46">{mark}</svg>')
    write("smarthomeskuwait", "favicon.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 46">{mark}</svg>')
    inner_logo, lw, lh = strip_outer(svg)
    deco = ''.join(f'<circle cx="1040" cy="140" r="{40+i*40}" fill="none" stroke="{acc}" stroke-opacity="{0.6-i*0.15}" stroke-width="3"/>' for i in range(4))
    write("smarthomeskuwait", "og.svg", og_svg("smarthomeskuwait", whiten(inner_logo), "Smart homes in Kuwait: the honest guide", "What to automate · what it costs · villa vs apartment · wired vs wireless", "smarthomeskuwait.com", "#0F1F5C", "#1E40AF", acc, deco))
    pts = [(250, 200, "Lighting"), (360, 215, "Curtains"), (300, 290, "AC"), (200, 330, "Door"), (430, 320, "Audio")]
    dots = ''.join(f'<g><circle class="pulse" cx="{x}" cy="{y}" r="16" fill="{acc}" fill-opacity=".25"/><circle cx="{x}" cy="{y}" r="6" fill="{acc}"/><text x="{x+12}" y="{y-10}" font-family="Inter,Arial" font-size="12" font-weight="600" fill="{ink}" fill-opacity=".7">{t}</text></g>' for x, y, t in pts)
    hero = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="600" height="480" aria-hidden="true">'
            f'<defs><linearGradient id="hs" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<ellipse cx="310" cy="420" rx="250" ry="26" fill="{c1}" fill-opacity=".08"/>'
            f'<path d="M120 230 L310 90 L500 230 V400 H120 Z" fill="#fff" stroke="{c1}" stroke-opacity=".25" stroke-width="2"/>'
            f'<path d="M100 240 L310 80 L520 240" stroke="url(#hs)" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="150" y="250" width="90" height="70" rx="8" fill="{c1}" fill-opacity=".08"/><rect x="380" y="250" width="90" height="70" rx="8" fill="{c1}" fill-opacity=".08"/>'
            f'<rect x="275" y="300" width="70" height="100" rx="8" fill="{c1}" fill-opacity=".14"/>'
            f'<rect x="160" y="258" width="70" height="54" rx="4" fill="{acc}" fill-opacity=".25"/>'
            f'<path class="dash" d="M200 330 Q310 360 410 330" stroke="{c1}" stroke-width="2" fill="none" stroke-opacity=".5"/>'
            f'{dots}'
            f'<g class="drift"><rect x="440" y="110" width="130" height="70" rx="14" fill="#fff" stroke="{c1}" stroke-opacity=".2"/><text x="456" y="138" font-family="Inter,Arial" font-size="11" fill="{ink}" fill-opacity=".6">Scene</text><text x="456" y="162" font-family="Inter,Arial" font-size="18" font-weight="800" fill="{c1}">Good night</text></g>'
            f'<g class="drift" style="animation-delay:-3.5s"><rect x="20" y="140" width="130" height="70" rx="14" fill="#fff" stroke="{c1}" stroke-opacity=".2"/><text x="36" y="168" font-family="Inter,Arial" font-size="11" fill="{ink}" fill-opacity=".6">Living room</text><text x="36" y="192" font-family="Inter,Arial" font-size="18" font-weight="800" fill="{c1}">22°C · 40%</text></g>'
            f'<g class="spin" style="animation-duration:30s"><circle cx="310" cy="60" r="34" fill="none" stroke="{acc}" stroke-opacity=".5" stroke-width="2" stroke-dasharray="4 10"/></g><circle cx="310" cy="60" r="8" fill="{acc}"/>'
            f'</svg>')
    write("smarthomeskuwait", "hero.svg", hero)


# ---------------------------------------------------------------- POS SYSTEM KUWAIT
def pos():
    c1, c2, acc, ink = "#0F4C81", "#0B3A63", "#F97316", "#0B1A2B"
    inner = ('<rect x="10" y="11" width="24" height="17" rx="3" fill="none" stroke="#fff" stroke-width="3"/>'
             '<path d="M15 34 H29" stroke="#fff" stroke-width="3" stroke-linecap="round"/><rect x="14" y="16" width="16" height="3" rx="1.5" fill="#F97316"/><rect x="14" y="21" width="9" height="3" rx="1.5" fill="#fff" fill-opacity=".6"/>')
    mark = badge("gp", c1, c2, inner)
    svg, w, h = wordmark("possystem", "kuwait", ink, c1, mark, 44)
    write("possystemkuwait", "logo.svg", svg)
    write("possystemkuwait", "logo-dark.svg", wordmark("possystem", "kuwait", "#ffffff", "#F97316", mark, 44)[0])
    write("possystemkuwait", "mark.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 46">{mark}</svg>')
    write("possystemkuwait", "favicon.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 46">{mark}</svg>')
    inner_logo, lw, lh = strip_outer(svg)
    deco = ''.join(f'<rect x="{960+i*50}" y="{200-i*22}" width="30" height="{40+i*22}" rx="6" fill="{acc}" fill-opacity="{0.35+i*0.15}"/>' for i in range(4))
    write("possystemkuwait", "og.svg", og_svg("possystemkuwait", whiten(inner_logo), "Choosing a POS system in Kuwait", "Retail & restaurant POS · KNET & payments · prices · cloud vs offline", "possystemkuwait.com", "#082A4A", "#0F4C81", acc, deco))
    bars = ''.join(f'<rect class="rise" style="animation-delay:-{i*0.4}s" x="{405+i*22}" y="{150}" width="14" height="{60-i*8 if i%2 else 40+i*6}" rx="4" fill="{acc}" fill-opacity=".85" transform="translate(0,{150 - (150)})"/>' for i in range(6))
    hero = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="600" height="480" aria-hidden="true">'
            f'<defs><linearGradient id="hp" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'<ellipse cx="300" cy="430" rx="250" ry="24" fill="{c1}" fill-opacity=".08"/>'
            # terminal
            f'<path d="M140 300 L160 160 Q162 150 172 150 H400 Q410 150 410 160 V300 Z" fill="url(#hp)"/>'
            f'<rect x="178" y="166" width="216" height="120" rx="8" fill="#fff"/>'
            f'<rect x="190" y="178" width="110" height="10" rx="5" fill="{ink}" fill-opacity=".15"/>'
            f'<rect x="190" y="196" width="70" height="8" rx="4" fill="{ink}" fill-opacity=".1"/>'
            f'<rect x="190" y="214" width="190" height="1.5" fill="{ink}" fill-opacity=".1"/>'
            f'<rect x="190" y="226" width="80" height="24" rx="6" fill="{c1}" fill-opacity=".12"/><rect x="278" y="226" width="80" height="24" rx="6" fill="{c1}" fill-opacity=".12"/>'
            f'<rect x="190" y="258" width="190" height="18" rx="6" fill="{acc}"/><text x="285" y="271" font-family="Inter,Arial" font-size="10" font-weight="700" fill="#fff" text-anchor="middle">CHARGE 12.750 KD</text>'
            f'<rect x="120" y="300" width="310" height="34" rx="8" fill="{ink}"/>'
            f'<rect x="135" y="310" width="90" height="4" rx="2" fill="#fff" fill-opacity=".25"/>'
            # receipt
            f'<g class="drift"><path d="M450 120 H560 V300 L550 310 L540 300 L530 310 L520 300 L510 310 L500 300 L490 310 L480 300 L470 310 L460 300 L450 310 Z" fill="#fff" stroke="{c1}" stroke-opacity=".2"/>'
            f'<rect x="465" y="140" width="60" height="8" rx="4" fill="{ink}" fill-opacity=".3"/>'
            + ''.join(f'<rect x="465" y="{160+k*16}" width="{80 if k%2 else 55}" height="6" rx="3" fill="{ink}" fill-opacity=".12"/>' for k in range(6))
            + f'<rect x="465" y="265" width="80" height="10" rx="5" fill="{acc}"/></g>'
            # card
            f'<g class="drift" style="animation-delay:-3s"><rect x="30" y="200" width="120" height="76" rx="12" fill="#fff" stroke="{c1}" stroke-opacity=".25"/><rect x="42" y="214" width="28" height="20" rx="4" fill="{acc}" fill-opacity=".8"/><rect x="42" y="250" width="70" height="8" rx="4" fill="{ink}" fill-opacity=".2"/><text x="138" y="266" font-family="Inter,Arial" font-size="9" font-weight="800" fill="{c1}" text-anchor="end">KNET</text></g>'
            # chart card
            f'<g class="drift" style="animation-delay:-5s"><rect x="390" y="330" width="180" height="110" rx="14" fill="#fff" stroke="{c1}" stroke-opacity=".2"/><text x="406" y="356" font-family="Inter,Arial" font-size="11" fill="{ink}" fill-opacity=".6">Today</text><text x="406" y="380" font-family="Inter,Arial" font-size="18" font-weight="800" fill="{c1}">1,284.500 KD</text>'
            + ''.join(f'<rect class="rise" style="animation-delay:-{i*0.5}s" x="{406+i*24}" y="{428-(30+((i*17)%34))}" width="14" height="{30+((i*17)%34)}" rx="3" fill="{acc}" fill-opacity=".8"/>' for i in range(6))
            + '</g>'
            f'<circle class="pulse" cx="300" cy="100" r="14" fill="{acc}" fill-opacity=".3"/><circle cx="300" cy="100" r="6" fill="{acc}"/>'
            f'<path class="dash" d="M300 100 Q300 130 286 150" stroke="{acc}" stroke-width="2" fill="none"/>'
            f'</svg>')
    write("possystemkuwait", "hero.svg", hero)


# ---------------------------------------------------------------- ERP SYSTEM KUWAIT
def erp():
    c1, c2, acc, ink = "#5B21B6", "#3F0F8F", "#34D399", "#140F2B"
    inner = ('<rect x="9" y="10" width="11" height="11" rx="3" fill="#fff"/><rect x="24" y="10" width="11" height="11" rx="3" fill="#fff" fill-opacity=".55"/>'
             '<rect x="9" y="25" width="11" height="11" rx="3" fill="#fff" fill-opacity=".55"/><rect x="24" y="25" width="11" height="11" rx="3" fill="#34D399"/>'
             '<path d="M20 15.5 H24 M14.5 21 V25 M29.5 21 V25 M20 30.5 H24" stroke="#fff" stroke-width="1.6" stroke-opacity=".9"/>')
    mark = badge("ge", c1, c2, inner)
    svg, w, h = wordmark("erpsystem", "kuwait", ink, c1, mark, 44)
    write("erpsystemkuwait", "logo.svg", svg)
    write("erpsystemkuwait", "logo-dark.svg", wordmark("erpsystem", "kuwait", "#ffffff", "#34D399", mark, 44)[0])
    write("erpsystemkuwait", "mark.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 46">{mark}</svg>')
    write("erpsystemkuwait", "favicon.svg", f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 44 46">{mark}</svg>')
    inner_logo, lw, lh = strip_outer(svg)
    deco = ''.join(f'<rect x="{960+(i%3)*60}" y="{100+(i//3)*60}" width="44" height="44" rx="10" fill="{acc}" fill-opacity="{0.15+ (i%4)*0.15}"/>' for i in range(6))
    write("erpsystemkuwait", "og.svg", og_svg("erpsystemkuwait", whiten(inner_logo), "ERP for Kuwait companies, explained", "How to choose · real costs · implementation · modules · cloud vs on-premise", "erpsystemkuwait.com", "#2A0B6B", "#5B21B6", acc, deco))
    mods = [(120, 120, "Sales"), (300, 90, "Inventory"), (480, 120, "Finance"), (120, 330, "HR"), (300, 360, "Purchase"), (480, 330, "CRM")]
    lines = ''.join(f'<path class="dash" d="M{x} {y} L300 225" stroke="{c1}" stroke-opacity=".35" stroke-width="2" fill="none"/>' for x, y, _ in mods)
    boxes = ''.join(f'<g class="drift" style="animation-delay:-{i*1.1}s"><rect x="{x-55}" y="{y-26}" width="110" height="52" rx="12" fill="#fff" stroke="{c1}" stroke-opacity=".2"/><rect x="{x-43}" y="{y-10}" width="20" height="20" rx="6" fill="{acc if i%2 else c1}" fill-opacity=".85"/><text x="{x-14}" y="{y+5}" font-family="Inter,Arial" font-size="13" font-weight="700" fill="{ink}">{t}</text></g>' for i, (x, y, t) in enumerate(mods))
    hero = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="600" height="480" aria-hidden="true">'
            f'<defs><linearGradient id="he" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>'
            f'{lines}'
            f'<g class="spin" style="animation-duration:40s"><circle cx="300" cy="225" r="92" fill="none" stroke="{c1}" stroke-opacity=".2" stroke-width="2" stroke-dasharray="6 12"/></g>'
            f'<circle cx="300" cy="225" r="66" fill="url(#he)"/>'
            f'<text x="300" y="220" font-family="Inter,Arial" font-size="12" font-weight="700" fill="#fff" fill-opacity=".8" text-anchor="middle">ONE DATABASE</text>'
            f'<text x="300" y="240" font-family="Inter,Arial" font-size="13" font-weight="800" fill="#fff" text-anchor="middle">Policies · Audit · AI</text>'
            f'<circle class="pulse" cx="300" cy="225" r="80" fill="{acc}" fill-opacity=".15"/>'
            f'{boxes}'
            f'<g class="drift" style="animation-delay:-2s"><rect x="400" y="410" width="180" height="60" rx="14" fill="#fff" stroke="{c1}" stroke-opacity=".2"/><text x="416" y="434" font-family="Inter,Arial" font-size="11" fill="{ink}" fill-opacity=".6">Auto-approved by policy</text><text x="416" y="456" font-family="Inter,Arial" font-size="16" font-weight="800" fill="{c1}">PO-2041 · 2,480 KD</text></g>'
            f'</svg>')
    write("erpsystemkuwait", "hero.svg", hero)


if __name__ == "__main__":
    knx(); smart(); pos(); erp()
    print("assets written")
