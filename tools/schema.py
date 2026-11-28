#!/usr/bin/env python3
"""Générateur de schémas SVG à gabarits, fond sombre, palette du site.

Usage :
    python tools/schema.py                 # génère tout assets/schemas/specs/*.json
    python tools/schema.py specs/x.json    # un seul
    python tools/schema.py --insert        # génère puis insère les images dans les chapitres

Un schéma = un petit fichier JSON (voir tools/SCHEMAS.md). Aucun chiffre n'est
inventé par le script : tout le texte vient de la spec, rédigée d'après le chapitre.
"""
import json, math, pathlib, re, sys
from xml.sax.saxutils import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPECS = ROOT / "assets" / "schemas" / "specs"
OUT = ROOT / "assets" / "schemas"

BG, BORDER, TXT, MUTED = "#1A1D23", "#2B3038", "#E9E7E3", "#A3A2A0"
ACC = {"turquoise": "#5EC7B7", "ambre": "#F5A04B", "bleu": "#6E8BFF", "corail": "#E58F77", "violet": "#B07BFF"}
CYCLE = list(ACC.values())
W = 760


def col(spec, i):
    a = spec.get("accent")
    if a in ACC:
        return ACC[a]
    return CYCLE[i % len(CYCLE)]


def wrap(text, size, width_px):
    n = max(6, int(width_px / (size * 0.56)))
    words, lines, cur = str(text).split(), [], ""
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) <= n:
            cur = (cur + " " + w) if cur else w
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines or [""]


def t(x, y, text, size=13, fill=TXT, anchor="start", weight="400", width=None, lh=1.3):
    """Texte (éventuellement multiligne) ; retourne (svg, hauteur)."""
    lines = wrap(text, size, width) if width else [str(text)]
    s = '<text x="%g" y="%g" font-size="%g" fill="%s" text-anchor="%s" font-weight="%s">' % (x, y, size, fill, anchor, weight)
    for k, l in enumerate(lines):
        s += '<tspan x="%g" dy="%g">%s</tspan>' % (x, 0 if k == 0 else size * lh, escape(l))
    return s + "</text>", len(lines) * size * lh


def frame(spec, body, h):
    head, hh = t(24, 34, spec.get("title", ""), 17, TXT, weight="600", width=W - 48)
    top = 34 + hh
    sub = ""
    if spec.get("subtitle"):
        sub, sh = t(24, top + 6, spec["subtitle"], 12.5, MUTED, width=W - 48)
        top += sh + 6
    return top, head + sub


def build(spec):
    kind = spec["type"]
    fn = globals()["T_" + kind]
    top, header = frame(spec, "", 0)
    body, h = fn(spec, top + 22)
    foot = ""
    if spec.get("source"):
        f, fh = t(24, h + 8, spec["source"], 11, MUTED, width=W - 48)
        foot = f
        h += 8 + fh
    h += 18
    alt = escape(spec.get("alt", spec.get("title", "")))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img" aria-label="%s" '
            'font-family="Inter, Segoe UI, Helvetica, Arial, sans-serif">'
            '<rect width="%d" height="%d" rx="14" fill="%s" stroke="%s"/>%s%s%s</svg>'
            % (W, h, alt, W, h, BG, BORDER, header, body, foot))


def arrow_defs():
    return ('<defs><marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
            '<path d="M0 0L10 5L0 10z" fill="%s"/></marker></defs>' % MUTED)


# ---------------------------------------------------------------- gabarits

def T_flow(s, y0):
    nodes = s["items"]; n = len(nodes)
    gap = 34; bw = (W - 48 - gap * (n - 1)) / n
    size = 12.5
    heights = []
    for it in nodes:
        _, th = t(0, 0, it.get("label", ""), 13.5, width=bw - 20)
        _, dh = t(0, 0, it.get("detail", ""), size, width=bw - 20) if it.get("detail") else ("", 0)
        heights.append(th + dh + 26)
    bh = max(heights)
    out = arrow_defs()
    for i, it in enumerate(nodes):
        x = 24 + i * (bw + gap); c = col(s, i)
        out += '<rect x="%g" y="%g" width="%g" height="%g" rx="10" fill="#20242c" stroke="%s" stroke-width="1.6"/>' % (x, y0, bw, bh, c)
        a, ah = t(x + bw / 2, y0 + 24, it.get("label", ""), 13.5, c, "middle", "600", bw - 20)
        out += a
        if it.get("detail"):
            d, _ = t(x + bw / 2, y0 + 24 + ah + 4, it["detail"], size, TXT, "middle", width=bw - 20)
            out += d
        if i < n - 1:
            out += '<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="1.8" marker-end="url(#ar)"/>' % (x + bw + 4, y0 + bh / 2, x + bw + gap - 4, y0 + bh / 2, MUTED)
    y = y0 + bh
    if s.get("note"):
        a, ah = t(24, y + 26, s["note"], 12.5, MUTED, width=W - 48); out += a; y += 26 + ah
    return out, y


