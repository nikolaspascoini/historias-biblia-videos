# Templates de cena no estilo "Biblia Animada" (usa anim.py). Cada T_*() devolve f(ctx, t, D),
# opcionalmente com f.labels = [(x, y, texto, atraso, tamanho, cor)].

SKY2["aurora"] = ["#2a2f6b", "#7a5aa8", "#f08a5d", "#ffc97a", "#fff1c4"]
SKY2["ceu"] = ["#3a6ea8", "#5d8fc4", "#8fb6dc", "#c9dcef", "#f3ead0"]
PALS.update({
    "fiel":    dict(robe="#8a5a34", robe2="#4a2c18", skin="#9a6440", hair="#1b120d", beard="#1b120d", head="cabelo"),
    "fiel2":   dict(robe="#4f6d8c", robe2="#2a3c52", skin="#b07a52", hair="#3a2112", beard="#3a2112", head="cabelo"),
    "mulher":  dict(robe="#c97b5a", robe2="#7a3324", skin="#a06a44", hair="#1b120d", beard=None, head="veu", head_col="#e9dcc4"),
    "mulher2": dict(robe="#7c8f5a", robe2="#4a5a30", skin="#c08a62", hair="#3a2112", beard=None, head="veu", head_col="#d98a5a"),
    "crianca": dict(robe="#d6b25a", robe2="#8c6a2a", skin="#a06a44", hair="#1b120d", beard=None, head="cabelo"),
    "crianca2":dict(robe="#c4702e", robe2="#7a3d1b", skin="#b07a52", hair="#3a2112", beard=None, head="veu", head_col="#f2c6a8"),
    "padre":   dict(robe="#1f1a1e", robe2="#efe9dd", skin="#b07a52", hair="#2a1a10", beard=None, head="cabelo"),
    "bispo":   dict(robe="#b8392d", robe2="#e8b23e", skin="#c08a62", hair="#e6e1d6", beard="#e6e1d6", head="mitra"),
    "anjo":    dict(robe="#f6f1e6", robe2="#e8b23e", skin="#c08a62", hair="#c98a3a", beard=None, head="cabelo"),
    "paulo":   dict(robe="#7a4a2a", robe2="#d6b25a", skin="#9a6440", hair="#e6e1d6", beard="#e6e1d6", head="turbante", head_col="#a06a44"),
    "pedro":   dict(robe="#3d6a7a", robe2="#22404c", skin="#8a5a3c", hair="#6a6a6a", beard="#6a6a6a", head="cabelo"),
    "adao":    dict(robe="#a8783e", robe2="#6b4a20", skin="#8a5a3c", hair="#2a1a10", beard="#2a1a10", head="cabelo"),
    "eva":     dict(robe="#8fa05a", robe2="#5a6a30", skin="#a06a44", hair="#2a1a10", beard=None, head="longo"),
    "sombra":  dict(robe="#2a140e", robe2="#1a0c08", skin="#2a140e", hair="#120806", beard="#120806", head="cabelo"),
})

_face_orig = face
def face(ctx, x, y, r, pal, mood="neutro", look=0.0, blink=False, mouth_open=0.0):
    if pal.get("head") == "mitra":
        p2 = dict(pal, head="turbante", head_col="#f2ede2"); _face_orig(ctx, x, y, r, p2, mood, look, blink, mouth_open)
        ctx.move_to(x - r * 0.85, y - r * 0.75); ctx.line_to(x - r * 0.7, y - r * 2.1); ctx.line_to(x, y - r * 2.6); ctx.line_to(x + r * 0.7, y - r * 2.1); ctx.line_to(x + r * 0.85, y - r * 0.75); ctx.close_path(); _fill(ctx, "#f2ede2")
        ctx.rectangle(x - r * 0.12, y - r * 2.4, r * 0.24, r * 1.6); _fill(ctx, "#e8b23e")
        ctx.rectangle(x - r * 0.5, y - r * 1.75, r * 1.0, r * 0.2); _fill(ctx, "#e8b23e")
        return
    _face_orig(ctx, x, y, r, pal, mood, look, blink, mouth_open)

# ---------------------------------------------------------------- pecas
def halo(ctx, x, y, r, t, a=1.0):
    gl = cairo.RadialGradient(x, y, r * 0.3, x, y, r * 1.6)
    gl.add_color_stop_rgba(0, 1, 0.92, 0.6, 0.55 * a); gl.add_color_stop_rgba(1, 1, 0.92, 0.6, 0)
    ctx.set_source(gl); ctx.arc(x, y, r * 1.6, 0, 6.3); ctx.fill()
    ctx.set_source_rgba(1, 0.86, 0.45, 0.85 * a); ctx.set_line_width(r * 0.08); ctx.arc(x, y, r, 0, 6.3); ctx.stroke()

def person(ctx, x, y, h, who, pose="pe", mood="neutro", t=0.0, **k):
    """figura com aureola p/ jesus/maria/anjo e asas p/ anjo"""
    if who == "anjo":
        for sx in (-1, 1):
            ctx.save(); ctx.translate(x + sx * h * 0.12, y - h * 0.6); ctx.scale(sx, 1); ctx.rotate(-0.25 + 0.06 * math.sin(t * 3))
            ctx.move_to(0, 0); ctx.curve_to(h * 0.25, -h * 0.35, h * 0.55, -h * 0.25, h * 0.5, h * 0.05)
            ctx.curve_to(h * 0.4, h * 0.02, h * 0.35, h * 0.12, h * 0.25, h * 0.1); ctx.curve_to(h * 0.15, h * 0.2, h * 0.08, h * 0.12, 0, h * 0.1); ctx.close_path()
            _fill(ctx, "#fbf6ea"); ctx.restore()
    if who in ("jesus", "maria", "anjo"):
        halo(ctx, x, y - h * (0.66 + 0.115 * 0.95) - h * 0.01, h * 0.15, t)
    figure(ctx, x, y, h, who, pose, mood, t, **k)

