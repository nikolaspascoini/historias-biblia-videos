# Estilo "Biblia Animada": 2D chapado, personagens com rosto, ceu quente, granulado,
# titulo fixo no topo (linha branca + linha vermelha) e legenda em Oswald.
# Exec'd nos globals do davi.py (usa cairo, math, random, W, H, hexc, ease, clamp).

FT_TITLE = f"{BASE}/fonts/Oswald-Bold.ttf"
RED = (232, 72, 58)
GOLD = (246, 196, 84)

SKIN = {"m": "#8a5a3c", "c": "#b07a52", "e": "#6e4430", "l": "#c9956b"}

def _rgb(h, a=1.0, k=1.0):
    c = hexc(h, a); return (c[0] * k, c[1] * k, c[2] * k, a)

def _fill(ctx, h, a=1.0, k=1.0):
    ctx.set_source_rgba(*_rgb(h, a, k)); ctx.fill()

def _ell(ctx, x, y, rx, ry, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()

def _rr(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()

def _capsule(ctx, x0, y0, x1, y1, w):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(w); ctx.move_to(x0, y0); ctx.line_to(x1, y1)

# ---------------------------------------------------------------- fundo
SKY2 = {
    "egito":   ["#3b1a14", "#7a2e1c", "#c4552c", "#e98a43", "#f6b464"],
    "sangue":  ["#1d0b0e", "#4a1418", "#8c2a22", "#c24a2c", "#e0773a"],
    "noite":   ["#070a18", "#0f1a33", "#1b2d4d", "#2a3f5f", "#3e5470"],
    "tempest": ["#0c1420", "#18283a", "#263c52", "#3a5468", "#516b7c"],
    "ouro":    ["#2a1a0e", "#5b3618", "#a1652a", "#d89a45", "#f2cd7a"],
    "verde":   ["#081614", "#0f2b28", "#1a423d", "#285a52", "#3d7468"],
}

def sky2(ctx, mood="egito", sun=None, sun_r=300, sun_col="#f6b25a", horizon=1350):
    cols = SKY2[mood]; g = cairo.LinearGradient(0, 0, 0, horizon)
    for i, c in enumerate(cols): g.add_color_stop_rgba(i / (len(cols) - 1), *hexc(c))
    ctx.set_source(g); ctx.rectangle(-60, -60, W + 120, H + 120); ctx.fill()
    if sun:
        x, y = sun
        gl = cairo.RadialGradient(x, y, sun_r * 0.8, x, y, sun_r * 2.4)
        gl.add_color_stop_rgba(0, *_rgb(sun_col, 0.35)); gl.add_color_stop_rgba(1, *_rgb(sun_col, 0))
        ctx.set_source(gl); ctx.arc(x, y, sun_r * 2.4, 0, 6.3); ctx.fill()
        ctx.arc(x, y, sun_r, 0, 6.3); _fill(ctx, sun_col, 0.95)

def pyramids(ctx, y=1350, a=1.0):
    for x, s, k in ((230, 520, 0.62), (760, 380, 0.72), (980, 240, 0.8)):
        ctx.move_to(x - s, y); ctx.line_to(x, y - s * 0.95); ctx.line_to(x + s, y); ctx.close_path(); _fill(ctx, "#c07a45", a, k)
        ctx.move_to(x, y - s * 0.95); ctx.line_to(x + s, y); ctx.line_to(x + s * 0.25, y); ctx.close_path(); _fill(ctx, "#7a4227", a * 0.55, k)

def palm(ctx, x, y, h, col="#2a1410", a=1.0, sway=0.0):
    ctx.set_source_rgba(*_rgb(col, a)); ctx.set_line_width(h * 0.05); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    tx, ty = x + h * 0.12 + sway * 20, y - h
    ctx.move_to(x, y); ctx.curve_to(x + h * 0.02, y - h * 0.5, tx - h * 0.05, ty + h * 0.3, tx, ty); ctx.stroke()
    for ang in (-2.7, -2.2, -1.6, -1.0, -0.45, 0.0):
        a2 = ang + sway * 0.1
        ex, ey = tx + math.cos(a2) * h * 0.45, ty + math.sin(a2) * h * 0.45 + h * 0.18
        ctx.move_to(tx, ty); ctx.curve_to(tx + math.cos(a2) * h * 0.2, ty + math.sin(a2) * h * 0.3 - h * 0.08,
                                          ex, ey - h * 0.08, ex, ey)
        ctx.set_line_width(h * 0.045); ctx.stroke()

def dunes(ctx, y=1350, col="#a8622f", a=1.0):
    for i, k in enumerate((0.95, 0.8, 0.65)):
        yy = y + i * 120; ctx.move_to(-50, H)
        for x in range(-50, W + 60, 30):
            ctx.line_to(x, yy + 35 * math.sin(x * 0.006 + i * 1.7) + 18 * math.sin(x * 0.017 + i))
        ctx.line_to(W + 60, H); ctx.close_path(); _fill(ctx, col, a, k)

def city(ctx, y=1350, col="#d8b98a", a=1.0, seed=4, n=14):
    rnd = random.Random(seed); x = -40
    while x < W + 40:
        w = rnd.uniform(90, 170); h = rnd.uniform(90, 260); k = rnd.uniform(0.75, 1.0)
        ctx.rectangle(x, y - h, w, h); _fill(ctx, col, a, k)
        ctx.rectangle(x + w * 0.72, y - h, w * 0.28, h); _fill(ctx, col, a * 0.5, k * 0.7)
        for _ in range(rnd.randint(1, 3)):
            wx, wy = x + rnd.uniform(10, w - 35), y - h + rnd.uniform(20, h - 40)
            ctx.rectangle(wx, wy, 18, 26); _fill(ctx, "#3a2418", a * 0.8)
        x += w - 6

def ground2(ctx, y=1500, col="#5a3220", a=1.0):
    g = cairo.LinearGradient(0, y, 0, H)
    g.add_color_stop_rgba(0, *_rgb(col, a)); g.add_color_stop_rgba(1, *_rgb(col, a, 0.45))
    ctx.set_source(g); ctx.rectangle(-60, y, W + 120, H - y + 60); ctx.fill()

def waves2(ctx, y, t, col="#1f4a5c", a=1.0, amp=28, layers=4):
    for i in range(layers):
        yy = y + i * 90; ph = t * (1.6 + i * 0.4) + i * 1.9; am = amp * (1 + i * 0.35)
        ctx.move_to(-60, H + 60)
        for x in range(-60, W + 80, 18):
            ctx.line_to(x, yy + am * math.sin(x * 0.011 + ph) + am * 0.4 * math.sin(x * 0.027 - ph))
        ctx.line_to(W + 60, H + 60); ctx.close_path(); _fill(ctx, col, a, 1 - i * 0.14)
        # cristas brancas
        ctx.set_source_rgba(0.85, 0.93, 0.95, 0.55 * a * (1 - i * 0.2)); ctx.set_line_width(7)
        for x in range(-60, W + 80, 140):
            px = x + (t * 60 * (i + 1)) % 140
            py = yy + am * math.sin(px * 0.011 + ph) + am * 0.4 * math.sin(px * 0.027 - ph)
            ctx.move_to(px - 30, py + 6); ctx.curve_to(px - 10, py - 12, px + 10, py - 12, px + 30, py + 4); ctx.stroke()

def boat(ctx, x, y, s, rock=0.0, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rock)
    ctx.move_to(-s, -s * 0.12); ctx.line_to(s, -s * 0.12); ctx.line_to(s * 0.75, s * 0.25); ctx.line_to(-s * 0.8, s * 0.25); ctx.close_path(); _fill(ctx, "#6b3f22", a)
    for i in range(3):
        ctx.rectangle(-s * 0.95 + i * 0.02 * s, -s * 0.05 + i * s * 0.09, s * 1.85, s * 0.025); _fill(ctx, "#3e2312", a)
    ctx.rectangle(-s * 0.03, -s * 1.3, s * 0.06, s * 1.2); _fill(ctx, "#3e2312", a)
    # vela listrada
    ctx.save(); ctx.move_to(-s * 0.6, -s * 1.2); ctx.line_to(s * 0.6, -s * 1.2); ctx.line_to(s * 0.5, -s * 0.35); ctx.line_to(-s * 0.5, -s * 0.35); ctx.close_path()
    ctx.clip(); ctx.rectangle(-s, -s * 1.3, 2 * s, s); _fill(ctx, "#e9e0cf", a)
    for i in range(-6, 7, 2):
        ctx.rectangle(i * s * 0.1, -s * 1.3, s * 0.1, s); _fill(ctx, "#b8392d", a)
    ctx.restore(); ctx.restore()

def grain(ctx, t, a=0.07, seed=0):
    rnd = random.Random(int(t * 12) + seed)
    for _ in range(900):
        x, y = rnd.uniform(0, W), rnd.uniform(0, H); v = rnd.random()
        ctx.set_source_rgba(v, v, v, a); ctx.rectangle(x, y, 3, 3); ctx.fill()

def vig2(ctx, a=0.6):
    g = cairo.RadialGradient(W / 2, H * 0.52, H * 0.22, W / 2, H * 0.52, H * 0.78)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0.05, 0.01, 0.0, a)
    ctx.set_source(g); ctx.rectangle(-60, -60, W + 120, H + 120); ctx.fill()

def embers(ctx, t, n=30, seed=7, col=(1, 0.75, 0.4), a=0.6):
    rnd = random.Random(seed)
    for _ in range(n):
        x0, sp, r, ph = rnd.uniform(0, W), rnd.uniform(30, 90), rnd.uniform(2, 5), rnd.uniform(0, 6.3)
        y = (rnd.uniform(0, H) - t * sp) % H; x = x0 + 25 * math.sin(t + ph)
        ctx.set_source_rgba(col[0], col[1], col[2], a * (0.4 + 0.6 * abs(math.sin(t * 2 + ph)))); ctx.arc(x, y, r, 0, 6.3); ctx.fill()

# ---------------------------------------------------------------- personagem
# pal: robe, robe2 (faixa), skin, hair, beard(None p/ sem barba), head ("cabelo"|"turbante"|"veu"|"farao"|"egipcio")
PALS = {
    "jonas":   dict(robe="#c4702e", robe2="#7a3d1b", skin="#7c4e33", hair="#1b120d", beard="#1b120d", head="cabelo"),
    "moises":  dict(robe="#efe7d6", robe2="#c9a04a", skin="#8a5a3c", hair="#1b120d", beard=None, head="egipcio"),
    "farao":   dict(robe="#f1ead8", robe2="#2f5fa8", skin="#9a6440", hair="#1b120d", beard=None, head="farao"),
    "escravo": dict(robe="#b88a5e", robe2="#6e4a2c", skin="#7c4e33", hair="#1b120d", beard="#1b120d", head="turbante", head_col="#3c6aa0"),
    "rute":    dict(robe="#e9dcc4", robe2="#a5452f", skin="#9a6440", hair="#1b120d", beard=None, head="veu", head_col="#f4efe4"),
    "davi":    dict(robe="#c99a5a", robe2="#6b3d1d", skin="#9a6440", hair="#3a2112", beard=None, head="cabelo"),
    "jesus":   dict(robe="#f2ede2", robe2="#a3332a", skin="#9a6440", hair="#3a2112", beard="#3a2112", head="longo"),
    "gaspar":  dict(robe="#2f7a5a", robe2="#e3b54a", skin="#c08a62", hair="#5a3a22", beard="#5a3a22", head="coroa", head_col="#e9e0cf"),
    "melchior":dict(robe="#6b3f8c", robe2="#e3b54a", skin="#b07a52", hair="#e6e1d6", beard="#e6e1d6", head="coroa", head_col="#d9c9a8"),
    "baltasar":dict(robe="#2c5592", robe2="#e3b54a", skin="#5a3624", hair="#140d09", beard="#140d09", head="coroa", head_col="#b8392d"),
    "maria":   dict(robe="#e9dcc4", robe2="#2f5fa8", skin="#a06a44", hair="#1b120d", beard=None, head="veu", head_col="#3a6bb0"),
    "velho":   dict(robe="#7a5a8c", robe2="#d6b25a", skin="#8a5a3c", hair="#e6e1d6", beard="#e6e1d6", head="turbante", head_col="#e6e1d6"),
}
BROWS = {"neutro": (0.0, 0.0), "triste": (0.35, -0.1), "bravo": (-0.4, 0.05), "medo": (0.45, -0.25), "feliz": (0.1, -0.15), "fe": (0.15, -0.05)}

def face(ctx, x, y, r, pal, mood="neutro", look=0.0, blink=False, mouth_open=0.0):
    sk = pal["skin"]
    # cabeca + sombra metade direita
    _ell(ctx, x, y, r, r * 1.1); _fill(ctx, sk)
    ctx.save(); _ell(ctx, x, y, r, r * 1.1); ctx.clip(); ctx.rectangle(x + r * 0.15, y - 2 * r, 2 * r, 4 * r); _fill(ctx, "#000000", 0.16); ctx.restore()
    # orelhas
    for sx in (-1, 1):
        _ell(ctx, x + sx * r * 0.98, y + r * 0.08, r * 0.17, r * 0.24); _fill(ctx, sk, 1, 0.9)
    # barba
    if pal.get("beard"):
        ctx.move_to(x - r * 0.98, y - r * 0.05)
        ctx.curve_to(x - r * 1.05, y + r * 0.9, x - r * 0.4, y + r * 1.45, x, y + r * 1.42)
        ctx.curve_to(x + r * 0.4, y + r * 1.45, x + r * 1.05, y + r * 0.9, x + r * 0.98, y - r * 0.05)
        ctx.line_to(x + r * 0.7, y + r * 0.2); ctx.curve_to(x + r * 0.4, y + r * 0.35, x - r * 0.4, y + r * 0.35, x - r * 0.7, y + r * 0.2)
        ctx.close_path(); _fill(ctx, pal["beard"])
    # olhos
    ey = y - r * 0.02
    for sx in (-1, 1):
        ex = x + sx * r * 0.38
        if blink:
            ctx.set_source_rgba(0.08, 0.05, 0.04, 1); ctx.set_line_width(r * 0.07); ctx.move_to(ex - r * 0.17, ey); ctx.line_to(ex + r * 0.17, ey); ctx.stroke()
        else:
            _ell(ctx, ex, ey, r * 0.2, r * 0.17 * (1.25 if mood == "medo" else 1)); _fill(ctx, "#f7f1e6")
            _ell(ctx, ex + look * r * 0.07, ey + r * 0.01, r * 0.09, r * 0.1); _fill(ctx, "#1a0f0a")
            _ell(ctx, ex + look * r * 0.07 + r * 0.03, ey - r * 0.03, r * 0.025, r * 0.025); _fill(ctx, "#ffffff")
        # sobrancelha
        tilt, lift = BROWS.get(mood, (0, 0))
        bx0, bx1 = ex - r * 0.24, ex + r * 0.22
        by0 = ey - r * 0.27 + lift * r + (tilt * r * 0.25 if sx < 0 else -tilt * r * 0.25) * -1
        by1 = ey - r * 0.27 + lift * r + (-tilt * r * 0.25 if sx < 0 else tilt * r * 0.25) * -1
        if sx > 0: bx0, bx1, by0, by1 = ex - r * 0.22, ex + r * 0.24, by1, by0
        ctx.set_source_rgba(*_rgb(pal["hair"] if pal["hair"] != "#e6e1d6" else "#9c958a")); ctx.set_line_width(r * 0.11); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(bx0, by0 if sx < 0 else by1); ctx.line_to(bx1, by1 if sx < 0 else by0); ctx.stroke()
    # nariz
    ctx.set_source_rgba(0, 0, 0, 0.22); ctx.set_line_width(r * 0.07)
    ctx.move_to(x + r * 0.02, y + r * 0.1); ctx.curve_to(x + r * 0.14, y + r * 0.32, x + r * 0.02, y + r * 0.4, x - r * 0.08, y + r * 0.38); ctx.stroke()
    # boca
    my = y + r * 0.62
    if mouth_open > 0.05:
        _ell(ctx, x, my, r * 0.17, r * 0.06 + r * 0.14 * mouth_open); _fill(ctx, "#3a120e")
    else:
        curve = {"feliz": 0.12, "fe": 0.06, "triste": -0.1, "medo": -0.06, "bravo": -0.08}.get(mood, 0.0)
        ctx.set_source_rgba(0.22, 0.07, 0.05, 1); ctx.set_line_width(r * 0.07)
        ctx.move_to(x - r * 0.2, my); ctx.curve_to(x - r * 0.08, my + curve * r, x + r * 0.08, my + curve * r, x + r * 0.2, my); ctx.stroke()
    # cabelo / cabeca
    hd = pal["head"]
    if hd == "cabelo":
        rnd = random.Random(9)
        for i in range(16):
            ang = math.pi + (i / 15) * math.pi
            cx, cy = x + math.cos(ang) * r * 0.95, y - r * 0.15 + math.sin(ang) * r * 1.0
            ctx.arc(cx, cy, r * rnd.uniform(0.24, 0.32), 0, 6.3); _fill(ctx, pal["hair"])
        _ell(ctx, x, y - r * 0.72, r * 0.9, r * 0.42); _fill(ctx, pal["hair"])
    elif hd == "longo":
        ctx.move_to(x - r * 1.05, y + r * 0.9); ctx.curve_to(x - r * 1.3, y - r * 2.05, x + r * 1.3, y - r * 2.05, x + r * 1.05, y + r * 0.9)
        ctx.line_to(x + r * 0.8, y + r * 0.2); ctx.curve_to(x + r * 0.7, y - r * 0.55, x - r * 0.7, y - r * 0.55, x - r * 0.8, y + r * 0.2); ctx.close_path(); _fill(ctx, pal["hair"])
    elif hd == "coroa":
        _ell(ctx, x, y - r * 0.62, r * 1.08, r * 0.58); _fill(ctx, pal.get("head_col", "#e9e0cf"))
        ctx.move_to(x - r * 0.8, y - r * 0.95)
        for i, (px, py) in enumerate(((-0.8, -1.65), (-0.45, -1.2), (-0.15, -1.85), (0.15, -1.2), (0.45, -1.85), (0.8, -1.2), (0.8, -0.95))):
            ctx.line_to(x + px * r, y + py * r)
        ctx.close_path(); _fill(ctx, "#e8b23e")
        ctx.rectangle(x - r * 0.8, y - r * 1.12, r * 1.6, r * 0.18); _fill(ctx, "#b37a1e")
        for px in (-0.5, 0.0, 0.5):
            ctx.arc(x + px * r, y - r * 1.03, r * 0.07, 0, 6.3); _fill(ctx, "#c8302a")
    elif hd in ("turbante", "veu"):
        col = pal.get("head_col", "#e9e0cf")
        if hd == "veu":
            ctx.move_to(x - r * 1.5, y + r * 2.1); ctx.curve_to(x - r * 1.7, y - r * 2.45, x + r * 1.7, y - r * 2.45, x + r * 1.5, y + r * 2.1)
            ctx.line_to(x + r * 0.95, y + r * 1.2); ctx.curve_to(x + r * 0.95, y - r * 1.25, x - r * 0.95, y - r * 1.25, x - r * 0.95, y + r * 1.2); ctx.close_path(); _fill(ctx, col)
            ctx.move_to(x + r * 0.2, y - r * 1.25); ctx.curve_to(x + r * 1.2, y - r * 1.0, x + r * 1.3, y + r * 0.5, x + r * 1.5, y + r * 2.1); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(r * 0.08); ctx.stroke()
            ctx.move_to(x - r * 0.88, y + r * 0.1); ctx.curve_to(x - r * 0.6, y - r * 0.45, x + r * 0.6, y - r * 0.45, x + r * 0.88, y + r * 0.1)
            ctx.set_source_rgba(*_rgb(pal["hair"])); ctx.set_line_width(r * 0.22); ctx.stroke()
        else:
            _ell(ctx, x, y - r * 0.62, r * 1.08, r * 0.58); _fill(ctx, col)
            for k in range(3):
                ctx.set_source_rgba(0, 0, 0, 0.13); ctx.set_line_width(r * 0.06)
                ctx.move_to(x - r * 1.0, y - r * (0.45 + k * 0.22)); ctx.curve_to(x - r * 0.3, y - r * (0.75 + k * 0.2), x + r * 0.3, y - r * (0.35 + k * 0.2), x + r * 1.0, y - r * (0.6 + k * 0.22)); ctx.stroke()
    elif hd == "egipcio":
        col = "#f4efe4"
        ctx.move_to(x - r * 1.15, y + r * 0.9); ctx.curve_to(x - r * 1.35, y - r * 2.1, x + r * 1.35, y - r * 2.1, x + r * 1.15, y + r * 0.9)
        ctx.line_to(x + r * 0.9, y + r * 0.2); ctx.curve_to(x + r * 0.85, y - r * 0.6, x - r * 0.85, y - r * 0.6, x - r * 0.9, y + r * 0.2); ctx.close_path(); _fill(ctx, col)
        ctx.move_to(x - r * 0.95, y - r * 0.35); ctx.curve_to(x - r * 0.4, y - r * 0.6, x + r * 0.4, y - r * 0.6, x + r * 0.95, y - r * 0.35)
        ctx.set_source_rgba(*_rgb("#c9a04a")); ctx.set_line_width(r * 0.13); ctx.stroke()
    elif hd == "farao":
        # nemes listrado + coroa vermelha/branca
        ctx.save()
        ctx.move_to(x - r * 1.35, y + r * 1.3); ctx.curve_to(x - r * 1.35, y - r * 2.2, x + r * 1.35, y - r * 2.2, x + r * 1.35, y + r * 1.3)
        ctx.line_to(x + r * 0.9, y + r * 0.4); ctx.curve_to(x + r * 0.85, y - r * 0.55, x - r * 0.85, y - r * 0.55, x - r * 0.9, y + r * 0.4); ctx.close_path()
        ctx.clip(); ctx.rectangle(x - 2 * r, y - 2 * r, 4 * r, 4 * r); _fill(ctx, "#e7b94a")
        for i in range(-8, 9, 2):
            ctx.rectangle(x - 2 * r, y + i * r * 0.13, 4 * r, r * 0.13); _fill(ctx, "#2f5fa8")
        ctx.restore()
        ctx.move_to(x - r * 0.75, y - r * 0.6); ctx.line_to(x + r * 0.75, y - r * 0.6); ctx.line_to(x + r * 0.5, y - r * 1.5); ctx.line_to(x - r * 0.5, y - r * 1.5); ctx.close_path(); _fill(ctx, "#b8392d")
        _ell(ctx, x, y - r * 1.85, r * 0.35, r * 0.75); _fill(ctx, "#f2ede2")
        ctx.set_source_rgba(*_rgb("#c9a04a")); ctx.set_line_width(r * 0.1); ctx.move_to(x - r * 0.15, y - r * 0.9); ctx.curve_to(x + r * 0.4, y - r * 1.3, x + r * 0.2, y - r * 2.1, x + r * 0.6, y - r * 2.3); ctx.stroke()
        # olho delineado
        ctx.set_source_rgba(0.05, 0.03, 0.03, 1); ctx.set_line_width(r * 0.05)
        for sx in (-1, 1):
            ctx.move_to(x + sx * r * 0.18, ey - r * 0.02); ctx.line_to(x + sx * r * 0.66, ey - r * 0.1); ctx.stroke()


def _limb(ctx, p0, p1, p2, w, pal):
    ctx.set_source_rgba(*_rgb(pal["robe"], 1, 0.9)); _capsule(ctx, p0[0], p0[1], p1[0], p1[1], w); ctx.stroke()
    _capsule(ctx, p1[0], p1[1], p2[0], p2[1], w * 0.86); ctx.stroke()

def _hand(ctx, p, w, pal):
    ctx.arc(p[0], p[1], w * 0.46, 0, 6.3); _fill(ctx, pal["skin"])

# braco direito: (cotovelo, mao) em unidades de h relativos ao ombro (x p/ fora). "C" = mao no peito, "F" = mao no rosto
ARMS = {
    "pe":         ((0.035, 0.15), (0.045, 0.3)),
    "bracos":     ((0.13, -0.1), (0.2, -0.28)),
    "aponta":     ((0.14, 0.0), (0.3, -0.05)),
    "ora":        ((0.07, 0.14), "C"),
    "maos_rosto": ((0.07, 0.14), "F"),
    "segura":     ((0.06, 0.14), (0.13, 0.2)),
    "abraca":     ((0.08, 0.12), (-0.04, 0.2)),
}
POSE_ARMS = {  # (direito, esquerdo)
    "pe": ("pe", "pe"), "ora": ("ora", "ora"), "ajoelha_ora": ("ora", "ora"), "ajoelha": ("pe", "pe"),
    "bracos": ("bracos", "bracos"), "aponta": ("aponta", "pe"), "maos_rosto": ("maos_rosto", "maos_rosto"),
    "cai": ("aponta", "bracos"), "segura": ("segura", "pe"), "abraca": ("abraca", "abraca"),
}

def figure(ctx, x, y, h, who="jonas", pose="pe", mood="neutro", t=0.0, look=0.0, talk=0.0, flip=1, a=1.0, pal=None, shadow=True):
    """Personagem ~h px de altura, pes em y. poses: pe, ora, bracos, aponta, ajoelha, ajoelha_ora, cai, maos_rosto, segura, abraca"""
    pal = pal or PALS[who]
    ctx.save(); ctx.translate(x, y); ctx.scale(flip, 1)
    if a < 1: ctx.push_group()
    if shadow:
        _ell(ctx, 0, 0, h * 0.26, h * 0.035); ctx.set_source_rgba(0, 0, 0, 0.28); ctx.fill()
    breathe = math.sin(t * 2.2) * h * 0.005
    kneel = pose.startswith("ajoelha")
    r = h * 0.115
    bodyH = h * (0.5 if kneel else 0.66)
    top = -bodyH - breathe
    sw = h * 0.34; hemW = h * (0.5 if kneel else 0.4)
    if not kneel:
        for sx in (-1, 1):
            _ell(ctx, sx * h * 0.075, -h * 0.012, h * 0.065, h * 0.026); _fill(ctx, "#2a1710")
    # tunica (sino)
    ctx.move_to(-sw / 2, top + h * 0.05)
    ctx.curve_to(-sw * 0.58, top + bodyH * 0.45, -hemW * 0.5, -bodyH * 0.2, -hemW / 2, -h * (0.0 if kneel else 0.025))
    ctx.curve_to(-hemW * 0.2, h * 0.01, hemW * 0.2, h * 0.01, hemW / 2, -h * (0.0 if kneel else 0.025))
    ctx.curve_to(hemW * 0.5, -bodyH * 0.2, sw * 0.58, top + bodyH * 0.45, sw / 2, top + h * 0.05)
    ctx.curve_to(sw * 0.42, top - h * 0.015, -sw * 0.42, top - h * 0.015, -sw / 2, top + h * 0.05); ctx.close_path()
    ctx.save(); ctx.clip_preserve(); _fill(ctx, pal["robe"])
    ctx.rectangle(sw * 0.1, top - h * 0.1, h, h * 1.2); _fill(ctx, "#000000", 0.13)
    ctx.move_to(-sw * 0.5, top + h * 0.02); ctx.line_to(-sw * 0.3, top); ctx.line_to(sw * 0.6, top + bodyH * 0.42); ctx.line_to(sw * 0.6, top + bodyH * 0.55); ctx.close_path(); _fill(ctx, pal["robe2"], 0.92)
    ctx.rectangle(-h, top + bodyH * (0.48 if not kneel else 0.55), 2 * h, h * 0.045); _fill(ctx, pal["robe2"], 1, 0.8)
    ctx.set_source_rgba(0, 0, 0, 0.11); ctx.set_line_width(h * 0.007)
    for fx in (-0.28, -0.05, 0.2):
        ctx.move_to(fx * hemW * 0.8, top + bodyH * 0.6); ctx.curve_to(fx * hemW, top + bodyH * 0.8, fx * hemW * 1.2, -h * 0.05, fx * hemW * 1.25, -h * 0.02); ctx.stroke()
    ctx.restore()
    ctx.rectangle(-r * 0.32, top - r * 0.35, r * 0.64, r * 0.55); _fill(ctx, pal["skin"], 1, 0.82)
    hy = top - r * 0.95
    aw = h * 0.088
    sway = math.sin(t * 1.7) * h * 0.006
    right, left = POSE_ARMS.get(pose, ("pe", "pe"))
    sh = {1: (sw * 0.4, top + h * 0.065), -1: (-sw * 0.4, top + h * 0.065)}
    pts = {}
    for side, key in ((1, right), (-1, left)):
        el, hd = ARMS[key]; s = sh[side]
        e = (s[0] + side * el[0] * h, s[1] + el[1] * h + sway * side)
        if hd == "C": hp = (side * aw * 0.25, top + h * 0.13)
        elif hd == "F": hp = (side * r * 0.55, hy + r * 0.35)
        else: hp = (s[0] + side * hd[0] * h, s[1] + hd[1] * h + sway * side * 2)
        pts[side] = (s, e, hp, hd)
    behind = pose in ("bracos", "cai")
    def draw_arms():
        for side in (1, -1):
            s, e, hp, hd = pts[side]
            _limb(ctx, s, e, hp, aw, pal)
            if hd not in ("C", "F"): _hand(ctx, hp, aw, pal)
    if behind: draw_arms()
    face(ctx, 0, hy, r, pal, mood, look * flip, blink=(t % 3.7) < 0.12, mouth_open=talk * abs(math.sin(t * 11)))
    if not behind: draw_arms()
    if right == "ora" or right == "maos_rosto":
        if right == "ora":
            _ell(ctx, 0, top + h * 0.12, aw * 0.42, aw * 0.72); _fill(ctx, pal["skin"])
        else:
            for side in (1, -1):
                _ell(ctx, pts[side][2][0], pts[side][2][1], aw * 0.45, aw * 0.55); _fill(ctx, pal["skin"])
    if a < 1:
        ctx.pop_group_to_source(); ctx.paint_with_alpha(a)
    ctx.restore()

# ---------------------------------------------------------------- objetos
def beam(ctx, x, top, bottom, w0, w1, t, a=0.35, col=(1, 0.95, 0.78)):
    g = cairo.LinearGradient(0, top, 0, bottom); al = a * (0.85 + 0.15 * math.sin(t * 2))
    g.add_color_stop_rgba(0, col[0], col[1], col[2], al); g.add_color_stop_rgba(1, col[0], col[1], col[2], al * 0.15)
    ctx.move_to(x - w0 / 2, top); ctx.line_to(x + w0 / 2, top); ctx.line_to(x + w1 / 2, bottom); ctx.line_to(x - w1 / 2, bottom); ctx.close_path()
    ctx.set_source(g); ctx.fill()

def big_star(ctx, x, y, s, t, a=1.0):
    gl = cairo.RadialGradient(x, y, 0, x, y, s * 4)
    gl.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.55 * a); gl.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    ctx.set_source(gl); ctx.arc(x, y, s * 4, 0, 6.3); ctx.fill()
    k = 1 + 0.06 * math.sin(t * 4)
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * 0.15)
    for L, wdt in ((s * 2.6 * k, s * 0.22), (s * 1.4 * k, s * 0.16)):
        for i in range(4 if L > s * 2 else 4):
            ang = i * math.pi / 2 + (0 if L > s * 2 else math.pi / 4)
            ctx.move_to(0, 0); ctx.line_to(math.cos(ang - 0.5) * wdt, math.sin(ang - 0.5) * wdt)
            ctx.line_to(math.cos(ang) * L, math.sin(ang) * L); ctx.line_to(math.cos(ang + 0.5) * wdt, math.sin(ang + 0.5) * wdt); ctx.close_path()
            ctx.set_source_rgba(1, 0.96, 0.82, a); ctx.fill()
    ctx.restore()