def T_fork(s, y0):
    root = s["root"]; br = s["items"]; n = len(br)
    out = arrow_defs()
    rw, rh = 190, 56
    bw = (W - 48 - 190 - 60) if False else 330
    gapy = 14
    heights = []
    for it in br:
        _, th = t(0, 0, it["label"], 13.5, width=bw - 24)
        _, dh = t(0, 0, it.get("detail", ""), 12.5, width=bw - 24) if it.get("detail") else ("", 0)
        heights.append(th + dh + 26)
    total = sum(heights) + gapy * (n - 1)
    ry = y0 + total / 2 - rh / 2
    out += '<rect x="24" y="%g" width="%g" height="%g" rx="10" fill="#20242c" stroke="%s" stroke-width="1.6"/>' % (ry, rw, rh, TXT)
    a, _ = t(24 + rw / 2, ry + 24, root, 13.5, TXT, "middle", "600", rw - 16); out += a
    yy = y0
    for i, it in enumerate(br):
        c = col(s, i); h = heights[i]; x = W - 24 - bw
        out += '<rect x="%g" y="%g" width="%g" height="%g" rx="10" fill="#20242c" stroke="%s" stroke-width="1.6"/>' % (x, yy, bw, h, c)
        a, ah = t(x + 14, yy + 22, it["label"], 13.5, c, "start", "600", bw - 24); out += a
        if it.get("detail"):
            d, _ = t(x + 14, yy + 22 + ah + 2, it["detail"], 12.5, TXT, width=bw - 24); out += d
        out += '<path d="M%g %g C %g %g, %g %g, %g %g" fill="none" stroke="%s" stroke-width="1.8" marker-end="url(#ar)"/>' % (24 + rw + 4, ry + rh / 2, 24 + rw + 90, ry + rh / 2, x - 90, yy + h / 2, x - 4, yy + h / 2, MUTED)
        yy += h + gapy
    y = y0 + total
    if s.get("note"):
        a, ah = t(24, y + 26, s["note"], 12.5, MUTED, width=W - 48); out += a; y += 26 + ah
    return out, y


def T_cycle(s, y0):
    nodes = s["items"]; n = len(nodes)
    cx, cy, rx, ry = W / 2, y0 + 150, 230, 120
    out = arrow_defs()
    pts = []
    for i in range(n):
        a = -math.pi / 2 + 2 * math.pi * i / n
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    for i in range(n):
        x1, y1 = pts[i]; x2, y2 = pts[(i + 1) % n]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        k = 0.22
        qx, qy = mx + (mx - cx) * k, my + (my - cy) * k
        out += '<path d="M%g %g Q %g %g %g %g" fill="none" stroke="%s" stroke-width="1.8" marker-end="url(#ar)" opacity="0.9"/>' % (
            x1 + (x2 - x1) * 0.28, y1 + (y2 - y1) * 0.28, qx, qy, x2 - (x2 - x1) * 0.28, y2 - (y2 - y1) * 0.28, MUTED)
    for i, it in enumerate(nodes):
        x, y = pts[i]; c = col(s, i)
        lw = 170
        _, th = t(0, 0, it["label"], 13, width=lw - 16)
        h = th + 16
        out += '<rect x="%g" y="%g" width="%g" height="%g" rx="10" fill="#20242c" stroke="%s" stroke-width="1.6"/>' % (x - lw / 2, y - h / 2, lw, h, c)
        a, _ = t(x, y - h / 2 + 20, it["label"], 13, TXT, "middle", "600", lw - 16); out += a
    if s.get("center"):
        a, _ = t(cx, cy + 4, s["center"], 13, MUTED, "middle", width=170); out += a
    y = cy + ry + 50
    if s.get("note"):
        a, ah = t(24, y + 10, s["note"], 12.5, MUTED, width=W - 48); out += a; y += 10 + ah
    return out, y