def moon(ctx, x, y, r):
    gl = cairo.RadialGradient(x, y, r, x, y, r * 3); gl.add_color_stop_rgba(0, 1, 0.96, 0.85, 0.3); gl.add_color_stop_rgba(1, 1, 0.96, 0.85, 0)
    ctx.set_source(gl); ctx.arc(x, y, r * 3, 0, 6.3); ctx.fill()
    ctx.arc(x, y, r, 0, 6.3); _fill(ctx, "#f4ecd2")
    for dx, dy, rr in ((-0.3, -0.2, 0.18), (0.25, 0.3, 0.12), (0.1, -0.4, 0.08)):
        ctx.arc(x + dx * r, y + dy * r, rr * r, 0, 6.3); _fill(ctx, "#d9cfb0")

def hills2(ctx, y, cols=("#2b2440", "#1f1a30", "#151022")):
    for i, c in enumerate(cols):
        yy = y + i * 110; ctx.move_to(-60, H + 60)
        for x in range(-60, W + 80, 30):
            ctx.line_to(x, yy - 70 * math.sin(x * 0.004 + i * 2.1) - 30 * math.sin(x * 0.011 + i))
        ctx.line_to(W + 60, H + 60); ctx.close_path(); _fill(ctx, c)

def house2(ctx, x, y, s, lit=1.0, col="#c9a27a"):
    ctx.rectangle(x - s * 0.5, y - s * 0.6, s, s * 0.6); _fill(ctx, col)
    ctx.rectangle(x + s * 0.15, y - s * 0.6, s * 0.35, s * 0.6); _fill(ctx, "#000000", 0.15)
    ctx.move_to(x - s * 0.62, y - s * 0.58); ctx.line_to(x, y - s * 1.0); ctx.line_to(x + s * 0.62, y - s * 0.58); ctx.close_path(); _fill(ctx, "#8c3a26")
    for wx in (-0.3, 0.18):
        ctx.rectangle(x + wx * s, y - s * 0.45, s * 0.14, s * 0.14); ctx.set_source_rgba(1, 0.84, 0.45, 0.25 + 0.75 * lit); ctx.fill()
    _rr(ctx, x - s * 0.08, y - s * 0.3, s * 0.16, s * 0.3, s * 0.03); _fill(ctx, "#5a3220")

def church(ctx, x, y, s, t):
    ctx.rectangle(x - s * 0.5, y - s * 0.7, s, s * 0.7); _fill(ctx, "#e6d6b8")
    ctx.rectangle(x + s * 0.15, y - s * 0.7, s * 0.35, s * 0.7); _fill(ctx, "#000000", 0.12)
    ctx.move_to(x - s * 0.6, y - s * 0.68); ctx.line_to(x, y - s * 1.05); ctx.line_to(x + s * 0.6, y - s * 0.68); ctx.close_path(); _fill(ctx, "#9c4a2e")
    ctx.rectangle(x - s * 0.15, y - s * 1.55, s * 0.3, s * 0.6); _fill(ctx, "#e6d6b8")
    ctx.move_to(x - s * 0.2, y - s * 1.53); ctx.line_to(x, y - s * 1.8); ctx.line_to(x + s * 0.2, y - s * 1.53); ctx.close_path(); _fill(ctx, "#9c4a2e")
    ctx.rectangle(x - s * 0.02, y - s * 2.05, s * 0.04, s * 0.26); _fill(ctx, "#e8b23e"); ctx.rectangle(x - s * 0.09, y - s * 1.97, s * 0.18, s * 0.04); _fill(ctx, "#e8b23e")
    ctx.arc(x, y - s * 1.3, s * 0.07, 0, 6.3); _fill(ctx, "#5a3220")
    ctx.move_to(x - s * 0.13, y); ctx.line_to(x - s * 0.13, y - s * 0.25); ctx.arc(x, y - s * 0.25, s * 0.13, math.pi, 0); ctx.line_to(x + s * 0.13, y); ctx.close_path()
    ctx.set_source_rgba(1, 0.82, 0.45, 0.85 + 0.1 * math.sin(t * 3)); ctx.fill()

def table(ctx, x, y, w, papers=6, t=0.0, fly=0.0):
    ctx.rectangle(x - w / 2, y - w * 0.32, w, w * 0.06); _fill(ctx, "#6b4022")
    for sx in (-0.42, 0.42): ctx.rectangle(x + sx * w - 8, y - w * 0.27, 16, w * 0.27); _fill(ctx, "#4a2a14")
    rnd = random.Random(4)
    for i in range(papers):
        px, rot = x + rnd.uniform(-0.4, 0.4) * w, rnd.uniform(-0.4, 0.4)
        py = y - w * 0.34 - fly * ((t * 120 + i * 90) % 900)
        ctx.save(); ctx.translate(px, py); ctx.rotate(rot + fly * t * (1 if i % 2 else -1)); ctx.rectangle(-45, -30, 90, 60); _fill(ctx, "#f4efe4")
        for l in range(3): ctx.rectangle(-35, -18 + l * 14, 70 - l * 15, 5); _fill(ctx, "#b8392d" if l == 0 else "#9a9a9a")
        ctx.restore()