def night_stars(ctx, t, n=90, seed=3, a=0.8, ymax=1200):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y, r, ph = rnd.uniform(0, W), rnd.uniform(0, ymax), rnd.uniform(1.5, 4), rnd.uniform(0, 6)
        ctx.set_source_rgba(1, 0.97, 0.88, a * (0.4 + 0.6 * abs(math.sin(t * 1.5 + ph)))); ctx.arc(x, y, r, 0, 6.3); ctx.fill()

def camel(ctx, x, y, s, col="#2a1510", t=0.0, flip=1, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(flip * s, s)
    ctx.set_source_rgba(*_rgb(col, a))
    st = math.sin(t * 4) * 0.06
    for lx, ph in ((-0.45, 0), (-0.3, 1), (0.3, 1), (0.45, 0)):
        ctx.set_line_width(0.08); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(lx, -0.55); ctx.line_to(lx + (st if ph else -st), 0); ctx.stroke()
    ctx.move_to(-0.6, -0.55); ctx.curve_to(-0.6, -0.8, -0.35, -0.8, -0.25, -0.95); ctx.curve_to(-0.1, -1.1, 0.1, -0.75, 0.2, -0.9)
    ctx.curve_to(0.3, -1.05, 0.45, -0.85, 0.5, -0.7); ctx.line_to(0.62, -0.75); ctx.curve_to(0.7, -1.1, 0.72, -1.35, 0.82, -1.38)
    ctx.line_to(0.98, -1.33); ctx.line_to(0.98, -1.26); ctx.line_to(0.85, -1.25); ctx.curve_to(0.8, -1.0, 0.75, -0.6, 0.55, -0.5)
    ctx.line_to(-0.55, -0.5); ctx.close_path(); ctx.fill()
    ctx.restore()

def rider(ctx, x, y, s, who, t=0.0, flip=1):
    """Mago montado no camelo (camelo em silhueta de perfil, mago de frente pequeno)."""
    camel(ctx, x, y, s, t=t, flip=flip)
    figure(ctx, x - flip * s * 0.05, y - s * 0.88, s * 0.95, who, "pe", "fe", t, shadow=False)

def chest(ctx, x, y, s, t, kind="ouro"):
    if kind == "ouro":
        _rr(ctx, x - s, y - s * 0.9, 2 * s, s * 0.9, s * 0.1); _fill(ctx, "#7a4a1e")
        ctx.save(); ctx.translate(x, y - s * 0.9); ctx.scale(1, 0.5); ctx.arc(0, 0, s, math.pi, 2 * math.pi); ctx.restore(); _fill(ctx, "#8e5822")
        for k in range(9):
            cx = x - s * 0.8 + k * s * 0.2; ctx.arc(cx, y - s * 0.95 - (k % 3) * s * 0.08, s * 0.14, 0, 6.3); _fill(ctx, "#f2c443")
        ctx.rectangle(x - s, y - s * 0.55, 2 * s, s * 0.1); _fill(ctx, "#e0a93a")
        glow = 0.4 + 0.2 * math.sin(t * 3)
        gl = cairo.RadialGradient(x, y - s, 0, x, y - s, s * 2.2); gl.add_color_stop_rgba(0, 1, 0.85, 0.4, glow); gl.add_color_stop_rgba(1, 1, 0.85, 0.4, 0)
        ctx.set_source(gl); ctx.arc(x, y - s, s * 2.2, 0, 6.3); ctx.fill()
    elif kind == "incenso":
        ctx.move_to(x - s * 0.7, y - s * 0.6); ctx.curve_to(x - s * 0.7, y, x + s * 0.7, y, x + s * 0.7, y - s * 0.6); ctx.close_path(); _fill(ctx, "#c9902e")
        ctx.rectangle(x - s * 0.15, y - s * 0.08, s * 0.3, s * 0.08); _fill(ctx, "#8c5f1c")
        for i in range(4):
            ph = t * 1.2 + i * 0.9; yy = y - s * 0.7 - ((t * 60 + i * 70) % (s * 3.2))
            ctx.set_source_rgba(0.95, 0.92, 0.9, 0.35 * (1 - (y - s * 0.7 - yy) / (s * 3.2)))
            ctx.arc(x + math.sin(ph) * s * 0.3, yy, s * (0.25 + 0.3 * (y - yy) / (s * 3.5)), 0, 6.3); ctx.fill()
    else:  # mirra
        ctx.move_to(x - s * 0.35, y); ctx.curve_to(x - s * 0.8, y - s * 0.6, x - s * 0.5, y - s * 1.1, x - s * 0.15, y - s * 1.2)
        ctx.line_to(x + s * 0.15, y - s * 1.2); ctx.curve_to(x + s * 0.5, y - s * 1.1, x + s * 0.8, y - s * 0.6, x + s * 0.35, y); ctx.close_path(); _fill(ctx, "#7e2f3a")
        ctx.rectangle(x - s * 0.2, y - s * 1.45, s * 0.4, s * 0.28); _fill(ctx, "#4c1c24")
        ctx.rectangle(x - s * 0.55, y - s * 0.75, s * 1.1, s * 0.1); _fill(ctx, "#e3b54a")

def manger(ctx, x, y, s, t):
    for sx in (-1, 1):
        ctx.set_source_rgba(*_rgb("#5a3a20")); ctx.set_line_width(s * 0.08); ctx.move_to(x + sx * s * 0.9, y); ctx.line_to(x - sx * s * 0.6, y - s * 0.9); ctx.stroke()
    ctx.move_to(x - s, y - s * 0.75); ctx.line_to(x + s, y - s * 0.75); ctx.line_to(x + s * 0.8, y - s * 0.3); ctx.line_to(x - s * 0.8, y - s * 0.3); ctx.close_path(); _fill(ctx, "#7a4f2a")
    for k in range(14):
        ctx.set_source_rgba(*_rgb("#e3b54a")); ctx.set_line_width(s * 0.03)
        px = x - s * 0.9 + k * s * 0.14; ctx.move_to(px, y - s * 0.72); ctx.line_to(px + s * 0.1 * math.sin(k), y - s * 0.92); ctx.stroke()
    _ell(ctx, x, y - s * 0.92, s * 0.45, s * 0.2); _fill(ctx, "#f4efe4")
    _ell(ctx, x - s * 0.32, y - s * 0.98, s * 0.17, s * 0.17); _fill(ctx, "#a06a44")
    ctx.set_source_rgba(0.1, 0.05, 0.03, 1); ctx.set_line_width(s * 0.02)
    for ex in (-0.38, -0.26):
        ctx.move_to(x + ex * s - s * 0.03, y - s * 0.99); ctx.line_to(x + ex * s + s * 0.03, y - s * 0.99); ctx.stroke()
    gl = cairo.RadialGradient(x, y - s, 0, x, y - s, s * 2.5); gl.add_color_stop_rgba(0, 1, 0.92, 0.6, 0.35); gl.add_color_stop_rgba(1, 1, 0.92, 0.6, 0)
    ctx.set_source(gl); ctx.arc(x, y - s, s * 2.5, 0, 6.3); ctx.fill()

def cross_sil(ctx, x, y, s, a=1.0, col="#1a0c0a"):
    ctx.rectangle(x - s * 0.06, y - s, s * 0.12, s); _fill(ctx, col, a)
    ctx.rectangle(x - s * 0.4, y - s * 0.78, s * 0.8, s * 0.11); _fill(ctx, col, a)

def qmark(ctx, x, y, s, a=1.0):
    ctx.select_font_face("Oswald", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); ctx.set_font_size(s)
    ctx.move_to(x - s * 0.25, y); ctx.text_path("?"); ctx.set_source_rgba(1, 1, 1, a); ctx.fill_preserve()
    ctx.set_source_rgba(0.1, 0.04, 0.03, a); ctx.set_line_width(s * 0.04); ctx.stroke()

def label(img, x, y, txt, t=9.0, size=54, col=(255, 255, 255)):
    if t < 0: return
    d = ImageDraw.Draw(img); f = tfont(int(size * (1 + 0.25 * (1 - ease(clamp(t / 0.2)))))); 
    d.text((x, y), txt.upper(), font=f, fill=col, anchor="mm", stroke_width=6, stroke_fill=(20, 8, 6))

# ---------------------------------------------------------------- texto
_tf = {}
def tfont(s, path=None):
    k = (s, path)
    if k not in _tf: _tf[k] = ImageFont.truetype(path or FT_TITLE, s)
    return _tf[k]

def title_block(img, l1, l2, serie=None, t=99.0, y=150):
    """Titulo fixo no topo: linha 1 branca, linha 2 vermelha e maior (como capa)."""
    d = ImageDraw.Draw(img)
    if serie:
        d.text((W / 2, y - 60), serie.upper(), font=tfont(34), fill=(235, 215, 190), anchor="mm")
    yy = y
    for txt, col, base in ((l1, (255, 255, 255), 96), (l2, RED, 124)):
        if not txt: continue
        for ln in txt.split("\n"):
            s = base
            while d.textlength(ln.upper(), font=tfont(s)) > W - 100 and s > 50: s -= 4
            pop = 1 + 0.18 * (1 - ease(clamp(t / 0.25)))
            f = tfont(int(s * pop))
            d.text((W / 2, yy + s * 0.5), ln.upper(), font=f, fill=col, anchor="mm", stroke_width=6, stroke_fill=(25, 10, 8))
            yy += s * 1.08
    return yy

def anim_caption(img, chunks, T, y=1560):
    cur = None
    for u, v, wt in chunks:
        if u <= T < v: cur = (u, v, wt); break
    if not cur: return
    u, v, wt = cur
    d = ImageDraw.Draw(img)
    pop = 1 + 0.12 * (1 - ease((T - u) / 0.1))
    f = tfont(int(84 * pop))
    words = [w.upper() for w, _, _ in wt]
    sp = d.textlength(" ", font=f); widths = [d.textlength(w, font=f) for w in words]
    lines = [list(range(len(words)))]
    if sum(widths) + sp * (len(words) - 1) > 960 and len(words) > 1:
        lines = [list(range(len(words) - 1)), [len(words) - 1]]
    yy = y - (len(lines) - 1) * 50
    for ln in lines:
        lw = sum(widths[i] for i in ln) + sp * (len(ln) - 1); x = W / 2 - lw / 2
        for i in ln:
            on = wt[i][1] <= T < wt[i][2] or (i == len(words) - 1 and T >= wt[i][2])
            d.text((x, yy), words[i], font=f, fill=GOLD if on else (255, 255, 255), anchor="lm", stroke_width=8, stroke_fill=(20, 8, 6))
            x += widths[i] + sp
        yy += 100