def T_circles(s, y0):
    items = s["items"]; n = len(items)
    R = 150; cx = 190; base = y0 + 2 * R
    out = ""
    for i, it in enumerate(items):
        r = R * (1 - i / n * 0.82) if n > 1 else R
        r = R * (n - i) / n
        c = col(s, i)
        out += '<circle cx="%g" cy="%g" r="%g" fill="%s" fill-opacity="0.10" stroke="%s" stroke-width="1.8"/>' % (cx, base - r, r, c, c)
    ly = y0 + 10
    step = (2 * R - 10) / n
    for i, it in enumerate(items):
        r = R * (n - i) / n; c = col(s, i)
        ty = base - 2 * r + 14 if False else base - 2 * r
        ytxt = y0 + 24 + i * step * 1.0
        # fil de liaison du sommet du cercle vers le texte
        out += '<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="1" stroke-dasharray="3 3" opacity="0.7"/>' % (cx, ty + 1, 400, ytxt - 4, c)
        a, ah = t(410, ytxt, it["label"], 14, c, "start", "600", W - 440); out += a
        if it.get("detail"):
            d, _ = t(410, ytxt + ah + 2, it["detail"], 12.5, TXT, width=W - 440); out += d
    y = base
    if s.get("note"):
        a, ah = t(24, y + 26, s["note"], 12.5, MUTED, width=W - 48); out += a; y += 26 + ah
    return out, y


def T_venn(s, y0):
    sets = s["items"]; n = len(sets)
    r = 125; cy = y0 + r + 10
    out = ""
    if n == 2:
        cxs = [W / 2 - 80, W / 2 + 80]; cys = [cy, cy]
    else:
        cxs = [W / 2 - 80, W / 2 + 80, W / 2]; cys = [cy, cy, cy + 130]
    for i in range(n):
        c = col(s, i)
        out += '<circle cx="%g" cy="%g" r="%g" fill="%s" fill-opacity="0.13" stroke="%s" stroke-width="1.8"/>' % (cxs[i], cys[i], r, c, c)
    for i, it in enumerate(sets):
        c = col(s, i)
        if n == 2:
            x = cxs[i] + (-62 if i == 0 else 62); y = cy - 8
        else:
            x = [cxs[0] - 50, cxs[1] + 50, cxs[2]][i]; y = [cy - 20, cy - 20, cys[2] + 78][i]
        a, ah = t(x, y, it["label"], 13.5, c, "middle", "600", 130); out += a
        if it.get("detail"):
            d, _ = t(x, y + ah + 2, it["detail"], 12, TXT, "middle", width=118); out += d
    if s.get("overlap"):
        oy = cy - 8 if n == 2 else cy + 40
        a, _ = t(W / 2, oy, s["overlap"], 12.5, TXT, "middle", "600", 100); out += a
    y = max(cys) + r
    if s.get("note"):
        a, ah = t(24, y + 26, s["note"], 12.5, MUTED, width=W - 48); out += a; y += 26 + ah
    return out, y


def T_timeline(s, y0):
    ev = s["items"]; n = len(ev)
    x0, x1 = 60, W - 60
    ly = y0 + 105
    out = '<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="2"/>' % (x0 - 20, ly, x1 + 20, ly, MUTED)
    bw = min(190, (x1 - x0) / max(1, n - 1) * 1.7) if n > 1 else 190
    for i, it in enumerate(ev):
        x = x0 + (x1 - x0) * (i / (n - 1) if n > 1 else 0.5); c = col(s, i)
        up = i % 2 == 0
        out += '<circle cx="%g" cy="%g" r="6" fill="%s"/>' % (x, ly, c)
        out += '<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="1"/>' % (x, ly + (-8 if up else 8), x, ly + (-30 if up else 30), c)
        bx = min(max(x, 24 + bw / 2), W - 24 - bw / 2)
        a, ah = t(bx, 0, it["label"], 13.5, c, "middle", "600", bw)
        d, dh = t(bx, 0, it.get("detail", ""), 12, TXT, "middle", width=bw) if it.get("detail") else ("", 0)
        tot = ah + dh + 4
        if up:
            ty = ly - 38 - tot + 14
        else:
            ty = ly + 50
        a, ah = t(bx, ty, it["label"], 13.5, c, "middle", "600", bw); out += a
        if it.get("detail"):
            d, _ = t(bx, ty + ah + 2, it["detail"], 12, TXT, "middle", width=bw); out += d
    y = ly + 115
    if s.get("note"):
        a, ah = t(24, y, s["note"], 12.5, MUTED, width=W - 48); out += a; y += ah
    return out, y