def door(ctx, x, y, w, h, open_=1.0, t=0.0, col="#5a3220"):
    ctx.move_to(x - w / 2, y); ctx.line_to(x - w / 2, y - h + w / 2); ctx.arc(x, y - h + w / 2, w / 2, math.pi, 0); ctx.line_to(x + w / 2, y); ctx.close_path()
    ctx.set_source_rgba(1, 0.88, 0.55, 0.95 * open_ + 0.05); ctx.fill_preserve()
    ctx.set_source_rgba(*_rgb("#2a1710")); ctx.set_line_width(14); ctx.stroke()
    if open_ < 1:
        ctx.rectangle(x - w / 2 + 7, y - h + w / 2, (w - 14) * (1 - open_), h - w / 2); _fill(ctx, col)
    if open_ > 0.3: beam(ctx, x, y - h, y + 250, w, w * 2.2, t, a=0.25 * open_)

def bed(ctx, x, y, w, who, t):
    ctx.rectangle(x - w / 2, y - w * 0.18, w, w * 0.18); _fill(ctx, "#6b4022")
    ctx.rectangle(x - w / 2 - 20, y - w * 0.42, 30, w * 0.42); _fill(ctx, "#4a2a14")
    ctx.save(); ctx.translate(x + w * 0.42, y - w * 0.26); ctx.rotate(-math.pi / 2)
    figure(ctx, 0, 0, w * 0.75, who, "pe", "triste", t, shadow=False); ctx.restore()
    ctx.move_to(x - w * 0.25, y - w * 0.18); ctx.curve_to(x - w * 0.2, y - w * 0.36, x + w * 0.4, y - w * 0.36, x + w / 2, y - w * 0.18); ctx.close_path(); _fill(ctx, "#e9dcc4")
    _rr(ctx, x - w / 2 + 10, y - w * 0.3, w * 0.2, w * 0.12, 20); _fill(ctx, "#f4efe4")

def cup(ctx, x, y, s, col="#8c1c2a"):
    ctx.move_to(x - s * 0.4, y - s); ctx.line_to(x + s * 0.4, y - s); ctx.curve_to(x + s * 0.4, y - s * 0.5, x + s * 0.1, y - s * 0.4, x, y - s * 0.4)
    ctx.curve_to(x - s * 0.1, y - s * 0.4, x - s * 0.4, y - s * 0.5, x - s * 0.4, y - s); ctx.close_path(); _fill(ctx, "#e8b23e")
    ctx.rectangle(x - s * 0.36, y - s * 0.95, s * 0.72, s * 0.18); _fill(ctx, col)
    ctx.rectangle(x - s * 0.05, y - s * 0.42, s * 0.1, s * 0.35); _fill(ctx, "#c9902e"); _ell(ctx, x, y - s * 0.06, s * 0.3, s * 0.07); _fill(ctx, "#c9902e")

def jar(ctx, x, y, s, fill=0.0, col="#8c1c2a"):
    ctx.move_to(x - s * 0.3, y); ctx.curve_to(x - s * 0.6, y - s * 0.5, x - s * 0.45, y - s * 0.95, x - s * 0.2, y - s); ctx.line_to(x + s * 0.2, y - s)
    ctx.curve_to(x + s * 0.45, y - s * 0.95, x + s * 0.6, y - s * 0.5, x + s * 0.3, y); ctx.close_path(); _fill(ctx, "#b8734a")
    ctx.rectangle(x - s * 0.25, y - s * 1.12, s * 0.5, s * 0.14); _fill(ctx, "#8c5032")
    _ell(ctx, x, y - s * 1.12, s * 0.22, s * 0.06); ctx.set_source_rgba(*_rgb(col if fill > 0.5 else "#6fa8c8")); ctx.fill()

def heart(ctx, x, y, s, t, a=1.0):
    k = s * (1 + 0.06 * math.sin(t * 5))
    gl = cairo.RadialGradient(x, y, 0, x, y, k * 2.2); gl.add_color_stop_rgba(0, 1, 0.5, 0.4, 0.4 * a); gl.add_color_stop_rgba(1, 1, 0.5, 0.4, 0)
    ctx.set_source(gl); ctx.arc(x, y, k * 2.2, 0, 6.3); ctx.fill()
    ctx.move_to(x, y + k * 0.8); ctx.curve_to(x - k * 1.4, y - k * 0.1, x - k * 0.6, y - k * 1.2, x, y - k * 0.45)
    ctx.curve_to(x + k * 0.6, y - k * 1.2, x + k * 1.4, y - k * 0.1, x, y + k * 0.8); ctx.close_path(); ctx.set_source_rgba(0.9, 0.25, 0.22, a); ctx.fill()

def host(ctx, x, y, s, t):
    gl = cairo.RadialGradient(x, y, s * 0.5, x, y, s * 3); gl.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.6); gl.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
    ctx.set_source(gl); ctx.arc(x, y, s * 3, 0, 6.3); ctx.fill()
    for i in range(16):
        ang = i * math.pi / 8 + t * 0.2; ctx.set_source_rgba(1, 0.85, 0.4, 0.6); ctx.set_line_width(s * 0.06)
        ctx.move_to(x + math.cos(ang) * s * 1.1, y + math.sin(ang) * s * 1.1); ctx.line_to(x + math.cos(ang) * s * 1.9, y + math.sin(ang) * s * 1.9); ctx.stroke()
    ctx.arc(x, y, s, 0, 6.3); _fill(ctx, "#fbf6ea")
    ctx.set_source_rgba(0.85, 0.75, 0.5, 1); ctx.set_line_width(s * 0.06); ctx.move_to(x, y - s * 0.5); ctx.line_to(x, y + s * 0.5); ctx.move_to(x - s * 0.35, y - s * 0.15); ctx.line_to(x + s * 0.35, y - s * 0.15); ctx.stroke()

def books(ctx, x, y, n, s, t, hi=0):
    cols = ["#8c2a22", "#2f5fa8", "#2f7a5a", "#6b3f8c", "#c9902e", "#5a3220"]
    for i in range(n):
        k = P(t, i * 0.08, 0.25); bx = x + (i - n / 2) * s * 0.36
        _rr(ctx, bx, y - s * (0.9 + 0.1 * (i % 3)) * k, s * 0.32, s * (0.9 + 0.1 * (i % 3)) * k, 6)
        _fill(ctx, "#e8b23e" if i < hi else cols[i % len(cols)])
        ctx.rectangle(bx + s * 0.05, y - s * 0.6 * k, s * 0.22, s * 0.05); _fill(ctx, "#000000", 0.25)

def scroll(ctx, x, y, w, t):
    ctx.rectangle(x - w / 2, y - w * 0.35, w, w * 0.7); _fill(ctx, "#efe0bc")
    for sx in (-1, 1):
        _rr(ctx, x + sx * w / 2 - 22, y - w * 0.42, 44, w * 0.84, 20); _fill(ctx, "#8c5a2a")
    for l in range(6):
        ctx.rectangle(x - w * 0.38, y - w * 0.22 + l * w * 0.08, w * (0.76 - 0.1 * (l % 2)), 8); _fill(ctx, "#6b4a2a", 0.5)

def zodiac(ctx, t):
    rnd = random.Random(8)
    for c in range(4):
        cx, cy = rnd.uniform(150, 930), rnd.uniform(500, 1100); pts = [(cx + rnd.uniform(-160, 160), cy + rnd.uniform(-120, 120)) for _ in range(5)]
        ctx.set_source_rgba(0.7, 0.8, 1, 0.35); ctx.set_line_width(3); ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.stroke()
        for p in pts: ctx.set_source_rgba(1, 0.97, 0.85, 0.9); ctx.arc(p[0], p[1], 6, 0, 6.3); ctx.fill()

def coins(ctx, x, y, s, t, n=10):
    rnd = random.Random(2)
    for i in range(n):
        ctx.arc(x + rnd.uniform(-1, 1) * s, y - rnd.uniform(0, 0.6) * s - ((t * 200 + i * 40) % 300 if False else 0), s * 0.12, 0, 6.3); _fill(ctx, "#f2c443")

def sack(ctx, x, y, s):
    ctx.move_to(x - s * 0.4, y); ctx.curve_to(x - s * 0.6, y - s * 0.6, x - s * 0.2, y - s * 0.8, x - s * 0.1, y - s * 0.85)
    ctx.line_to(x + s * 0.1, y - s * 0.85); ctx.curve_to(x + s * 0.2, y - s * 0.8, x + s * 0.6, y - s * 0.6, x + s * 0.4, y); ctx.close_path(); _fill(ctx, "#9c7a4a")
    ctx.rectangle(x - s * 0.15, y - s * 0.85, s * 0.3, s * 0.08); _fill(ctx, "#5a3a20")

# ---------------------------------------------------------------- fundos
def BG(ctx, t, kind="noite"):
    if kind == "noite":
        sky2(ctx, "noite"); night_stars(ctx, t); moon(ctx, 820, 560, 70); hills2(ctx, 1420)
    elif kind == "lua":
        sky2(ctx, "noite"); night_stars(ctx, t); moon(ctx, 540, 820, 120); hills2(ctx, 1420)
    elif kind == "egito":
        sky2(ctx, "egito", sun=(760, 1200), sun_r=260); pyramids(ctx, 1380); dunes(ctx, 1400)
    elif kind == "deserto":
        sky2(ctx, "sangue", sun=(540, 1220), sun_r=300); palm(ctx, 90, 1440, 320, sway=math.sin(t)); palm(ctx, 1000, 1430, 260); dunes(ctx, 1400, "#6a2a18")
    elif kind == "ouro":
        sky2(ctx, "ouro", sun=(540, 1150), sun_r=320, sun_col="#ffd98a"); dunes(ctx, 1400, "#a5703a")
    elif kind == "aurora":
        sky2(ctx, "aurora", sun=(540, 1300 - 120 * clamp(t / 6)), sun_r=280, sun_col="#ffd98a"); hills2(ctx, 1420, ("#6a4a7a", "#4a3a5e", "#2e2440"))
    elif kind == "tempest":
        sky2(ctx, "tempest"); rain(ctx, t, n=140, a=0.3); hills2(ctx, 1450, ("#1e2a36", "#151e28", "#0c121a"))
    elif kind == "verde":
        sky2(ctx, "ceu", sun=(820, 520), sun_r=110, sun_col="#fff3c4"); hills2(ctx, 1380, ("#6f9a4a", "#58803a", "#40662c"))
    elif kind == "cidade":
        sky2(ctx, "egito", sun=(540, 1200), sun_r=280); city(ctx, 1450, "#d8b98a"); ground2(ctx, 1450, "#6a3a22")
    elif kind == "sangue":
        sky2(ctx, "sangue", sun=(540, 1250), sun_r=280); hills2(ctx, 1430, ("#5a1e18", "#3e140f", "#260a08"))
    elif kind == "ceu":
        sky2(ctx, "ceu", sun=(540, 700), sun_r=160, sun_col="#fff6d8")
        for x, y in ((150, 1300), (930, 1250), (540, 1450)): _ell(ctx, x, y, 300, 80); _fill(ctx, "#fbf6ea", 0.9)
    elif kind == "interior":
        ctx.rectangle(-60, -60, W + 120, H + 120); _fill(ctx, "#3a2418")
        for i in range(6): ctx.rectangle(i * 200 - 20, 0, 12, 1500); _fill(ctx, "#2a180f")
        ctx.rectangle(-60, 1480, W + 120, 500); _fill(ctx, "#2a1a12")
        gl = cairo.RadialGradient(540, 900, 50, 540, 900, 900); gl.add_color_stop_rgba(0, 1, 0.75, 0.4, 0.35); gl.add_color_stop_rgba(1, 1, 0.75, 0.4, 0)
        ctx.set_source(gl); ctx.rectangle(0, 0, W, H); ctx.fill()