def T_bars(s, y0):
    it = s["items"]; vmax = float(s.get("max") or max(float(i["value"]) for i in it))
    lw, bx, bwmax = 250, 290, W - 290 - 90
    out = ""; y = y0
    for k, i in enumerate(it):
        c = col(s, k)
        a, ah = t(24, y + 15, i["label"], 13, TXT, width=lw - 10)
        rowh = max(30, ah + 8)
        w = bwmax * float(i["value"]) / vmax
        out += a
        out += '<rect x="%g" y="%g" width="%g" height="20" rx="4" fill="%s" fill-opacity="0.9"/>' % (bx, y + 2, max(w, 3), c)
        disp = i.get("display", "%g" % i["value"]) + (s.get("unit", "") if "display" not in i else "")
        v, _ = t(bx + w + 8, y + 17, disp, 13, c, weight="600"); out += v
        y += rowh + 8
    if s.get("note"):
        a, ah = t(24, y + 14, s["note"], 12.5, MUTED, width=W - 48); out += a; y += 14 + ah
    return out, y


def T_curve(s, y0):
    pts = s["items"]; n = len(pts)
    L, R, T_, B = 70, W - 40, y0 + 28, y0 + 238
    ys = [float(p["y"]) for p in pts]
    lo = float(s["ymin"]) if "ymin" in s else min(0, min(ys)); hi = float(s["ymax"]) if "ymax" in s else max(ys) * 1.1
    out = '<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s"/><line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s"/>' % (L, B, R, B, MUTED, L, T_, L, B, MUTED)
    if s.get("ylabel"):
        a, _ = t(L, T_ - 12, s["ylabel"], 11.5, MUTED); out += a
    for g in range(5):
        v = lo + (hi - lo) * g / 4; yy = B - (B - T_) * g / 4
        out += '<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-dasharray="2 4" opacity="0.5"/>' % (L, yy, R, yy, BORDER)
        a, _ = t(L - 8, yy + 4, "%g" % round(v, 1), 11, MUTED, "end"); out += a
    xy = []
    for i, p in enumerate(pts):
        x = L + (R - L) * (i / (n - 1) if n > 1 else 0.5)
        y = B - (B - T_) * (float(p["y"]) - lo) / (hi - lo)
        xy.append((x, y))
    c = col(s, 0)
    d = "M" + " L".join("%g %g" % p for p in xy)
    out += '<path d="%s" fill="none" stroke="%s" stroke-width="2.6" stroke-linejoin="round"/>' % (d, c)
    out += '<path d="%s L%g %g L%g %g z" fill="%s" fill-opacity="0.10"/>' % (d, xy[-1][0], B, xy[0][0], B, c)
    for i, (p, (x, y)) in enumerate(zip(pts, xy)):
        out += '<circle cx="%g" cy="%g" r="4.5" fill="%s"/>' % (x, y, c)
        a, _ = t(x, B + 18, p["x"], 11.5, MUTED, "middle", width=100); out += a
        if p.get("note"):
            up = (i % 2 == 0) or y > T_ + 60
            ny = y - 14 - 14 * (len(wrap(p["note"], 12, 150)) - 1) if up else y + 22
            bx = min(max(x, 24 + 75), W - 24 - 75)
            a, _ = t(bx, ny, p["note"], 12, ACC["ambre"], "middle", "600", 150); out += a
    y = B + 40
    if s.get("note"):
        a, ah = t(24, y + 8, s["note"], 12.5, MUTED, width=W - 48); out += a; y += 8 + ah
    return out, y