def FIN(ctx, t, emb=True, col=(1, 0.88, 0.6)):
    if emb: embers(ctx, t, 18, col=col, a=0.45)
    vig2(ctx, 0.55); grain(ctx, t)

def _mk(draw, labels=()):
    def f(ctx, t, D):
        draw(ctx, t, D); FIN(ctx, t)
    f.labels = list(labels)
    return f

FG = 1680  # linha do chao dos personagens

# ---------------------------------------------------------------- templates
def T_hook(who="fiel", bg="noite", pose="maos_rosto", mood="medo", q=True):
    def d(ctx, t, D):
        BG(ctx, t, bg); person(ctx, 540, FG, 1000, who, pose, mood, t, look=0.3)
        if q:
            for i, (x, y) in enumerate(((170, 1000), (900, 940), (240, 1250))): qmark(ctx, x, y - 25 * math.sin(t * 3 + i), 130, P(t, 0.15 * i, 0.3))
    return _mk(d)

def T_ora(who="fiel", bg="lua", kneel=True, mood="fe"):
    def d(ctx, t, D):
        BG(ctx, t, bg); beam(ctx, 540, 0, FG, 120, 760, t, a=0.28)
        person(ctx, 540, FG, 980, who, "ajoelha_ora" if kneel else "ora", mood, t)
        candle(ctx, 180, FG, 150, t); candle(ctx, 900, FG, 120, t + 1)
    return _mk(d)

def T_jesus(bg="ouro", pose="bracos", talk=0.8, who2=None, mood2="triste"):
    def d(ctx, t, D):
        BG(ctx, t, bg); beam(ctx, 540 if not who2 else 660, 0, FG, 100, 700, t, a=0.3)
        if who2:
            person(ctx, 330, FG, 860, who2, "maos_rosto" if mood2 == "triste" else "ajoelha_ora", mood2, t)
            person(ctx, 720, FG, 1000, "jesus", pose, "fe", t, talk=talk, look=-0.6, flip=-1)
        else:
            person(ctx, 540, FG, 1040, "jesus", pose, "fe", t, talk=talk)
    return _mk(d)

def T_verso(ref, who="paulo", bg="ouro"):
    def d(ctx, t, D):
        BG(ctx, t, bg); k = P(t, 0.0, 0.4)
        ctx.save(); ctx.translate(560, 820); ctx.scale(max(k, 0.01), max(k, 0.01)); scroll(ctx, 0, 0, 560, t); ctx.restore()
        person(ctx, 250, FG, 820, who, "aponta", "neutro", t, talk=0.8, look=0.6)
    return _mk(d, [(560, 1180, ref, 0.3, 80, GOLD)])

def T_big(txt, who="paulo", bg="egito", txt2=None):
    def d(ctx, t, D):
        BG(ctx, t, bg); person(ctx, 540, FG, 820, who, "aponta", "neutro", t, talk=0.8, look=0.5)
    lb = [(540, 680, txt, 0.0, 150, GOLD)]
    if txt2: lb.append((540, 800, txt2, 0.3, 72, (255, 255, 255)))
    return _mk(d, lb)

def T_triste(who="fiel", bg="tempest", pose="maos_rosto"):
    def d(ctx, t, D):
        BG(ctx, t, bg); person(ctx, 540, FG, 1000, who, pose, "triste", t)
        if bg == "tempest": lightning(ctx, t, D * 0.5, x=820)
    return _mk(d)

def T_fardo(who="fiel"):
    def d(ctx, t, D):
        BG(ctx, t, "deserto"); x = 480 + 100 * clamp(t / max(D, 0.1))
        ctx.arc(x - 210, FG - 640, 230, 0, 6.3); _fill(ctx, "#3a2418")
        person(ctx, x, FG, 960, who, "segura", "triste", t)
    return _mk(d)

def T_familia(bg="aurora", mood="feliz", house=True):
    def d(ctx, t, D):
        BG(ctx, t, bg)
        if house: house2(ctx, 540, 1430, 520, lit=1.0)
        for x, h, who in ((240, 900, "fiel"), (450, 600, "crianca"), (640, 560, "crianca2"), (850, 860, "mulher")):
            person(ctx, x, FG, h, who, "pe", mood, t + x * 0.01)
    return _mk(d)

def T_casa_noite(anjos=False):
    def d(ctx, t, D):
        BG(ctx, t, "noite"); house2(ctx, 540, 1600, 700, lit=0.6 + 0.4 * math.sin(t))
        if anjos:
            for x in (170, 910):
                person(ctx, x, 1500 - 20 * math.sin(t * 2 + x), 640, "anjo", "ora", "fe", t + x, shadow=False)
    return _mk(d)

def T_cama(who="fiel", ajuda=True):
    def d(ctx, t, D):
        BG(ctx, t, "interior"); bed(ctx, 600, FG, 760, who, t)
        if ajuda: person(ctx, 190, FG, 820, "mulher", "ajoelha_ora", "fe", t)
        beam(ctx, 600, 0, FG, 100, 700, t, a=0.25)
    return _mk(d)

def T_contas(who="fiel", fly=0.0):
    def d(ctx, t, D):
        BG(ctx, t, "interior"); person(ctx, 540, 1560, 900, who, "maos_rosto", "triste", t)
        table(ctx, 540, FG, 900, 7, t, fly)
    return _mk(d)

def T_casal(kind="paz", bg="ouro"):
    def d(ctx, t, D):
        BG(ctx, t, bg)
        if kind == "briga":
            person(ctx, 300, FG, 940, "fiel", "aponta", "bravo", t, talk=1.0, look=0.8)
            person(ctx, 780, FG, 900, "mulher", "maos_rosto", "triste", t, flip=-1)
        elif kind == "longe":
            person(ctx, 170, FG, 860, "fiel", "pe", "triste", t, flip=-1, look=-0.8)
            person(ctx, 910, FG, 820, "mulher", "pe", "triste", t, look=0.8)
            ctx.rectangle(520, 900, 40, FG - 900); _fill(ctx, "#5a3a2a")
        else:
            heart(ctx, 540, 700, 90, t)
            person(ctx, 380, FG, 960, "fiel", "abraca", "feliz", t, look=0.6)
            person(ctx, 700, FG, 900, "mulher", "abraca", "feliz", t, look=-0.6, flip=-1)
    return _mk(d)

def T_igreja(bg="aurora"):
    def d(ctx, t, D):
        BG(ctx, t, bg); church(ctx, 540, 1500, 620, t)
        for i, (x, who) in enumerate(((160, "fiel"), (300, "crianca"), (820, "mulher"), (950, "fiel2"))):
            person(ctx, x, FG, 560 if who != "crianca" else 400, who, "pe", "feliz", t + i, look=(1 if x < 540 else -1) * 0.6)
    return _mk(d)

def T_padre(kneel="fiel", talk=0.8, bg="interior"):
    def d(ctx, t, D):
        BG(ctx, t, bg); beam(ctx, 400, 0, FG, 100, 600, t, a=0.22)
        person(ctx, 720, FG, 960, "padre", "bracos" if kneel is None else "aponta", "fe", t, talk=talk, flip=-1, look=-0.5)
        if kneel: person(ctx, 300, FG, 800, kneel, "ajoelha_ora", "triste", t)
    return _mk(d)

def T_cruz(who="fiel", bg="deserto", kneel=True):
    def d(ctx, t, D):
        BG(ctx, t, bg); beam(ctx, 540, 0, 1500, 80, 500, t, a=0.3)
        cross_sil(ctx, 540, 1420, 820, col="#2a120c")
        if who: person(ctx, 540, FG, 620, who, "ajoelha_ora" if kneel else "bracos", "fe", t)
    return _mk(d)

def T_anjo(who="crianca", bg="noite"):
    def d(ctx, t, D):
        BG(ctx, t, bg)
        person(ctx, 640, FG - 120 - 20 * math.sin(t * 2), 1000, "anjo", "bracos", "feliz", t, shadow=False, flip=-1)
        person(ctx, 330, FG, 620 if who.startswith("crianca") else 860, who, "pe", "feliz", t, look=0.6)
    return _mk(d)

def T_maria(asc=False, bg="ceu"):
    def d(ctx, t, D):
        BG(ctx, t, bg)
        if asc:
            beam(ctx, 540, 0, H, 200, 900, t, a=0.4); up = 260 * clamp(t / max(D, 0.1))
            for x, y in ((220, 1500), (860, 1450), (540, 1620)): _ell(ctx, x, y - up * 0.3, 260, 70); _fill(ctx, "#fbf6ea", 0.85)
            person(ctx, 540, FG - 120 - up, 960, "maria", "bracos", "fe", t, shadow=False)
        else:
            person(ctx, 540, FG, 1000, "maria", "ora", "fe", t)
    return _mk(d)

def T_presepio(bg="noite"):
    def d(ctx, t, D):
        sky2(ctx, "noite"); night_stars(ctx, t); big_star(ctx, 540, 420, 36, t); beam(ctx, 540, 420, 1650, 60, 700, t, a=0.3)
        ctx.rectangle(0, 1560, W, 400); _fill(ctx, "#2c1c22")
        person(ctx, 270, 1700, 760, "maria", "ajoelha_ora", "feliz", t); manger(ctx, 640, 1640, 220, t)
        person(ctx, 900, 1700, 860, "fiel", "pe", "feliz", t + 1, look=-0.7)
    return _mk(d)