def T_hub(s, y0):
    sat = s["items"]; n = len(sat)
    cx, cy, rx, ry = W / 2, y0 + 150, 270, 118
    out = ""
    for i, it in enumerate(sat):
        a = -math.pi / 2 + 2 * math.pi * i / n
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a); c = col(s, i)
        out += '<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="1.4" opacity="0.8"/>' % (cx, cy, x, y, c)
    for i, it in enumerate(sat):
        a = -math.pi / 2 + 2 * math.pi * i / n
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a); c = col(s, i)
        lw = 150
        _, th = t(0, 0, it["label"], 12.5, width=lw - 14)
        _, dh = t(0, 0, it.get("detail", ""), 11.5, width=lw - 14) if it.get("detail") else ("", 0)
        h = th + dh + 18
        out += '<rect x="%g" y="%g" width="%g" height="%g" rx="9" fill="#20242c" stroke="%s" stroke-width="1.5"/>' % (x - lw / 2, y - h / 2, lw, h, c)
        a2, ah = t(x, y - h / 2 + 18, it["label"], 12.5, c, "middle", "600", lw - 14); out += a2
        if it.get("detail"):
            d, _ = t(x, y - h / 2 + 18 + ah + 1, it["detail"], 11.5, TXT, "middle", width=lw - 14); out += d
    out += '<circle cx="%g" cy="%g" r="52" fill="%s" fill-opacity="0.14" stroke="%s" stroke-width="2"/>' % (cx, cy, ACC["turquoise"], ACC["turquoise"])
    a, _ = t(cx, cy - 4 * (len(wrap(s["center"], 14, 90)) - 1) + 4, s["center"], 14, TXT, "middle", "600", 90); out += a
    y = cy + ry + 60
    if s.get("note"):
        a, ah = t(24, y, s["note"], 12.5, MUTED, width=W - 48); out += a; y += ah
    return out, y


def T_layers(s, y0):
    it = s["items"]; n = len(it)
    pw, ph, gap = 230, 62, 42
    cx = 210
    out = ""
    for i, e in enumerate(it):  # du haut vers le bas
        c = col(s, i); yy = y0 + i * (ph + gap) * 0.62 + 10
        x = cx
        pts = "%g,%g %g,%g %g,%g %g,%g" % (x, yy + ph / 2, x + pw / 2, yy, x + pw, yy + ph / 2, x + pw / 2, yy + ph)
        out += '<polygon points="%s" fill="%s" fill-opacity="0.18" stroke="%s" stroke-width="1.8"/>' % (pts, c, c)
        out += '<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="1" stroke-dasharray="3 3"/>' % (x + pw, yy + ph / 2, 520, yy + ph / 2, c)
        a, ah = t(530, yy + ph / 2 - 2, e["label"], 13.5, c, "start", "600", W - 560); out += a
        if e.get("detail"):
            d, _ = t(530, yy + ph / 2 - 2 + ah, e["detail"], 12, TXT, width=W - 560); out += d
    y = y0 + n * (ph + gap) * 0.62 + ph
    if s.get("note"):
        a, ah = t(24, y + 10, s["note"], 12.5, MUTED, width=W - 48); out += a; y += 10 + ah
    return out, y


# --------------------------------------------------------------- insertion

def insert(spec):
    ch = spec.get("chapter")
    if not ch:
        return
    p = ROOT / ch
    txt = p.read_text(encoding="utf-8")
    name = spec["name"]
    if "schemas/%s.svg" % name in txt:
        return
    rel = "../../assets/schemas/%s.svg" % name
    line = '![%s](<%s> "%s")\n\n' % (spec["alt"].replace("]", ")").replace("[", "("), rel, spec.get("caption", spec["title"]).replace('"', "'"))
    after = spec.get("before")
    lines = txt.split("\n")
    pos = None
    if after:
        for i, l in enumerate(lines):
            if l.startswith("#") and after.lower() in l.lower():
                pos = i
                break
    if pos is None:  # après le premier paragraphe qui suit le titre #
        i = 0
        while i < len(lines) and not lines[i].startswith("# "):
            i += 1
        i += 1
        seen = False
        while i < len(lines):
            if lines[i].strip() and not lines[i].startswith((">", "!", "#", "|")):
                seen = True
            elif seen and not lines[i].strip():
                break
            i += 1
        pos = i + 1
    lines.insert(pos, line.rstrip("\n") + "\n")
    p.write_text("\n".join(lines), encoding="utf-8")


def main(argv):
    do_insert = "--insert" in argv
    files = [pathlib.Path(a) for a in argv if not a.startswith("--")] or sorted(SPECS.glob("*.json"))
    for f in files:
        specs = json.loads(pathlib.Path(f).read_text(encoding="utf-8"))
        for s in (specs if isinstance(specs, list) else [specs]):
            (OUT / (s["name"] + ".svg")).write_text(build(s), encoding="utf-8")
            if do_insert:
                insert(s)
    print("ok", len(files), "fichier(s)")


if __name__ == "__main__":
    main(sys.argv[1:])