def T_sol(who="fiel", pose="bracos"):
    def d(ctx, t, D):
        BG(ctx, t, "aurora"); person(ctx, 540, FG, 980, who, pose, "feliz", t)
    return _mk(d)

def T_mar(jesus=False):
    def d(ctx, t, D):
        sky2(ctx, "tempest"); rain(ctx, t, n=150, a=0.3); lightning(ctx, t, D * 0.35, x=820)
        boat(ctx, 540, 1350, 380, rock=0.1 * math.sin(t * 2))
        person(ctx, 420, 1330, 520, "fiel", "maos_rosto", "medo", t, shadow=False)
        if jesus: person(ctx, 700, 1330, 580, "jesus", "bracos", "fe", t, shadow=False, flip=-1)
        waves2(ctx, 1450, t, amp=34 if not jesus else 14)
    return _mk(d)

def T_portas(who="fiel"):
    def d(ctx, t, D):
        BG(ctx, t, "interior")
        door(ctx, 280, 1560, 260, 620, 0.0, t); door(ctx, 800, 1560, 260, 620, P(t, 0.2, 1.0), t)
        person(ctx, 540, FG, 860, who, "aponta", "fe", t, look=1)
    return _mk(d)

def T_trabalho(who="fiel"):
    def d(ctx, t, D):
        BG(ctx, t, "cidade"); person(ctx, 540, FG, 980, who, "segura", "fe", t)
        ctx.save(); ctx.translate(690, FG - 470); ctx.rotate(-0.6 + 0.25 * math.sin(t * 5))
        ctx.rectangle(-10, -10, 20, 230); _fill(ctx, "#6b4022"); ctx.rectangle(-55, -40, 110, 50); _fill(ctx, "#5a5a62"); ctx.restore()
    return _mk(d)

def T_estrelas(who="fiel"):
    def d(ctx, t, D):
        sky2(ctx, "noite"); night_stars(ctx, t, 140); zodiac(ctx, t); hills2(ctx, 1450)
        person(ctx, 540, FG, 900, who, "aponta", "neutro", t, look=0.8)
    return _mk(d)

def T_bispo(kind="pobre"):
    def d(ctx, t, D):
        BG(ctx, t, "noite" if kind == "janela" else "cidade")
        if kind == "janela":
            house2(ctx, 760, 1640, 560, lit=0.5)
            person(ctx, 300, FG, 900, "bispo", "aponta", "feliz", t, look=1)
            k = clamp((t % 2.2) / 1.2); sx, sy = 420 + 300 * k, FG - 520 - 260 * math.sin(k * math.pi)
            if k < 1: sack(ctx, sx, sy, 110)
        else:
            person(ctx, 330, FG, 960, "bispo", "segura", "feliz", t, look=0.7)
            person(ctx, 780, FG, 620, "crianca", "pe", "feliz", t, flip=-1, look=-0.6)
            sack(ctx, 560, FG, 200)
    return _mk(d)

def T_cana(fill_at=0.4):
    def d(ctx, t, D):
        BG(ctx, t, "cidade")
        person(ctx, 330, FG, 960, "jesus", "aponta", "fe", t, look=0.8)
        for i, x in enumerate((640, 800, 960)):
            jar(ctx, x, FG, 210, fill=1.0 if t > D * fill_at + i * 0.3 else 0.0)
    return _mk(d)

def T_copo(who="fiel"):
    def d(ctx, t, D):
        BG(ctx, t, "interior"); person(ctx, 540, 1560, 900, who, "maos_rosto", "triste", t); table(ctx, 540, FG, 900, 0)
        cup(ctx, 760, FG - 290, 130); cup(ctx, 330, FG - 290, 110)
    return _mk(d)

def T_templo():
    def d(ctx, t, D):
        BG(ctx, t, "cidade")
        for i, x in enumerate((200, 860)):
            ctx.save(); ctx.translate(x, FG - 60); ctx.rotate((0.9 if i else -0.9) * clamp(t / 0.5)); ctx.rectangle(-150, -20, 300, 40); _fill(ctx, "#6b4022"); ctx.restore()
        rnd = random.Random(3)
        for k in range(14):
            cx = 540 + rnd.uniform(-480, 480); cy = FG - 40 - abs(math.sin(t * 3 + k)) * 200 * (1 - clamp(t / 2))
            ctx.arc(cx, cy, 18, 0, 6.3); _fill(ctx, "#f2c443")
        person(ctx, 540, FG, 1000, "jesus", "bracos", "bravo", t, talk=1.0)
    return _mk(d)

def T_adao():
    def d(ctx, t, D):
        BG(ctx, t, "verde")
        person(ctx, 220, FG, 920, "adao", "pe", "feliz", t, look=0.5); person(ctx, 420, FG, 860, "eva", "pe", "feliz", t, look=0.5)
        for i, x in enumerate((600, 720, 840, 960)):
            person(ctx, x, FG, 520 - i * 30, "crianca" if i % 2 == 0 else "crianca2", "pe", "feliz", t + i, look=-0.5, a=P(t, 0.25 * i, 0.3))
    return _mk(d)

def T_coracao(who="fiel", bg="sangue"):
    def d(ctx, t, D):
        BG(ctx, t, bg); heart(ctx, 540, 820, 150, t); person(ctx, 540, FG, 820, who, "ora", "fe", t)
    return _mk(d)

def T_eucaristia(bg="interior"):
    def d(ctx, t, D):
        BG(ctx, t, bg); host(ctx, 540, 760, 120, t); cup(ctx, 540, 1180, 180)
        person(ctx, 540, FG, 640, "fiel", "ajoelha_ora", "fe", t)
    return _mk(d)

def T_livros(n=7, hi=0, bg="interior", txt=None):
    def d(ctx, t, D):
        BG(ctx, t, bg); books(ctx, 540, 1250, n, 260, t, hi)
        person(ctx, 540, FG, 560, "paulo", "aponta", "neutro", t, talk=0.8)
    return _mk(d, [(540, 800, txt, 0.2, 140, GOLD)] if txt else [])

def T_fogo(who="fiel"):
    def d(ctx, t, D):
        BG(ctx, t, "sangue"); beam(ctx, 540, 0, FG, 160, 800, t, a=0.4)
        embers(ctx, t, 70, col=(1, 0.6, 0.2), a=0.8)
        person(ctx, 540, FG - 60 * clamp(t / max(D, 0.1)), 940, who, "bracos", "fe", t)
    return _mk(d)

def T_criancas():
    def d(ctx, t, D):
        BG(ctx, t, "verde")
        for i, (x, who) in enumerate(((280, "crianca"), (540, "crianca2"), (800, "crianca"))):
            person(ctx, x, FG, 620, who, "pe", "feliz", t + i)
            person(ctx, x, FG - 640 - 15 * math.sin(t * 2 + i), 300, "anjo", "ora", "feliz", t + i, shadow=False, a=P(t, 0.3 * i, 0.4))
    return _mk(d)

def T_jugo():
    def d(ctx, t, D):
        BG(ctx, t, "ouro"); pull = 0.3 * math.sin(t * 2)
        ctx.save(); ctx.translate(540, 1050); ctx.rotate(pull * 0.3); ctx.rectangle(-380, -22, 760, 44); _fill(ctx, "#6b4022"); ctx.restore()
        person(ctx, 230, FG, 900, "fiel", "bracos", "bravo", t, look=-1)
        person(ctx, 850, FG, 860, "mulher", "bracos", "fe", t, look=1, flip=-1)
    return _mk(d)

def T_mulher(who="mulher", bg="ouro", pose="pe"):
    def d(ctx, t, D):
        BG(ctx, t, bg); person(ctx, 540, FG, 1000, who, pose, "feliz", t, look=0.2)
    return _mk(d)

def T_sinal_cruz(who="fiel"):
    def d(ctx, t, D):
        BG(ctx, t, "aurora"); person(ctx, 540, FG, 1000, who, "ora", "fe", t)
        pts = [(540, 760), (540, 1050), (430, 920), (650, 920)]
        k = (t % 3.2) / 3.2 * 4; i = min(int(k), 3); p = pts[i]
        gl = cairo.RadialGradient(p[0], p[1], 0, p[0], p[1], 90); gl.add_color_stop_rgba(0, 1, 0.95, 0.7, 0.8); gl.add_color_stop_rgba(1, 1, 0.95, 0.7, 0)
        ctx.set_source(gl); ctx.arc(p[0], p[1], 90, 0, 6.3); ctx.fill()
    return _mk(d)

def T_multidao(central="fiel", bg="deserto", q=True):
    def d(ctx, t, D):
        BG(ctx, t, bg)
        for i, x in enumerate((130, 320, 760, 950)):
            k = P(t, 0.12 * i, 0.3); person(ctx, x, FG, 540, "sombra", "aponta" if i % 2 else "pe", "bravo", t + i, a=k, flip=1 if x < 540 else -1, look=(1 if x < 540 else -1))
            if q: qmark(ctx, x - 10, 1050 - 20 * math.sin(t * 3 + i), 110, k)
        person(ctx, 540, FG, 720, central, "maos_rosto", "medo", t)
    return _mk(d)

def T_cta(who="fiel"):
    def d(ctx, t, D):
        BG(ctx, t, "aurora"); heart(ctx, 540, 820, 110, t, a=P(t, 0.3, 0.4))
        person(ctx, 540, FG, 760, who, "ajoelha_ora", "feliz", t)
    return _mk(d)

def candle(ctx, x, y, s, t, a=1.0):
    gl = cairo.RadialGradient(x, y - s * 1.25, 0, x, y - s * 1.25, s * 1.6)
    gl.add_color_stop_rgba(0, 1, 0.72, 0.3, 0.5 * a * (0.9 + 0.1 * math.sin(t * 9))); gl.add_color_stop_rgba(1, 1, 0.72, 0.3, 0)
    ctx.set_source(gl); ctx.arc(x, y - s * 1.25, s * 1.6, 0, 6.3); ctx.fill()
    ctx.rectangle(x - s * 0.22, y - s, s * 0.44, s); _fill(ctx, "#efe6d2", a)
    fl = 1 + 0.08 * math.sin(t * 13)
    ctx.save(); ctx.translate(x, y - s * 1.04); ctx.rotate(0.05 * math.sin(t * 5)); ctx.scale(s * 0.12, s * 0.38 * fl)
    ctx.move_to(0, 0); ctx.curve_to(1.2, -0.3, 0.6, -0.8, 0, -1.25); ctx.curve_to(-0.6, -0.8, -1.2, -0.3, 0, 0); ctx.restore()
    ctx.set_source_rgba(1, 0.75, 0.25, a); ctx.fill()
