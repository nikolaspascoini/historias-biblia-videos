# Lote "toca na ferida": historias completas (~70s), uma cena a cada 1-2 frases.
# Stub: STORY_ID = "prodigo"; exec(ferida.py)
import json as _json, re as _re
_D = {**_json.load(open(f"{BASE}/stories/lote4.json")), **_json.load(open(f"{BASE}/stories/lote5.json"))}
_E = _D[STORY_ID]
TEXT = _E["voz"]; T1, T2 = _E["t1"], _E["t2"]
def _wrap(x, n=22):
    if len(x) <= n: return x
    w = x.split(); best = min(range(1, len(w)), key=lambda i: abs(len(" ".join(w[:i])) - len(" ".join(w[i:]))))
    return " ".join(w[:best]) + "\n" + " ".join(w[best:])
T1 = _wrap(T1)
DISP = [("dezessete anos", "17 anos"), ("vinte moedas", "20 moedas"), ("trinta e oito anos", "38 anos"), ("Trinta e oito anos", "38 anos"),
        ("vinte anos", "20 anos"), ("Vinte anos", "20 anos"), ("quatrocentos homens", "400 homens"), ("Trinta e três anos", "33 anos"),
        ("dez filhos", "10 filhos"), ("cinco anos", "5 anos"), ("cinco maridos", "5 maridos"), ("três meses", "3 meses"), ("Salmo 51", "Salmo 51")]

# reaproveita cenarios/pecas das series (sem o EPS)
_src = open(f"{BASE}/stories/serie_ep.py").read()
_a = _src.index("def story_sfx"); _b = _src.index('PALS["jonas"] = PALS["jonas"]')
exec(open(f"{BASE}/stories/anim.py").read())
exec(open(f"{BASE}/stories/anim_tpl.py").read())
exec(_src[_a:_b])
TIGHT = True
PUNCH = True
MUSIC = {"style": "piano"}

PALS.update({
    "pai":      dict(robe="#7a5a8c", robe2="#d6b25a", skin="#8a5a3c", hair="#e6e1d6", beard="#e6e1d6", head="turbante", head_col="#e6e1d6"),
    "filho":    dict(robe="#2f7a5a", robe2="#e3b54a", skin="#9a6440", hair="#1b120d", beard=None, head="cabelo"),
    "filho_s":  dict(robe="#6a5a48", robe2="#3a2c20", skin="#8a5a3c", hair="#1b120d", beard="#1b120d", head="cabelo"),
    "jaco":     dict(robe="#8c5a2e", robe2="#e3b54a", skin="#9a6440", hair="#2a1a10", beard="#2a1a10", head="turbante", head_col="#c9a27a"),
    "esau":     dict(robe="#a5452f", robe2="#5a2a18", skin="#8a5a3c", hair="#7a2e14", beard="#7a2e14", head="cabelo"),
    "lia":      dict(robe="#7c8f5a", robe2="#4a5a30", skin="#a06a44", hair="#1b120d", beard=None, head="veu", head_col="#c9b896"),
    "raquel":   dict(robe="#c4405a", robe2="#e3b54a", skin="#b07a52", hair="#1b120d", beard=None, head="veu", head_col="#e8b23e"),
    "agar":     dict(robe="#8a6a4a", robe2="#4a3020", skin="#6e4428", hair="#120806", beard=None, head="veu", head_col="#a8845a"),
    "menino":   dict(robe="#d6b25a", robe2="#8c6a2a", skin="#6e4428", hair="#120806", beard=None, head="cabelo"),
    "rei":      dict(robe="#6b3f8c", robe2="#e3b54a", skin="#9a6440", hair="#3a2112", beard="#3a2112", head="coroa", head_col="#6b3f8c"),
    "absalao":  dict(robe="#2c5592", robe2="#e3b54a", skin="#a06a44", hair="#1b120d", beard=None, head="cabelo"),
    "mefi":     dict(robe="#6a5a48", robe2="#3a2c20", skin="#9a6440", hair="#1b120d", beard="#1b120d", head="cabelo"),
    "marta":    dict(robe="#b8734a", robe2="#5a3220", skin="#a06a44", hair="#1b120d", beard=None, head="veu", head_col="#e9dcc4"),
    "mariab":   dict(robe="#4f6d8c", robe2="#2a3c52", skin="#b07a52", hair="#1b120d", beard=None, head="veu", head_col="#c9d6e0"),
    "lazaro":   dict(robe="#f1ead8", robe2="#c9b896", skin="#a06a44", hair="#1b120d", beard="#1b120d", head="cabelo"),
    "jo":       dict(robe="#5a4a3a", robe2="#3a2c20", skin="#8a5a3c", hair="#e6e1d6", beard="#e6e1d6", head="cabelo"),
    "ana":      dict(robe="#2f5fa8", robe2="#e3b54a", skin="#a06a44", hair="#1b120d", beard=None, head="veu", head_col="#e9dcc4"),
    "penina":   dict(robe="#c4405a", robe2="#7a1a2a", skin="#b07a52", hair="#1b120d", beard=None, head="veu", head_col="#e8b23e"),
    "elcana":   dict(robe="#8a6a3a", robe2="#4a3a20", skin="#8a5a3c", hair="#1b120d", beard="#1b120d", head="turbante", head_col="#e9dcc4"),
    "eli":      dict(robe="#efe7d6", robe2="#c9a04a", skin="#8a5a3c", hair="#e6e1d6", beard="#e6e1d6", head="turbante", head_col="#efe7d6"),
    "samar":    dict(robe="#a5452f", robe2="#5a2a18", skin="#a06a44", hair="#1b120d", beard=None, head="veu", head_col="#6b3f8c"),
    "adult":    dict(robe="#e9dcc4", robe2="#8c2a22", skin="#b07a52", hair="#3a2112", beard=None, head="veu", head_col="#c9b896"),
    "fariseu":  dict(robe="#2a2440", robe2="#c9a04a", skin="#9a6440", hair="#1b120d", beard="#1b120d", head="turbante", head_col="#1f1a30"),
    "zaqueu":   dict(robe="#6b3f8c", robe2="#e3b54a", skin="#9a6440", hair="#1b120d", beard="#1b120d", head="cabelo"),
    "noemi":    dict(robe="#3a3440", robe2="#1f1a24", skin="#8a5a3c", hair="#e6e1d6", beard=None, head="veu", head_col="#4a4450"),
    "boaz":     dict(robe="#8c5a2e", robe2="#e3b54a", skin="#9a6440", hair="#2a1a10", beard="#2a1a10", head="turbante", head_col="#e9dcc4"),
    "bate":     dict(robe="#c4405a", robe2="#e3b54a", skin="#b07a52", hair="#1b120d", beard=None, head="veu", head_col="#f4efe4"),
    "urias":    dict(robe="#5a5a62", robe2="#8a8a92", skin="#7c4e33", hair="#1b120d", beard="#1b120d", head="turbante", head_col="#6a6a72"),
    "nata":     dict(robe="#efe7d6", robe2="#2f5fa8", skin="#8a5a3c", hair="#e6e1d6", beard="#e6e1d6", head="turbante", head_col="#efe7d6"),
    "ladrao":   dict(robe="#6a5a48", robe2="#3a2c20", skin="#7c4e33", hair="#1b120d", beard="#1b120d", head="cabelo"),
    "leproso":  dict(robe="#9a9080", robe2="#6a6050", skin="#b8a890", hair="#4a4038", beard="#4a4038", head="turbante", head_col="#8a8070"),
    "caim":     dict(robe="#7a3d1b", robe2="#3a1a0a", skin="#8a5a3c", hair="#1b120d", beard="#1b120d", head="cabelo"),
    "abel":     dict(robe="#e9dcc4", robe2="#8c6a2a", skin="#a06a44", hair="#3a2112", beard=None, head="cabelo"),
    "joqueb":   dict(robe="#2f7a5a", robe2="#e3b54a", skin="#8a5a3c", hair="#1b120d", beard=None, head="veu", head_col="#c9b896"),
    "miria":    dict(robe="#c97b5a", robe2="#7a3324", skin="#8a5a3c", hair="#1b120d", beard=None, head="cabelo"),
    "doente":   dict(robe="#9a9080", robe2="#6a6050", skin="#8a5a3c", hair="#4a4038", beard="#4a4038", head="cabelo"),
    "soldado":  dict(robe="#8c2a22", robe2="#5a5a62", skin="#9a6440", hair="#1b120d", beard=None, head="turbante", head_col="#8a8a92"),
    "joao":     dict(robe="#c99a5a", robe2="#6b3d1d", skin="#a06a44", hair="#3a2112", beard=None, head="cabelo"),
})

# ---------------------------------------------------------------- montagem generica
def p(who, x=540, pose="pe", mood="neutro", h=900, **kw):
    return (who, x, pose, mood, h, kw)

def G(bg, *ppl, pre=(), post=(), bm=0.0, lb=()):
    def d(ctx, t, D):
        bg(ctx, t) if callable(bg) else BG(ctx, t, bg)
        for f in pre: f(ctx, t, D)
        if bm: beam(ctx, 540, 0, FG, 100, 700, t, a=bm * P(t, 0.1, 0.5))
        for who, x, pose, mood, h, kw in ppl:
            k = dict(kw); y = k.pop("y", FG); to = k.pop("to", None); fade = k.pop("fade", None)
            if to is not None: x = x + (to - x) * ease(clamp(t / max(D, 0.1)))
            if fade is not None: k["a"] = P(t, fade, 0.5)
            person(ctx, x, y, h, who, pose, mood, t + x * 0.003, **k)
        for f in post: f(ctx, t, D)
    return _ep(d, lb)

def L(txt, at=0.3, y=560, size=110, col=None):
    return (540, y, txt, at, size, col or GOLD)

# ---------------------------------------------------------------- pecas
def road(ctx, t, D=0):
    ctx.move_to(470, 1300); ctx.line_to(610, 1300); ctx.line_to(1100, H + 60); ctx.line_to(-20, H + 60); ctx.close_path(); _fill(ctx, "#b88a5a", 0.85)

def pigs(ctx, t, D=0):
    for i, (x, s) in enumerate(((180, 150), (880, 170), (330, 120))):
        y = FG - 10 + 4 * math.sin(t * 2 + i)
        _ell(ctx, x, y - s * 0.4, s * 0.6, s * 0.35); _fill(ctx, "#d99a9a")
        ctx.arc(x + s * 0.55, y - s * 0.45, s * 0.22, 0, 6.3); _fill(ctx, "#d99a9a")
        _ell(ctx, x + s * 0.72, y - s * 0.42, s * 0.08, s * 0.06); _fill(ctx, "#b86a6a")
        for lx in (-0.35, -0.1, 0.15, 0.35): ctx.rectangle(x + lx * s, y - s * 0.12, s * 0.08, s * 0.14); _fill(ctx, "#b86a6a")
    ctx.rectangle(-60, FG - 20, W + 120, 400); _fill(ctx, "#4a3220", 0.9)

def pit(ctx, t, D=0, x=540, y=1500, s=380):
    _ell(ctx, x, y, s, s * 0.32); _fill(ctx, "#6a5a4a")
    _ell(ctx, x, y + 10, s * 0.8, s * 0.24); _fill(ctx, "#050302")

def well(ctx, t, D=0, x=540, y=1560, s=300):
    ctx.rectangle(x - s, y - s * 0.7, 2 * s, s * 0.7); _fill(ctx, "#8a7a68")
    for r in range(3):
        for c in range(5): _rr(ctx, x - s + c * s * 0.4 + (r % 2) * s * 0.2, y - s * 0.7 + r * s * 0.23, s * 0.38, s * 0.21, 6); _fill(ctx, "#a8987e")
    _ell(ctx, x, y - s * 0.7, s, s * 0.22); _fill(ctx, "#1a120c")
    for sx in (-1, 1): ctx.rectangle(x + sx * s * 0.9 - 12, y - s * 1.9, 24, s * 1.2); _fill(ctx, "#5a3a20")
    ctx.rectangle(x - s, y - s * 1.95, 2 * s, 26); _fill(ctx, "#5a3a20")

def tree2(ctx, t, D=0, x=540, y=FG, h=1200, man=None):
    ctx.move_to(x - 50, y); ctx.curve_to(x - 30, y - h * 0.4, x - 40, y - h * 0.6, x, y - h * 0.7); ctx.curve_to(x + 40, y - h * 0.6, x + 30, y - h * 0.4, x + 50, y); ctx.close_path(); _fill(ctx, "#4a2c18")
    for ang in (-0.9, 0.7):
        ctx.set_source_rgba(*_rgb("#4a2c18")); ctx.set_line_width(28); ctx.move_to(x, y - h * 0.62); ctx.line_to(x + math.sin(ang) * h * 0.35, y - h * 0.62 - math.cos(ang) * h * 0.18); ctx.stroke()
    for dx, dy, r in ((-260, -0.82, 230), (230, -0.84, 240), (0, -0.95, 280), (-120, -0.7, 190), (150, -0.7, 200)):
        ctx.arc(x + dx + 6 * math.sin(t + dx), y + dy * h, r, 0, 6.3); _fill(ctx, "#2f5a2a", 0.95)

def stones(ctx, t, D=0, pts=((380, FG - 10), (700, FG - 20), (520, FG)), s=48, fall=None):
    for i, (x, y) in enumerate(pts):
        yy = y if fall is None else y - 500 * (1 - ease(clamp((t - fall - i * 0.6) / 0.4)))
        _ell(ctx, x, yy, s, s * 0.75, 0.3 * i); _fill(ctx, "#8a8070"); _ell(ctx, x - s * 0.2, yy - s * 0.25, s * 0.35, s * 0.2); _fill(ctx, "#b0a898")

def tomb(ctx, t, D=0, open_=0.0):
    ctx.move_to(-60, FG + 40); ctx.curve_to(-60, 700, 1140, 700, W + 60, FG + 40); ctx.close_path(); _fill(ctx, "#6a5e52")
    _ell(ctx, 540, 1250, 200, 260); _fill(ctx, "#0a0806")
    x = 540 + 420 * ease(open_)
    ctx.arc(x, 1300, 230, 0, 6.3); _fill(ctx, "#8a7e70"); ctx.arc(x - 40, 1260, 150, 0, 6.3); _fill(ctx, "#a0968a", 0.5)

def crosses(ctx, t, D=0, sides=True, mid=True, dark=True):
    if dark: ctx.rectangle(-60, -60, W + 120, H + 120); _fill(ctx, "#000000", 0.35)
    for x, s, who, m in ((180, 0.8, "ladrao", "bravo"), (540, 1.0, "jesus", "triste"), (900, 0.8, "ladrao", "triste")):
        if (x == 540 and not mid) or (x != 540 and not sides): continue
        ctx.rectangle(x - 20 * s, 380, 40 * s, 1300); _fill(ctx, "#3a2212")
        ctx.rectangle(x - 260 * s, 560, 520 * s, 38 * s); _fill(ctx, "#3a2212")
        person(ctx, x, 1180, 700 * s, who, "bracos", m, t, shadow=False)

def pool(ctx, t, D=0):
    sky2(ctx, "ouro", sun=(540, 900), sun_r=240, sun_col="#ffd98a")
    ctx.rectangle(-60, 1350, W + 120, 700); _fill(ctx, "#a8987e")
    _rr(ctx, 120, 1420, 840, 260, 30); _fill(ctx, "#2e6a7a")
    for i in range(6): ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(4); ctx.arc(300 + i * 100, 1550, 40 + 10 * math.sin(t * 2 + i), 3.4, 6.0); ctx.stroke()
    for x in (60, 330, 750, 1020): ctx.rectangle(x - 35, 400, 70, 1000); _fill(ctx, "#e9d8b0", 0.9)
    ctx.rectangle(0, 360, W, 60); _fill(ctx, "#d9c08a")

def torches(ctx, t, D=0, n=5, a=1.0):
    k = a * P(t, 0.2, 0.8)
    for i in range(n):
        x = 120 + i * 210; y = 900 + 60 * (i % 2)
        gl = cairo.RadialGradient(x, y, 5, x, y, 160); gl.add_color_stop_rgba(0, 1, 0.7, 0.3, 0.7 * k); gl.add_color_stop_rgba(1, 1, 0.5, 0.2, 0)
        ctx.set_source(gl); ctx.arc(x, y, 160, 0, 6.3); ctx.fill()
        ctx.move_to(x - 14, y - 10 * math.sin(t * 9 + i)); ctx.curve_to(x - 20, y - 60, x, y - 80 - 10 * math.sin(t * 7 + i), x, y - 90); ctx.curve_to(x + 5, y - 60, x + 22, y - 30, x + 14, y); ctx.close_path(); _fill(ctx, "#ffb347", k)
        ctx.rectangle(x - 7, y, 14, 140); _fill(ctx, "#3a2212", k)

def feast(ctx, t, D=0, y=1500):
    _rr(ctx, 120, y - 30, 840, 60, 20); _fill(ctx, "#6b4022")
    for i, x in enumerate((220, 380, 540, 700, 860)):
        _ell(ctx, x, y - 50, 60, 22); _fill(ctx, "#e9dcc4"); _ell(ctx, x, y - 70, 40, 28); _fill(ctx, ("#c4702e", "#8c1c2a", "#d6b25a", "#2f7a5a", "#c4702e")[i])

def fire(ctx, t, D=0, x=540, y=1640, s=120):
    for k in range(3):
        ctx.move_to(x - s * 0.5 + k * s * 0.3, y); ctx.curve_to(x - s * 0.6 + k * s * 0.3, y - s * 0.8, x - s * 0.1 + k * s * 0.2, y - s * (1.2 + 0.2 * math.sin(t * 8 + k)), x + k * s * 0.1, y - s * 1.4)
        ctx.curve_to(x + s * 0.2, y - s * 0.8, x + s * 0.5, y - s * 0.4, x + s * 0.4, y); ctx.close_path(); _fill(ctx, ("#ff8a3d", "#ffc94a", "#ff5a2a")[k], 0.9)
    gl = cairo.RadialGradient(x, y - s, 10, x, y - s, s * 4); gl.add_color_stop_rgba(0, 1, 0.6, 0.2, 0.35); gl.add_color_stop_rgba(1, 1, 0.5, 0.2, 0)
    ctx.set_source(gl); ctx.arc(x, y - s, s * 4, 0, 6.3); ctx.fill()

def altar(ctx, t, D=0, x=540, s=220, flame=True, smoke=False):
    ctx.rectangle(x - s, FG - s * 0.9, 2 * s, s * 0.9); _fill(ctx, "#8a7a68")
    for r in range(3): ctx.rectangle(x - s, FG - s * 0.9 + r * s * 0.3, 2 * s, 6); _fill(ctx, "#5a4a3a")
    if flame: fire(ctx, t, D, x, FG - s * 0.9, s * 0.6)
    if smoke:
        for k in range(5): ctx.arc(x + 40 * math.sin(t + k), FG - s - 120 - k * 110 - (t * 30) % 110, 40 + k * 10, 0, 6.3); _fill(ctx, "#3a3a3a", 0.35)

def baby(ctx, x, y, s, t):
    _ell(ctx, x, y, s, s * 0.45); _fill(ctx, "#f4efe4"); ctx.arc(x - s * 0.6, y - s * 0.15, s * 0.3, 0, 6.3); _fill(ctx, "#a06a44")

def tent(ctx, t, D=0, x=540, y=FG, s=500):
    ctx.move_to(x - s, y); ctx.line_to(x, y - s * 0.9); ctx.line_to(x + s, y); ctx.close_path(); _fill(ctx, "#8a6a4a")
    ctx.move_to(x - s * 0.2, y); ctx.line_to(x, y - s * 0.55); ctx.line_to(x + s * 0.2, y); ctx.close_path(); _fill(ctx, "#2a1a10")

def rooster(ctx, t, D=0, x=880, y=1180, s=120):
    _ell(ctx, x, y, s * 0.6, s * 0.45); _fill(ctx, "#c4702e"); ctx.arc(x + s * 0.5, y - s * 0.5, s * 0.25, 0, 6.3); _fill(ctx, "#c4702e")
    ctx.move_to(x + s * 0.4, y - s * 0.75); ctx.line_to(x + s * 0.5, y - s * 0.95); ctx.line_to(x + s * 0.62, y - s * 0.75); _fill(ctx, "#b8392d")
    ctx.move_to(x + s * 0.72, y - s * 0.52); ctx.line_to(x + s * 0.95 + 20 * math.sin(t * 12), y - s * 0.5); ctx.line_to(x + s * 0.72, y - s * 0.42); _fill(ctx, "#e8b23e")
    for k in range(3): ctx.move_to(x - s * 0.5, y - s * 0.2); ctx.curve_to(x - s, y - s * (0.9 + k * 0.2), x - s * 1.1, y - s * 0.3, x - s * 0.9, y + s * 0.1); ctx.set_source_rgba(*_rgb(("#2a5a3a", "#1f3a5a", "#5a2a18")[k])); ctx.set_line_width(14); ctx.stroke()
    ctx.rectangle(-60, y + s * 0.4, W + 120, 30); _fill(ctx, "#3a2212")

def cinzas(ctx, t, D=0):
    ctx.rectangle(-60, FG - 60, W + 120, 500); _fill(ctx, "#4a4648")
    rnd = random.Random(3)
    for _ in range(60): ctx.arc(rnd.uniform(0, W), FG - 40 + rnd.uniform(0, 260), rnd.uniform(4, 14), 0, 6.3); _fill(ctx, "#6a6668", 0.7)

def flames_bg(ctx, t, D=0):
    for i in range(7): fire(ctx, t + i, D, 80 + i * 155, 1500, 150 + 40 * (i % 3))

def grain_field(ctx, t, D=0):
    ctx.rectangle(-60, 1400, W + 120, 700); _fill(ctx, "#c9a24a")
    for i in range(70):
        x = (i * 37) % (W + 60) - 30; y = 1400 + (i * 53) % 300
        ctx.set_source_rgba(0.85, 0.7, 0.3, 1); ctx.set_line_width(5); ctx.move_to(x, y + 80); ctx.line_to(x + 10 * math.sin(t + i), y); ctx.stroke()

def kitchen(ctx, t, D=0):
    ctx.rectangle(80, 1380, 400, 260); _fill(ctx, "#6b4022")
    for i, x in enumerate((140, 260, 380)): jar(ctx, x, 1380, 110)
    fire(ctx, t, D, 860, 1560, 90); ctx.rectangle(760, 1560, 200, 40); _fill(ctx, "#3a2212")

def rio_cesto(ctx, t, D=0, x=540, y=1400):
    waves2(ctx, 1300, t, amp=10, layers=3, col="#2e6a7a")
    basket(ctx, x + 30 * math.sin(t * 0.8), y + 8 * math.sin(t * 2), 150, t)
    for i in range(9): ctx.set_source_rgba(*_rgb("#4a6a2a")); ctx.set_line_width(10); ctx.move_to(40 + i * 30, 1600); ctx.line_to(60 + i * 30 + 15 * math.sin(t + i), 1120 + (i % 3) * 50); ctx.stroke()

def sea_bg(ctx, t, storm=True):
    sky2(ctx, "tempest" if storm else "aurora", sun=None if storm else (540, 1150), sun_r=260, sun_col="#ffd98a")
    if storm: rain(ctx, t, n=150, a=0.3)

def chicote(ctx, t, D=0, x=760, y=900):
    a = math.sin(t * 6)
    ctx.set_source_rgba(*_rgb("#3a2212")); ctx.set_line_width(10); ctx.move_to(x, y); ctx.curve_to(x - 100, y - 200 * a, x - 250, y + 100, x - 380, y + 160 * a); ctx.stroke()

def CTA(who="fiel", bg="aurora", mood="feliz"):
    def d(ctx, t, D):
        BG(ctx, t, bg); heart(ctx, 540, 800, 100, t, a=P(t, 0.3, 0.4))
        person(ctx, 540, FG, 820, who, "ajoelha_ora", mood, t)
    return _ep(d, [L("CURTE · SEGUE", 0.2, 590, 92, (255, 255, 255)), L("COMENTA AQUI", 0.9, 1080, 96)])

def HOOK(who, bg="noite", pose="maos_rosto", mood="triste", props=()):
    return G(bg, p(who, 540, pose, mood, 1000), pre=props, post=[lambda c, t, D: qmark(c, 860, 760 + 10 * math.sin(t * 2), 120, a=P(t, 0.3, 0.4))])

# ---------------------------------------------------------------- roteiros visuais
_DES = lambda bg="deserto": bg
CENAS = {
 "prodigo_ferida": [
    (HOOK("filho", "noite", "maos_rosto", "triste", [lambda c, t, D: house2(c, 220, 1500, 360, lit=0.4)]), 0),
    (G("verde", p("pai", 330, "pe", "triste", 880), p("filho", 760, "aponta", "bravo", 880, flip=-1, talk=1.0)), 1),
    (G("verde", p("pai", 330, "maos_rosto", "triste", 880), p("filho", 760, "pe", "bravo", 880, flip=-1), pre=[lambda c, t, D: coins(c, 540, 1300, 200, t)]), 3),
    (G("cidade", p("filho", 540, "bracos", "feliz", 880), p("mulher", 230, "bracos", "feliz", 700), p("fiel2", 860, "bracos", "feliz", 700, flip=-1), pre=[feast]), 4),
    (G("cidade", p("filho", 540, "maos_rosto", "medo", 880), p("mulher", 230, "pe", "neutro", 700, to=-200), p("fiel2", 860, "pe", "neutro", 700, flip=-1, to=1300)), 5),
    (G("deserto", p("filho_s", 540, "ajoelha", "triste", 900), pre=[pigs]), 6),
    (G("noite", p("filho_s", 540, "ajoelha_ora", "triste", 900), pre=[lambda c, t, D: house2(c, 820, 1100, 220, lit=0.9 * P(t, 0.2, 1))]), 7),
    (G("aurora", p("filho_s", 540, "maos_rosto", "triste", 760, y=1500, to=540), pre=[road]), 10),
    (G("aurora", p("pai", 540, "segura", "triste", 880), pre=[lambda c, t, D: house2(c, 200, 1500, 340)], post=[lambda c, t, D: None]), 11),
    (G("aurora", p("pai", 300, "bracos", "feliz", 880, to=500), p("filho_s", 900, "pe", "triste", 600, y=1450, flip=-1), pre=[road]), 12),
    (G("ouro", p("pai", 480, "abraca", "feliz", 900), p("filho_s", 640, "abraca", "triste", 860, flip=-1), bm=0.3), 14),
    (G("ouro", p("pai", 330, "bracos", "feliz", 880), p("filho", 720, "pe", "feliz", 860, flip=-1), pre=[feast]), 15),
    (G("ouro", p("pai", 480, "abraca", "feliz", 900), p("filho", 640, "abraca", "feliz", 860, flip=-1), bm=0.35), 16),
    (G("aurora", p("fiel", 540, "pe", "fe", 760, y=1500), pre=[road]), 17),
    (CTA("filho"), 19)],
 "jose_familia": [
    (HOOK("mulher", "noite", "maos_rosto", "triste", [lambda c, t, D: house2(c, 820, 1500, 340, lit=0.4)]), 0),
    (G("deserto", p("irmao", 220, "aponta", "bravo", 820), p("irmao2", 860, "aponta", "bravo", 820, flip=-1), pre=[pit], post=[lambda c, t, D: person(c, 540, 1560, 360, "jose", "bracos", "medo", t, shadow=False)]), 1),
    (G(lambda c, t: (c.rectangle(-60, -60, W + 120, H + 120), _fill(c, "#0a0604"), beam(c, 540, 0, 1700, 300, 380, t, a=0.3)), p("jose", 540, "bracos", "medo", 900)), 2),
    (G("deserto", p("irmao", 300, "pe", "feliz", 760), p("irmao2", 780, "pe", "feliz", 760, flip=-1), pre=[pit, lambda c, t, D: fire(c, t, D, 540, 1660, 90)]), 3),
    (G("deserto", p("jose", 380, "pe", "triste", 820), p("escravo", 760, "segura", "neutro", 820, flip=-1), pre=[lambda c, t, D: camel(c, 840, 1600, 380, t=t, flip=-1), lambda c, t, D: coins(c, 560, 1300, 120, t)], lb=[L("20 MOEDAS", 0.4)]), 4),
    (G(prison, p("jose", 540, "ajoelha", "triste", 900)), 5),
    (G(prison, p("jose", 540, "ajoelha_ora", "triste", 900), bm=0.15), 7),
    (G(prison, p("jose", 540, "ajoelha_ora", "fe", 900), bm=0.45), 8),
    (G(palace, p("farao", 300, "pe", "neutro", 880), p("jose_eg", 760, "aponta", "fe", 880, flip=-1, talk=0.8), pre=[lambda c, t, D: throne(c, 300, FG, 260)]), 9),
    (G("sangue", p("irmao", 300, "pe", "triste", 820), p("irmao2", 540, "pe", "triste", 820), p("irmao", 780, "pe", "triste", 820)), 10),
    (G(palace, p("jose_eg", 540, "pe", "neutro", 900), p("irmao", 220, "ajoelha", "medo", 640), p("irmao2", 860, "ajoelha", "medo", 640, flip=-1)), 12),
    (G("interior", p("jose_eg", 540, "maos_rosto", "triste", 920)), 14),
    (G(palace, p("jose_eg", 540, "bracos", "triste", 900, talk=1.0), p("irmao", 220, "ajoelha", "medo", 640), p("irmao2", 860, "ajoelha", "medo", 640, flip=-1)), 15),
    (G("ouro", p("jose_eg", 460, "abraca", "feliz", 900), p("irmao", 640, "abraca", "triste", 860, flip=-1), bm=0.3), 16),
    (CTA("jose_eg"), 18)],
 "lia": [
    (HOOK("mulher", "interior", "maos_rosto", "triste"), 0),
    (G("verde", p("jaco", 400, "bracos", "feliz", 880), p("raquel", 680, "pe", "feliz", 840, flip=-1), pre=[lambda c, t, D: heart(c, 540, 700, 70, t)]), 1),
    (G("noite", p("lia", 400, "pe", "medo", 840), p("velho", 700, "aponta", "neutro", 880, flip=-1)), 2),
    (G("aurora", p("jaco", 700, "bracos", "bravo", 880, flip=-1, talk=1.0), p("lia", 360, "maos_rosto", "triste", 840)), 3),
    (G("verde", p("jaco", 640, "abraca", "feliz", 880, flip=-1), p("raquel", 480, "abraca", "feliz", 840)), 4),
    (G("interior", p("lia", 200, "pe", "triste", 760), p("jaco", 640, "abraca", "feliz", 860, flip=-1), p("raquel", 500, "abraca", "feliz", 820)), 5),
    (G("interior", p("lia", 540, "segura", "fe", 900), post=[lambda c, t, D: baby(c, 600, 1050, 80, t)], lb=[L("1º FILHO", 0.3)]), 6),
    (G("interior", p("lia", 540, "maos_rosto", "triste", 900)), 7),
    (G("interior", p("lia", 540, "segura", "triste", 900), post=[lambda c, t, D: baby(c, 600, 1050, 80, t)], lb=[L("2º FILHO", 0.2)]), 8),
    (G("interior", p("lia", 540, "segura", "triste", 900), post=[lambda c, t, D: baby(c, 600, 1050, 80, t)], lb=[L("3º FILHO", 0.2)]), 9),
    (G("tempest", p("lia", 540, "ajoelha", "triste", 900)), 10),
    (G("ouro", p("lia", 540, "bracos", "feliz", 920), bm=0.4, lb=[L("4º FILHO", 0.2)]), 12),
    (G("ouro", p("lia", 540, "segura", "feliz", 920), post=[lambda c, t, D: baby(c, 600, 1050, 80, t)], lb=[L("JUDÁ", 0.2, 560, 150)]), 13),
    (G("aurora", p("lia", 540, "ora", "fe", 920), bm=0.3), 14),
    (G(palace, p("davi", 540, "pe", "feliz", 900, pal=dict(PALS["rei"]))), 15),
    (G("ceu", p("jesus", 540, "bracos", "feliz", 920), bm=0.4), 17),
    (G("ouro", p("lia", 540, "bracos", "feliz", 920), bm=0.4), 18),
    (CTA("lia"), 19)],
 "agar": [
    (HOOK("mulher", "noite", "segura", "triste"), 0),
    (G("aurora", p("agar", 360, "segura", "triste", 840), p("menino", 520, "pe", "medo", 520), p("velho", 800, "aponta", "bravo", 880, flip=-1), pre=[lambda c, t, D: tent(c, t, D, 860, FG, 420)]), 1),
    (G("deserto", p("agar", 520, "segura", "triste", 860, to=420), p("menino", 680, "pe", "triste", 520, to=580)), 2),
    (G("deserto", p("agar", 540, "segura", "medo", 900), post=[lambda c, t, D: label_none()]), 3),
    (G("sangue", p("menino", 540, "cai", "triste", 600, y=1660)), 4),
    (G("sangue", p("agar", 700, "maos_rosto", "triste", 900, flip=-1), pre=[lambda c, t, D: palm(c, 250, 1640, 360)], post=[lambda c, t, D: person(c, 260, 1700, 380, "menino", "cai", "triste", t, shadow=False)]), 5),
    (G("noite", p("agar", 540, "ajoelha", "triste", 900)), 6),
    (G("noite", p("agar", 540, "ajoelha", "triste", 900), bm=0.35), 7),
    (G("ouro", p("anjo", 540, "bracos", "feliz", 780, y=1100), p("agar", 760, "ajoelha_ora", "fe", 700)), 8),
    (G("ouro", p("agar", 420, "segura", "fe", 880), p("menino", 640, "pe", "feliz", 560), bm=0.3), 9),
    (G("aurora", p("agar", 300, "bracos", "feliz", 880), pre=[lambda c, t, D: well(c, t, D, 720, 1640, 220)], bm=0.25), 10),
    (G("ouro", p("agar", 540, "ora", "fe", 920), bm=0.45, lb=[L("O DEUS QUE ME VÊ", 0.3, 520, 96)]), 11),
    (CTA("agar"), 13)],
 "absalao": [
    (HOOK("pai", "noite", "maos_rosto", "triste"), 0),
    (G(palace, p("rei", 360, "pe", "feliz", 880), p("absalao", 720, "pe", "neutro", 860, flip=-1)), 1),
    (G("cidade", p("absalao", 540, "aponta", "bravo", 900, talk=0.8)), 2),
    (G("cidade", p("absalao", 540, "bracos", "feliz", 900), pre=[lambda c, t, D: povo(c, 60, 1020, FG + 40, 520, 6, t)]), 3),
    (G("sangue", p("absalao", 540, "aponta", "bravo", 900), pre=[lambda c, t, D: povo(c, 60, 1020, FG + 40, 520, 7, t, walk=True)]), 4),
    (G("tempest", p("rei", 540, "maos_rosto", "triste", 880, to=420)), 5),
    (G("tempest", p("rei", 540, "ajoelha", "triste", 900)), 6),
    (G("sangue", p("rei", 540, "aponta", "triste", 880, talk=0.8), p("soldado", 220, "pe", "neutro", 700), p("soldado", 860, "pe", "neutro", 700, flip=-1)), 7),
    (G("verde", pre=[lambda c, t, D: tree2(c, t, D, 540, FG, 1300)], post=[lambda c, t, D: person(c, 640, 1000, 700, "absalao", "bracos", "medo", t, shadow=False)]), 8),
    (G("interior", p("soldado", 540, "pe", "neutro", 880, talk=0.8), p("rei", 860, "pe", "medo", 860, flip=-1)), 10),
    (G("noite", p("rei", 540, "maos_rosto", "triste", 960)), 11),
    (G("noite", p("rei", 540, "ajoelha", "triste", 960), bm=0.2), 12),
    (G("aurora", p("pai", 480, "abraca", "feliz", 900), p("filho", 640, "abraca", "feliz", 860, flip=-1)), 13),
    (CTA("pai"), 15)],
 "mefibosete": [
    (HOOK("fiel", "noite", "maos_rosto", "triste"), 0),
    (G("sangue", p("crianca", 540, "pe", "medo", 560), pre=[lambda c, t, D: povo(c, 60, 1020, FG + 40, 500, 5, t, panic=1)]), 1),
    (G("tempest", p("mulher2", 540, "segura", "medo", 880, to=700), post=[lambda c, t, D: person(c, 380, 1700, 360, "crianca", "cai", "triste", t, shadow=False)]), 2),
    (G("deserto", p("mefi", 540, "ajoelha", "triste", 880)), 3),
    (G("deserto", p("mefi", 540, "maos_rosto", "triste", 880), lb=[L("LO-DEBAR", 0.3, 560, 120)]), 4),
    (G(palace, p("rei", 540, "pe", "neutro", 900, talk=0.8), pre=[lambda c, t, D: throne(c, 540, FG, 280)]), 5),
    (G("deserto", p("soldado", 700, "aponta", "neutro", 820, flip=-1), p("mefi", 380, "ajoelha", "medo", 820)), 6),
    (G(palace, p("mefi", 540, "ajoelha", "medo", 820, to=520)), 7),
    (G(palace, p("rei", 760, "pe", "neutro", 900, flip=-1), p("mefi", 360, "ajoelha_ora", "medo", 720), lb=[L("CACHORRO MORTO?", 0.4, 520, 100)]), 8),
    (G(palace, p("rei", 640, "bracos", "feliz", 900, flip=-1, talk=0.8), p("mefi", 360, "ajoelha_ora", "fe", 720), bm=0.25), 9),
    (G(palace, p("rei", 540, "aponta", "feliz", 900), pre=[lambda c, t, D: chest(c, 220, FG, 180, t)]), 10),
    (G(palace, p("rei", 300, "bracos", "feliz", 860), p("mefi", 760, "pe", "feliz", 840, flip=-1), pre=[feast]), 11),
    (G("ouro", p("mefi", 540, "bracos", "feliz", 920), bm=0.4), 12),
    (CTA("mefi"), 14)],
 "lazaro": [
    (HOOK("mulher", "noite", "ajoelha_ora", "triste"), 0),
    (T_cama("lazaro"), 1),
    (G("aurora", p("marta", 360, "aponta", "fe", 840), p("mariab", 700, "ora", "fe", 820, flip=-1), pre=[road]), 2),
    (G("verde", p("jesus", 540, "pe", "neutro", 900)), 3),
    (G("noite", p("marta", 360, "maos_rosto", "triste", 840), p("mariab", 700, "maos_rosto", "triste", 820, flip=-1), lb=[L("+2 DIAS", 0.2)]), 4),
    (G("sangue", pre=[lambda c, t, D: tomb(c, t, D, 0.0)], lb=[L("LÁZARO MORREU", 0.2, 560, 100)]), 5),
    (G("tempest", p("marta", 380, "maos_rosto", "triste", 860), p("mariab", 700, "ajoelha", "triste", 820, flip=-1)), 6),
    (G("aurora", p("jesus", 540, "pe", "triste", 900, to=600), lb=[L("4 DIAS DEPOIS", 0.2)]), 8),
    (G("aurora", p("jesus", 700, "pe", "triste", 900, flip=-1), p("marta", 360, "aponta", "triste", 860, talk=1.0)), 9),
    (G("aurora", p("jesus", 700, "pe", "triste", 900, flip=-1), p("mariab", 380, "ajoelha", "triste", 760)), 10),
    (G("sangue", p("jesus", 540, "maos_rosto", "triste", 940)), 11),
    (G("ouro", p("jesus", 300, "aponta", "fe", 860, talk=1.0), pre=[lambda c, t, D: tomb(c, t, D, clamp(t / max(D, 0.1)))], bm=0.2), 13),
    (G("ouro", p("jesus", 260, "bracos", "feliz", 820), p("lazaro", 600, "pe", "neutro", 820, fade=0.2), pre=[lambda c, t, D: tomb(c, t, D, 1.0)], bm=0.4), 14),
    (G("aurora", p("fiel", 540, "ajoelha_ora", "fe", 900), bm=0.35), 15),
    (CTA("mariab"), 17)],
 "pedro_nega": [
    (HOOK("fiel", "noite", "maos_rosto", "triste"), 0),
    (G("interior", p("pedro", 380, "bracos", "fe", 880, talk=1.0), p("jesus", 720, "pe", "triste", 880, flip=-1)), 1),
    (G("noite", p("jesus", 540, "pe", "triste", 880), p("soldado", 260, "segura", "bravo", 820), p("soldado", 820, "segura", "bravo", 820, flip=-1), pre=[torches]), 2),
    (G("noite", p("pedro", 540, "bracos", "medo", 880, talk=1.0), p("mulher2", 220, "aponta", "neutro", 700), pre=[lambda c, t, D: fire(c, t, D, 860, 1660, 100)]), 3),
    (G("noite", p("pedro", 540, "bracos", "bravo", 900, talk=1.0), p("soldado", 860, "aponta", "neutro", 760, flip=-1), pre=[lambda c, t, D: fire(c, t, D, 220, 1660, 100)], lb=[L("3ª VEZ", 0.2)]), 4),
    (G("aurora", pre=[rooster]), 5),
    (G("noite", p("jesus", 760, "pe", "triste", 860, flip=-1), p("pedro", 300, "maos_rosto", "medo", 860)), 6),
    (G("tempest", p("pedro", 540, "ajoelha", "triste", 920)), 7),
    (G(lambda c, t: sea_bg(c, t, False), pre=[lambda c, t, D: boat(c, 540, 1360, 380, rock=0.03 * math.sin(t)), lambda c, t, D: waves2(c, 1440, t, amp=10)], post=[lambda c, t, D: person(c, 540, 1330, 520, "pedro", "segura", "triste", t, shadow=False)]), 9),
    (G("aurora", p("jesus", 360, "bracos", "feliz", 880), p("pedro", 760, "pe", "medo", 860, flip=-1), pre=[lambda c, t, D: fire(c, t, D, 560, 1660, 90)]), 10),
    (G("aurora", p("jesus", 380, "aponta", "fe", 880, talk=1.0), p("pedro", 720, "ajoelha", "triste", 760, flip=-1), pre=[lambda c, t, D: fire(c, t, D, 560, 1660, 90)], lb=[L("ME AMA?", 0.3, 560, 130)]), 11),
    (G("ouro", p("jesus", 460, "abraca", "feliz", 900), p("pedro", 640, "abraca", "fe", 860, flip=-1), bm=0.3), 13),
    (G("ouro", p("pedro", 540, "bracos", "fe", 920), pre=[lambda c, t, D: church(c, 540, 1500, 620, t)], bm=0.3), 15),
    (CTA("pedro"), 17)],
 "jo": [
    (HOOK("fiel", "tempest", "maos_rosto", "triste"), 0),
    (G("ouro", p("jo", 540, "bracos", "feliz", 900), pre=[lambda c, t, D: camel(c, 180, 1640, 300, t=t), lambda c, t, D: sheep(c, 860, 1680, 150, t, -1), lambda c, t, D: chest(c, 900, 1500, 120, t)]), 1),
    (G("ouro", p("jo", 760, "pe", "medo", 880, flip=-1), p("escravo", 320, "bracos", "medo", 820, talk=1.0)), 2),
    (G("sangue", p("escravo", 540, "bracos", "medo", 860, talk=1.0), pre=[flames_bg]), 3),
    (G("sangue", pre=[lambda c, t, D: camel(c, 540 + 300 * clamp(t / max(D, 0.1)), 1640, 380, t=t)], post=[lambda c, t, D: povo(c, 600, 1060, FG + 30, 560, 3, t, walk=True)]), 5),
    (G("tempest", p("escravo", 540, "maos_rosto", "triste", 900, talk=1.0), pre=[lambda c, t, D: house2(c, 540, 1500, 500, lit=0.0)]), 6),
    (G("tempest", p("jo", 540, "ajoelha", "triste", 920), lb=[L("10 FILHOS", 0.3)]), 7),
    (G("tempest", p("jo", 540, "ajoelha_ora", "triste", 920), bm=0.2), 8),
    (G("sangue", p("jo", 540, "ajoelha", "triste", 900), pre=[cinzas]), 9),
    (G("sangue", p("jo", 380, "ajoelha", "triste", 760), p("mulher", 760, "aponta", "bravo", 880, flip=-1, talk=1.0), pre=[cinzas]), 11),
    (G("sangue", p("jo", 540, "ajoelha", "triste", 760), p("velho", 200, "aponta", "bravo", 800), p("fiel2", 860, "aponta", "bravo", 800, flip=-1), pre=[cinzas]), 12),
    (G("noite", p("jo", 540, "ajoelha_ora", "fe", 900), bm=0.35), 13),
    (G("ouro", p("jo", 540, "bracos", "feliz", 900), pre=[lambda c, t, D: chest(c, 200, FG, 160, t), lambda c, t, D: sheep(c, 860, 1680, 150, t, -1)], bm=0.3, lb=[L("EM DOBRO", 0.3, 560, 130)]), 14),
    (G("aurora", p("jo", 540, "bracos", "feliz", 880), p("crianca", 260, "bracos", "feliz", 540), p("crianca2", 820, "bracos", "feliz", 540, flip=-1)), 15),
    (CTA("jo"), 17)],
 "ana": [
    (HOOK("mulher", "noite", "maos_rosto", "triste"), 0),
    (G("interior", p("ana", 540, "maos_rosto", "triste", 900)), 1),
    (G("interior", p("penina", 300, "aponta", "bravo", 860, talk=1.0), p("crianca", 140, "pe", "neutro", 500), p("ana", 760, "maos_rosto", "triste", 860, flip=-1)), 2),
    (G("interior", p("ana", 540, "maos_rosto", "triste", 880), pre=[lambda c, t, D: table(c, 540, FG, 700, 0)]), 3),
    (G("interior", p("elcana", 360, "bracos", "neutro", 880, talk=1.0), p("ana", 740, "maos_rosto", "triste", 840, flip=-1)), 4),
    (G("noite", p("ana", 540, "ajoelha", "triste", 900)), 6),
    (G("aurora", p("ana", 540, "ajoelha_ora", "triste", 900), pre=[lambda c, t, D: candle(c, 220, 1500, 60, t), lambda c, t, D: candle(c, 860, 1500, 60, t)]), 7),
    (G("interior", p("eli", 760, "aponta", "bravo", 880, flip=-1, talk=1.0), p("ana", 360, "ajoelha_ora", "triste", 760)), 8),
    (G("interior", p("ana", 380, "ora", "triste", 860, talk=1.0), p("eli", 760, "pe", "neutro", 880, flip=-1)), 9),
    (G("ouro", p("ana", 540, "ajoelha_ora", "fe", 900), bm=0.4), 11),
    (G("aurora", p("ana", 540, "pe", "feliz", 900)), 12),
    (G("ouro", p("ana", 540, "segura", "feliz", 920), post=[lambda c, t, D: baby(c, 600, 1050, 80, t)], bm=0.35, lb=[L("SAMUEL", 0.3, 560, 140)]), 13),
    (G("aurora", p("ana", 540, "ora", "fe", 920), bm=0.3), 14),
    (CTA("ana"), 15)],
 "samaritana": [
    (HOOK("mulher", "interior", "maos_rosto", "triste"), 0),
    (G("aurora", p("mulher", 300, "segura", "feliz", 760), p("mulher2", 540, "segura", "feliz", 760), p("rute", 780, "segura", "feliz", 760, flip=-1), pre=[lambda c, t, D: well(c, t, D, 540, 1700, 200)]), 1),
    (G("deserto", p("samar", 540, "segura", "triste", 900, to=480), lb=[L("MEIO-DIA", 0.2)]), 2),
    (G("cidade", p("samar", 540, "maos_rosto", "triste", 880), p("mulher", 220, "aponta", "bravo", 640), p("mulher2", 860, "aponta", "bravo", 640, flip=-1)), 3),
    (G("noite", p("samar", 540, "maos_rosto", "triste", 900), lb=[L("5 MARIDOS", 0.3)]), 4),
    (G("deserto", p("jesus", 760, "pe", "neutro", 860, flip=-1), pre=[lambda c, t, D: well(c, t, D, 420, 1700, 220)]), 5),
    (G("deserto", p("jesus", 760, "aponta", "feliz", 860, flip=-1, talk=1.0), p("samar", 300, "segura", "medo", 840), pre=[lambda c, t, D: well(c, t, D, 540, 1720, 160)]), 7),
    (G("deserto", p("samar", 300, "bracos", "neutro", 840, talk=1.0), p("jesus", 760, "pe", "neutro", 860, flip=-1), pre=[lambda c, t, D: well(c, t, D, 540, 1720, 160)]), 8),
    (G("ouro", p("jesus", 700, "bracos", "feliz", 880, flip=-1, talk=1.0), p("samar", 320, "pe", "fe", 840), pre=[lambda c, t, D: well(c, t, D, 540, 1720, 160)], bm=0.25), 9),
    (G("deserto", p("jesus", 700, "aponta", "neutro", 880, flip=-1, talk=1.0), p("samar", 320, "maos_rosto", "triste", 840)), 10),
    (G("sangue", p("jesus", 700, "pe", "triste", 880, flip=-1, talk=1.0), p("samar", 320, "maos_rosto", "medo", 840)), 12),
    (G("ouro", p("jesus", 700, "bracos", "feliz", 880, flip=-1), p("samar", 340, "ajoelha_ora", "fe", 760), bm=0.3), 14),
    (G("cidade", p("samar", 540, "bracos", "feliz", 900, to=600), p("fiel", 180, "pe", "neutro", 640, fade=0.4), p("mulher", 900, "pe", "neutro", 640, flip=-1, fade=0.6)), 15),
    (G("ouro", p("jesus", 540, "bracos", "feliz", 920), bm=0.4), 17),
    (CTA("samar"), 18)],
 "adultera": [
    (HOOK("mulher", "cidade", "maos_rosto", "medo"), 0),
    (G("cidade", p("adult", 540, "cai", "medo", 820, y=1640), p("fariseu", 240, "aponta", "bravo", 860), p("fariseu", 840, "segura", "bravo", 860, flip=-1)), 1),
    (G("cidade", p("adult", 540, "maos_rosto", "medo", 880), lb=[L("ADULTÉRIO", 0.2)]), 2),
    (G("cidade", p("jesus", 760, "pe", "neutro", 880, flip=-1), p("adult", 420, "ajoelha", "medo", 680), p("fariseu", 160, "aponta", "bravo", 820, talk=1.0)), 3),
    (G("cidade", pre=[lambda c, t, D: povo(c, 40, 1040, FG + 30, 640, 6, t)], post=[lambda c, t, D: stones(c, t, D, ((200, 1180), (420, 1160), (650, 1170), (880, 1180)), 40)]), 5),
    (G("cidade", p("adult", 540, "ajoelha", "medo", 820), pre=[lambda c, t, D: stones(c, t, D)]), 6),
    (G("cidade", p("jesus", 540, "ajoelha", "neutro", 880), lb=[L("...", 0.4, 560, 150)]), 7),
    (G("cidade", p("fariseu", 300, "aponta", "bravo", 860, talk=1.0), p("fariseu", 780, "aponta", "bravo", 860, flip=-1, talk=1.0)), 9),
    (G("ouro", p("jesus", 540, "aponta", "fe", 920, talk=1.0), bm=0.3), 10),
    (G("cidade", p("jesus", 540, "ajoelha", "neutro", 880)), 11),
    (G("noite", p("fariseu", 540, "pe", "medo", 900), lb=[L("SILÊNCIO", 0.2)]), 12),
    (G("cidade", pre=[lambda c, t, D: stones(c, t, D, ((360, FG - 10), (720, FG - 10)), 44, fall=0.1)]), 13),
    (G("cidade", p("fariseu", 300, "pe", "triste", 820, to=-200), p("fariseu", 760, "pe", "triste", 820, flip=-1, to=1300)), 15),
    (G("aurora", p("jesus", 700, "pe", "feliz", 900, flip=-1, talk=1.0), p("adult", 340, "ajoelha", "medo", 740)), 17),
    (G("aurora", p("adult", 340, "ajoelha_ora", "fe", 740, talk=0.6), p("jesus", 700, "pe", "feliz", 900, flip=-1)), 19),
    (G("ouro", p("jesus", 700, "bracos", "feliz", 900, flip=-1, talk=1.0), p("adult", 360, "pe", "fe", 860), bm=0.3), 20),
    (G("cidade", p("fiel", 540, "aponta", "bravo", 900), pre=[lambda c, t, D: stones(c, t, D, ((760, 1150),), 40)]), 22),
    (G("ouro", p("jesus", 540, "bracos", "feliz", 920), bm=0.4), 23),
    (CTA("adult"), 25)],
 "zaqueu_ferida": [
    (HOOK("fiel", "cidade", "maos_rosto", "triste"), 0),
    (G("cidade", p("zaqueu", 540, "segura", "feliz", 760), pre=[lambda c, t, D: chest(c, 760, FG, 160, t)]), 1),
    (G("cidade", p("zaqueu", 380, "aponta", "bravo", 760), p("fiel", 760, "maos_rosto", "triste", 880, flip=-1), pre=[lambda c, t, D: coins(c, 560, 1300, 140, t)]), 2),
    (G("interior", p("zaqueu", 540, "pe", "triste", 760), pre=[lambda c, t, D: table(c, 540, FG, 700, 0)]), 3),
    (G("cidade", p("zaqueu", 540, "pe", "triste", 740), p("fiel", 180, "pe", "bravo", 820, flip=-1), p("mulher", 900, "pe", "bravo", 820)), 4),
    (G("cidade", p("jesus", 540, "pe", "feliz", 880), pre=[lambda c, t, D: povo(c, 40, 1040, FG + 30, 620, 6, t)]), 5),
    (G("cidade", p("zaqueu", 540, "bracos", "medo", 600, y=1560), pre=[lambda c, t, D: povo(c, 40, 1040, FG + 30, 820, 6, t)]), 6),
    (G("verde", pre=[lambda c, t, D: tree2(c, t, D, 540, FG, 1300)], post=[lambda c, t, D: person(c, 700, 980, 460, "zaqueu", "segura", "neutro", t, shadow=False)]), 7),
    (G("verde", p("jesus", 360, "aponta", "feliz", 880, talk=1.0), pre=[lambda c, t, D: tree2(c, t, D, 700, FG, 1300)], post=[lambda c, t, D: person(c, 820, 980, 420, "zaqueu", "pe", "medo", t, shadow=False)]), 8),
    (G("cidade", pre=[lambda c, t, D: povo(c, 40, 1040, FG + 30, 700, 6, t, panic=1)]), 10),
    (G("cidade", p("zaqueu", 380, "bracos", "feliz", 760), p("jesus", 720, "bracos", "feliz", 880, flip=-1)), 11),
    (G("cidade", p("zaqueu", 540, "segura", "feliz", 780), pre=[lambda c, t, D: coins(c, 540, 1450, 260, t, 18)], lb=[L("METADE AOS POBRES", 0.3, 560, 90)]), 12),
    (G("cidade", p("zaqueu", 540, "bracos", "feliz", 780), lb=[L("4X MAIS", 0.2, 560, 140)]), 13),
    (G("ouro", p("jesus", 640, "abraca", "feliz", 900, flip=-1), p("zaqueu", 460, "abraca", "feliz", 760), bm=0.35), 14),
    (G("ouro", p("jesus", 540, "bracos", "feliz", 920), bm=0.4), 16),
    (CTA("zaqueu"), 17)],
 "noemi": [
    (HOOK("mulher", "noite", "maos_rosto", "triste"), 0),
    (G("deserto", p("elcana", 300, "pe", "neutro", 860), p("noemi", 520, "pe", "neutro", 820), p("filho", 720, "pe", "neutro", 700), p("crianca", 880, "pe", "neutro", 600), pre=[road]), 1),
    (G("tempest", p("noemi", 540, "maos_rosto", "triste", 880), pre=[lambda c, t, D: tomb(c, t, D, 0.0)]), 2),
    (G("tempest", p("noemi", 540, "ajoelha", "triste", 880), lb=[L("OS DOIS FILHOS", 0.2, 560, 100)]), 3),
    (G("sangue", p("noemi", 540, "pe", "triste", 880), p("rute", 240, "maos_rosto", "triste", 760), p("mulher2", 840, "maos_rosto", "triste", 760, flip=-1)), 4),
    (G("deserto", p("noemi", 540, "aponta", "triste", 880, talk=1.0), p("rute", 240, "pe", "triste", 760), p("mulher2", 840, "pe", "triste", 760, flip=-1)), 5),
    (G("deserto", p("noemi", 540, "pe", "triste", 880), p("mulher2", 840, "pe", "triste", 760, to=1300)), 6),
    (G("aurora", p("noemi", 640, "abraca", "triste", 880, flip=-1), p("rute", 460, "abraca", "fe", 820)), 7),
    (G("aurora", p("rute", 540, "ora", "fe", 900, talk=1.0), bm=0.3), 8),
    (G("cidade", p("noemi", 540, "pe", "triste", 880), p("mulher", 220, "aponta", "neutro", 700), p("mulher2", 860, "aponta", "neutro", 700, flip=-1)), 9),
    (G("sangue", p("noemi", 540, "maos_rosto", "triste", 920), lb=[L("MARA = AMARGA", 0.3, 560, 100)]), 11),
    (G("tempest", p("noemi", 540, "ajoelha", "triste", 900)), 12),
    (G("aurora", p("rute", 540, "segura", "fe", 860), pre=[grain_field], bm=0.25), 13),
    (G("ouro", p("boaz", 420, "abraca", "feliz", 880), p("rute", 620, "abraca", "feliz", 840, flip=-1), bm=0.25), 14),
    (G("ouro", p("noemi", 540, "segura", "feliz", 900), post=[lambda c, t, D: baby(c, 600, 1060, 80, t)], bm=0.4), 15),
    (G(palace, p("rei", 540, "pe", "feliz", 900), lb=[L("REI DAVI", 0.3, 560, 120)]), 16),
    (G("aurora", p("noemi", 540, "ora", "fe", 900), bm=0.3), 17),
    (CTA("noemi"), 18)],
 "nata": [
    (HOOK("fiel", "noite", "maos_rosto", "medo"), 0),
    (G("noite", p("rei", 540, "pe", "neutro", 900), pre=[lambda c, t, D: house2(c, 860, 1300, 260, lit=1.0)]), 1),
    (G("cidade", p("urias", 380, "pe", "neutro", 880), p("bate", 700, "pe", "neutro", 840, flip=-1)), 2),
    (G(palace, p("rei", 400, "pe", "neutro", 880), p("bate", 700, "maos_rosto", "medo", 840, flip=-1)), 3),
    (G("sangue", p("urias", 540, "segura", "neutro", 880), pre=[lambda c, t, D: povo(c, 40, 1040, FG + 30, 600, 6, t, panic=1)]), 4),
    (G(palace, p("rei", 420, "pe", "feliz", 880), p("bate", 660, "pe", "neutro", 840, flip=-1), pre=[lambda c, t, D: throne(c, 420, FG, 240)]), 5),
    (G("noite", p("rei", 540, "pe", "neutro", 900), lb=[L("NINGUÉM SABIA", 0.2, 560, 100)]), 6),
    (G(palace, p("nata", 380, "aponta", "neutro", 880, talk=1.0), p("rei", 760, "pe", "neutro", 880, flip=-1), pre=[lambda c, t, D: throne(c, 760, FG, 240)]), 7),
    (G("verde", p("fiel", 540, "segura", "feliz", 860), pre=[lambda c, t, D: sheep(c, 640, 1340, 150, t, -1)]), 8),
    (G("sangue", p("velho", 540, "segura", "bravo", 880), p("fiel", 860, "maos_rosto", "triste", 760, flip=-1)), 9),
    (G(palace, p("rei", 540, "aponta", "bravo", 920, talk=1.0)), 10),
    (G("sangue", p("nata", 540, "aponta", "bravo", 960, talk=1.0), lb=[L("VOCÊ É ESSE HOMEM", 0.4, 560, 96)]), 11),
    (G("tempest", p("rei", 540, "ajoelha", "triste", 920)), 12),
    (G("noite", p("rei", 540, "ajoelha_ora", "triste", 920), bm=0.25), 14),
    (G("ouro", p("rei", 540, "ajoelha_ora", "fe", 920), pre=[lambda c, t, D: scroll(c, 540, 700, 420, t)], bm=0.35, lb=[L("SALMO 51", 0.3, 1060, 110)]), 15),
    (G("noite", p("fiel", 540, "maos_rosto", "triste", 920)), 16),
    (G("ouro", p("fiel", 540, "bracos", "feliz", 920), bm=0.4), 17),
    (CTA("rei"), 18)],
 "ladrao": [
    (HOOK("fiel", "tempest", "maos_rosto", "triste"), 0),
    (G("sangue", pre=[lambda c, t, D: crosses(c, t, D)]), 1),
    (G("sangue", pre=[lambda c, t, D: crosses(c, t, D, sides=False)], bm=0.25), 2),
    (G("tempest", pre=[lambda c, t, D: crosses(c, t, D)]), 3),
    (G("tempest", pre=[lambda c, t, D: crosses(c, t, D)], lb=[L("SALVA A SI MESMO!", 0.3, 1250, 90)]), 4),
    (G("tempest", pre=[lambda c, t, D: crosses(c, t, D)], bm=0.15), 5),
    (G("sangue", pre=[lambda c, t, D: crosses(c, t, D)], bm=0.2), 7),
    (G("noite", pre=[lambda c, t, D: crosses(c, t, D)], bm=0.3, lb=[L("LEMBRA DE MIM", 0.5, 1250, 100)]), 8),
    (G("noite", p("ladrao", 540, "maos_rosto", "triste", 960)), 9),
    (G("tempest", p("ladrao", 540, "ajoelha", "triste", 920)), 11),
    (G("ouro", pre=[lambda c, t, D: crosses(c, t, D, dark=False)], bm=0.45, lb=[L("HOJE MESMO", 0.4, 1250, 120)]), 13),
    (G("ouro", p("ladrao", 460, "pe", "feliz", 880), p("jesus", 680, "bracos", "feliz", 900, flip=-1), bm=0.4), 14),
    (G("aurora", p("fiel", 540, "ajoelha_ora", "fe", 900), bm=0.35), 15),
    (CTA("fiel"), 16)],
 "leprosos": [
    (HOOK("fiel", "noite", "maos_rosto", "triste"), 0),
    (G("deserto", pre=[lambda c, t, D: [person(c, 120 + i * 105, FG + (i % 2) * 20, 520, "leproso", "maos_rosto" if i % 3 else "pe", "triste", t + i, shadow=False) for i in range(9)]]), 1),
    (G("deserto", p("leproso", 540, "maos_rosto", "triste", 900), pre=[lambda c, t, D: povo(c, 700, 1040, FG + 30, 520, 3, t, face=1, walk=True)]), 2),
    (G("deserto", p("jesus", 800, "pe", "neutro", 820, flip=-1), pre=[lambda c, t, D: [person(c, 120 + i * 90, FG, 560, "leproso", "bracos", "medo", t + i, shadow=False, talk=1.0) for i in range(6)]]), 3),
    (G("ouro", p("jesus", 540, "aponta", "feliz", 920, talk=1.0), bm=0.3), 4),
    (G("aurora", pre=[road, lambda c, t, D: povo(c, 140, 940, FG + 30, 600, 6, t, walk=True)], bm=0.3), 5),
    (G("aurora", pre=[lambda c, t, D: povo(c, 60, 1020, FG + 30, 640, 7, t)], lb=[L("10 CURADOS", 0.3)]), 6),
    (G("verde", p("fiel", 400, "abraca", "feliz", 880), p("mulher", 600, "abraca", "feliz", 840, flip=-1), p("crianca", 820, "bracos", "feliz", 500)), 8),
    (G("aurora", pre=[road, lambda c, t, D: povo(c, 200, 900, FG + 30, 560, 6, t, walk=True)]), 9),
    (G("aurora", p("fiel2", 540, "pe", "neutro", 900)), 10),
    (G("aurora", p("fiel2", 700, "bracos", "feliz", 900, to=380, flip=-1)), 11),
    (G("ouro", p("jesus", 720, "pe", "feliz", 880, flip=-1), p("fiel2", 380, "ajoelha_ora", "fe", 760), bm=0.3), 12),
    (G("ouro", p("jesus", 540, "aponta", "neutro", 920, talk=1.0), lb=[L("ONDE ESTÃO OS 9?", 0.3, 560, 100)]), 14),
    (G("noite", p("fiel", 540, "pe", "neutro", 880, to=900, flip=-1)), 16),
    (G("ouro", p("fiel", 540, "ajoelha_ora", "feliz", 900), bm=0.4), 18),
    (CTA("fiel2"), 19)],
 "caim": [
    (HOOK("fiel", "sangue", "maos_rosto", "bravo"), 0),
    (G("verde", p("caim", 360, "pe", "neutro", 880), p("abel", 700, "pe", "feliz", 860, flip=-1)), 1),
    (G("verde", p("caim", 220, "segura", "neutro", 760), p("abel", 860, "segura", "feliz", 760, flip=-1), pre=[lambda c, t, D: altar(c, t, D, 540, 200)]), 2),
    (G("ouro", p("abel", 540, "ajoelha_ora", "feliz", 900), pre=[lambda c, t, D: altar(c, t, D, 840, 160)], bm=0.4), 3),
    (G("tempest", p("caim", 540, "pe", "bravo", 900), pre=[lambda c, t, D: altar(c, t, D, 840, 160, flame=False, smoke=True)]), 4),
    (G("sangue", p("caim", 540, "maos_rosto", "bravo", 940)), 5),
    (G("sangue", p("caim", 540, "pe", "bravo", 900), bm=0.3), 6),
    (G("noite", p("caim", 540, "pe", "bravo", 900), pre=[lambda c, t, D: house2(c, 540, 1500, 760, lit=0.0)], lb=[L("O PECADO ESTÁ NA PORTA", 0.3, 560, 80)]), 7),
    (G("tempest", p("caim", 540, "pe", "bravo", 900, flip=-1)), 9),
    (G("sangue", p("caim", 380, "aponta", "neutro", 860), p("abel", 700, "pe", "feliz", 860, flip=-1, to=760)), 10),
    (G("sangue", p("caim", 540, "pe", "bravo", 920), post=[lambda c, t, D: person(c, 840, 1720, 520, "abel", "cai", "triste", t, shadow=False)]), 11),
    (G("noite", p("caim", 540, "pe", "medo", 900), bm=0.3, lb=[L("ONDE ESTÁ SEU IRMÃO?", 0.3, 560, 90)]), 12),
    (G("noite", p("caim", 540, "pe", "bravo", 900, talk=1.0)), 13),
    (G("interior", p("irmao", 300, "pe", "bravo", 860), p("irmao2", 780, "pe", "bravo", 860, flip=-1)), 14),
    (G("interior", p("irmao", 160, "pe", "bravo", 820, flip=-1), p("irmao2", 920, "pe", "bravo", 820)), 16),
    (G("aurora", p("irmao", 460, "abraca", "triste", 880), p("irmao2", 640, "abraca", "triste", 860, flip=-1), bm=0.3), 18),
    (CTA("abel"), 20)],
 "esau": [
    (HOOK("fiel", "noite", "maos_rosto", "triste"), 0),
    (G("interior", p("velho", 380, "segura", "neutro", 860), p("jaco", 720, "ajoelha", "medo", 760, flip=-1)), 1),
    (G("sangue", p("esau", 540, "bracos", "bravo", 940, talk=1.0)), 2),
    (G("noite", p("jaco", 540, "pe", "medo", 880, to=240)), 3),
    (G("deserto", p("jaco", 540, "pe", "triste", 880), lb=[L("20 ANOS", 0.3, 560, 140)]), 4),
    (G("noite", p("jaco", 540, "maos_rosto", "triste", 900)), 5),
    (G("aurora", p("jaco", 540, "pe", "fe", 880), bm=0.3), 6),
    (G("deserto", p("jaco", 300, "pe", "medo", 860), p("escravo", 760, "aponta", "medo", 820, flip=-1, talk=1.0), lb=[L("400 HOMENS", 0.3)]), 7),
    (G("tempest", p("jaco", 540, "maos_rosto", "medo", 920)), 8),
    (G("noite", p("jaco", 540, "ajoelha_ora", "medo", 900), bm=0.25), 9),
    (G("aurora", p("jaco", 240, "pe", "medo", 760), p("esau", 900, "pe", "neutro", 640, flip=-1), pre=[lambda c, t, D: povo(c, 760, 1060, FG + 30, 520, 4, t, face=-1)]), 10),
    (G("aurora", p("jaco", 400, "ajoelha", "medo", 760), p("esau", 860, "pe", "neutro", 760, flip=-1), lb=[L("7 VEZES", 0.2)]), 11),
    (G("aurora", p("esau", 860, "bracos", "triste", 880, flip=-1, to=600)), 13),
    (G("ouro", p("jaco", 460, "abraca", "triste", 880), p("esau", 640, "abraca", "triste", 880, flip=-1), bm=0.35), 14),
    (G("ouro", p("jaco", 460, "abraca", "feliz", 880), p("esau", 640, "abraca", "feliz", 880, flip=-1), bm=0.4), 16),
    (G("aurora", p("irmao", 460, "abraca", "feliz", 880), p("irmao2", 640, "abraca", "feliz", 860, flip=-1)), 17),
    (CTA("jaco"), 19)],
 "joquebede": [
    (HOOK("mulher", "noite", "segura", "triste"), 0),
    (G(palace, p("farao", 540, "aponta", "bravo", 920, talk=1.0), pre=[lambda c, t, D: throne(c, 540, FG, 280)]), 1),
    (G("interior", p("joqueb", 540, "segura", "feliz", 900), post=[lambda c, t, D: baby(c, 600, 1050, 80, t)]), 2),
    (G("noite", p("joqueb", 540, "segura", "medo", 900), post=[lambda c, t, D: baby(c, 600, 1050, 80, t)], lb=[L("3 MESES", 0.3)]), 4),
    (G("interior", p("joqueb", 540, "maos_rosto", "triste", 900)), 5),
    (G("aurora", p("joqueb", 540, "ajoelha", "triste", 860), pre=[lambda c, t, D: basket(c, 540, 1700, 160, t)]), 6),
    (G("aurora", pre=[rio_cesto], post=[lambda c, t, D: person(c, 860, 1500, 560, "joqueb", "maos_rosto", "triste", t, shadow=False, flip=-1)]), 7),
    (G("aurora", pre=[rio_cesto], post=[lambda c, t, D: person(c, 140, 1560, 480, "miria", "pe", "medo", t, shadow=False)]), 8),
    (G(lambda c, t: BG(c, t, "egito"), p("princesa", 800, "segura", "feliz", 860, flip=-1), pre=[rio_cesto]), 9),
    (G("egito", p("princesa", 700, "segura", "feliz", 880, flip=-1), p("miria", 320, "aponta", "fe", 640, talk=1.0), post=[lambda c, t, D: baby(c, 760, 1060, 70, t)]), 11),
    (G("egito", p("princesa", 760, "aponta", "feliz", 860, flip=-1), p("joqueb", 340, "pe", "feliz", 860)), 12),
    (G("ouro", p("joqueb", 540, "segura", "feliz", 920), post=[lambda c, t, D: baby(c, 600, 1050, 80, t)], bm=0.4), 14),
    (G("egito", p("moises", 540, "pe", "feliz", 900), lb=[L("MOISÉS", 0.3, 560, 140)]), 15),
    (G("aurora", p("mulher", 540, "ora", "fe", 920), bm=0.35), 16),
    (CTA("joqueb"), 17)],
 "marta": [
    (HOOK("mulher", "interior", "maos_rosto", "triste"), 0),
    (G("aurora", p("jesus", 700, "bracos", "feliz", 880, flip=-1), p("marta", 340, "bracos", "feliz", 840), pre=[lambda c, t, D: house2(c, 200, 1500, 300)]), 1),
    (G("interior", p("marta", 540, "segura", "neutro", 880), pre=[kitchen]), 2),
    (G("interior", p("marta", 540, "segura", "medo", 880, to=700), pre=[kitchen, lambda c, t, D: feast(c, t, D, 1480)]), 3),
    (G("interior", p("jesus", 700, "pe", "feliz", 880, flip=-1, talk=0.8), p("mariab", 380, "ajoelha", "feliz", 680)), 4),
    (G("interior", p("marta", 540, "maos_rosto", "bravo", 900), pre=[kitchen]), 5),
    (G("interior", p("marta", 360, "aponta", "bravo", 860, talk=1.0), p("jesus", 760, "pe", "neutro", 880, flip=-1)), 6),
    (G("noite", p("mulher", 300, "segura", "triste", 780), p("mulher2", 760, "maos_rosto", "triste", 780, flip=-1)), 8),
    (G("interior", p("marta", 540, "maos_rosto", "triste", 920), lb=[L("INVISÍVEIS", 0.3)]), 9),
    (G("ouro", p("jesus", 700, "bracos", "feliz", 880, flip=-1, talk=1.0), p("marta", 360, "pe", "triste", 860), bm=0.3, lb=[L("MARTA, MARTA", 0.3, 560, 110)]), 10),
    (G("ouro", p("jesus", 540, "aponta", "fe", 920, talk=1.0), bm=0.3), 12),
    (G("ouro", p("marta", 380, "ajoelha", "fe", 760), p("jesus", 700, "segura", "feliz", 880, flip=-1), bm=0.35), 14),
    (G("aurora", p("mulher", 540, "bracos", "feliz", 920), bm=0.3), 15),
    (CTA("marta"), 16)],
 "betesda": [
    (HOOK("fiel", "noite", "maos_rosto", "triste"), 0),
    (G(pool), 1),
    (G(pool, post=[lambda c, t, D: person(c, 540, 1500, 380, "doente", "cai", "neutro", t, shadow=False)]), 2),
    (G(pool, post=[lambda c, t, D: [person(c, 80 + i * 150, FG + 20, 520, ("doente", "leproso", "velho")[i % 3], "ajoelha" if i % 2 else "maos_rosto", "triste", t + i, shadow=False) for i in range(7)]]), 3),
    (G("interior", pre=[lambda c, t, D: bed(c, 600, FG, 760, "doente", t)], lb=[L("38 ANOS", 0.3, 560, 140)]), 4),
    (G("noite", pre=[lambda c, t, D: bed(c, 600, FG, 760, "doente", t)]), 5),
    (G("aurora", p("jesus", 720, "aponta", "fe", 900, flip=-1, talk=1.0), pre=[lambda c, t, D: bed(c, 380, FG, 600, "doente", t)]), 6),
    (G("noite", p("doente", 540, "ajoelha", "triste", 900, talk=1.0), lb=[L("EU NÃO TENHO NINGUÉM", 0.3, 560, 84)]), 7),
    (G(pool, post=[lambda c, t, D: povo(c, 160, 920, FG + 30, 560, 4, t, walk=True)]), 9),
    (G("tempest", p("doente", 540, "maos_rosto", "triste", 920)), 10),
    (G("noite", p("doente", 540, "ajoelha", "triste", 900), lb=[L("SOLIDÃO", 0.3, 560, 130)]), 11),
    (G("ouro", p("jesus", 540, "aponta", "fe", 920, talk=1.0), bm=0.35), 13),
    (G("ouro", p("doente", 540, "bracos", "feliz", 920), bm=0.45), 15),
    (G("aurora", p("jesus", 640, "abraca", "feliz", 900, flip=-1), p("fiel", 460, "abraca", "feliz", 860)), 16),
    (CTA("doente"), 17)],
 "getsemani": [
    (HOOK("fiel", "noite", "maos_rosto", "triste"), 0),
    (G("lua", p("jesus", 540, "pe", "triste", 900)), 1),
    (G("lua", p("jesus", 540, "pe", "triste", 880), p("pedro", 220, "pe", "neutro", 760), p("joao", 860, "pe", "neutro", 760, flip=-1), pre=[lambda c, t, D: tree2(c, t, D, 120, FG, 1000)]), 2),
    (G("lua", p("jesus", 540, "ajoelha_ora", "triste", 920), bm=0.2), 4),
    (G("sangue", p("jesus", 540, "ajoelha_ora", "triste", 960)), 5),
    (G("lua", pre=[lambda c, t, D: [person(c, 220 + i * 320, FG, 620, ("pedro", "joao", "fiel2")[i], "ajoelha", "neutro", t + i, shadow=False, a=1.0) for i in range(3)]]), 7),
    (G("lua", p("jesus", 540, "bracos", "triste", 900, talk=1.0)), 8),
    (G("lua", p("jesus", 540, "ajoelha_ora", "triste", 920), bm=0.2), 9),
    (G("lua", pre=[lambda c, t, D: [person(c, 220 + i * 320, FG, 620, ("pedro", "joao", "fiel2")[i], "ajoelha", "neutro", t + i, shadow=False) for i in range(3)]], lb=[L("DORMINDO DE NOVO", 0.2, 560, 100)]), 11),
    (G("lua", p("jesus", 540, "ajoelha_ora", "triste", 920), lb=[L("3ª VEZ", 0.2)]), 12),
    (G("noite", p("jesus", 540, "ajoelha", "triste", 940)), 14),
    (G("ouro", p("jesus", 540, "ajoelha_ora", "fe", 940), bm=0.4), 15),
    (G("noite", p("jesus", 540, "pe", "neutro", 880), pre=[torches]), 16),
    (G("noite", p("jesus", 760, "pe", "triste", 880, flip=-1), p("fiel2", 340, "aponta", "bravo", 860), p("soldado", 120, "segura", "bravo", 760), pre=[torches]), 17),
    (G("ouro", p("jesus", 540, "bracos", "feliz", 940), bm=0.45), 18),
    (CTA("fiel"), 19)],
 "maria_cruz": [
    (HOOK("mulher", "noite", "maos_rosto", "triste"), 0),
    (G("interior", p("velho", 360, "segura", "fe", 880), p("maria", 740, "pe", "medo", 840, flip=-1), post=[lambda c, t, D: baby(c, 420, 1050, 70, t)]), 1),
    (G("sangue", p("maria", 540, "maos_rosto", "triste", 900), lb=[L("33 ANOS DEPOIS", 0.2, 560, 100)]), 2),
    (G("noite", p("jesus", 540, "pe", "triste", 880), p("soldado", 260, "segura", "bravo", 820), p("soldado", 820, "segura", "bravo", 820, flip=-1), pre=[torches]), 3),
    (G("sangue", p("jesus", 540, "ajoelha", "triste", 900), post=[chicote]), 4),
    (G("sangue", p("jesus", 540, "cai", "triste", 880, y=1700), pre=[lambda c, t, D: (c.save(), c.translate(540, 1300), c.rotate(-0.5), c.rectangle(-30, -500, 60, 1000), _fill(c, "#3a2212"), c.rectangle(-250, -300, 500, 50), _fill(c, "#3a2212"), c.restore())]), 5),
    (G("noite", p("pedro", 540, "pe", "medo", 860, to=1300), p("joao", 300, "pe", "medo", 820, to=-200)), 6),
    (G("tempest", p("maria", 540, "pe", "triste", 920)), 7),
    (G("tempest", pre=[lambda c, t, D: crosses(c, t, D, sides=False)], post=[lambda c, t, D: person(c, 220, FG, 600, "maria", "maos_rosto", "triste", t)]), 8),
    (G("sangue", pre=[lambda c, t, D: crosses(c, t, D, sides=False)], post=[lambda c, t, D: person(c, 220, FG, 600, "maria", "pe", "triste", t)], bm=0.2), 9),
    (G("sangue", pre=[lambda c, t, D: crosses(c, t, D, sides=False)], post=[lambda c, t, D: person(c, 200, FG, 580, "maria", "maos_rosto", "triste", t), lambda c, t, D: person(c, 880, FG, 600, "joao", "pe", "triste", t, flip=-1)]), 11),
    (G("ouro", p("joao", 640, "abraca", "triste", 880, flip=-1), p("maria", 460, "abraca", "triste", 840)), 13),
    (G("noite", p("maria", 540, "ajoelha", "triste", 880), pre=[lambda c, t, D: tomb(c, t, D, 0.0)]), 14),
    (G("aurora", pre=[lambda c, t, D: tomb(c, t, D, 1.0)], bm=0.5, lb=[L("O TÚMULO VAZIO", 0.4, 560, 100)]), 15),
    (G("ceu", p("maria", 540, "bracos", "feliz", 920), bm=0.4), 16),
    (CTA("maria"), 17)],
 "pedro_aguas": [
    (HOOK("fiel", "tempest", "maos_rosto", "medo"), 0),
    (G(lambda c, t: sea_bg(c, t, True), pre=[lambda c, t, D: boat(c, 540, 1360, 420, rock=0.14 * math.sin(t * 2.3)), lambda c, t, D: [person(c, x, 1330, 480, w, "bracos", "medo", t + i, shadow=False) for i, (x, w) in enumerate(((380, "pedro"), (560, "joao"), (720, "fiel2")))], lambda c, t, D: waves2(c, 1440, t, amp=42)]), 1),
    (G(lambda c, t: sea_bg(c, t, True), pre=[lambda c, t, D: lightning(c, t, 0.3, x=700), lambda c, t, D: waves2(c, 1300, t, amp=60)]), 2),
    (G(lambda c, t: sea_bg(c, t, True), pre=[lambda c, t, D: person(c, 540, 1360, 700, "jesus", "pe", "neutro", t, a=0.5 + 0.5 * P(t, 0.3, 1), shadow=False), lambda c, t, D: waves2(c, 1420, t, amp=36)]), 3),
    (G(lambda c, t: sea_bg(c, t, True), pre=[lambda c, t, D: boat(c, 540, 1360, 420, rock=0.14 * math.sin(t * 2.3)), lambda c, t, D: [person(c, x, 1330, 480, w, "maos_rosto", "medo", t + i, shadow=False, talk=1.0) for i, (x, w) in enumerate(((380, "pedro"), (560, "joao"), (720, "fiel2")))], lambda c, t, D: waves2(c, 1440, t, amp=42)], lb=[L("UM FANTASMA!", 0.2, 560, 120)]), 4),
    (G(lambda c, t: sea_bg(c, t, True), pre=[lambda c, t, D: person(c, 540, 1380, 900, "jesus", "bracos", "feliz", t, shadow=False, talk=1.0), lambda c, t, D: waves2(c, 1440, t, amp=30)], bm=0.25), 5),
    (G(lambda c, t: sea_bg(c, t, True), pre=[lambda c, t, D: boat(c, 540, 1360, 420, rock=0.1 * math.sin(t * 2.3)), lambda c, t, D: person(c, 540, 1330, 560, "pedro", "aponta", "fe", t, shadow=False, talk=1.0), lambda c, t, D: waves2(c, 1440, t, amp=36)]), 6),
    (G(lambda c, t: sea_bg(c, t, True), pre=[lambda c, t, D: person(c, 540, 1380, 900, "jesus", "bracos", "feliz", t, shadow=False, talk=1.0), lambda c, t, D: waves2(c, 1440, t, amp=30)], lb=[L("VEM.", 0.2, 560, 150)]), 7),
    (G(lambda c, t: sea_bg(c, t, True), pre=[lambda c, t, D: boat(c, 300, 1360, 380, rock=0.1 * math.sin(t * 2.3)), lambda c, t, D: person(c, 420 + 260 * clamp(t / max(D, 0.1)), 1400, 640, "pedro", "bracos", "fe", t, shadow=False), lambda c, t, D: waves2(c, 1440, t, amp=30)]), 8),
    (G(lambda c, t: sea_bg(c, t, True), pre=[lambda c, t, D: person(c, 540, 1420, 900, "pedro", "bracos", "feliz", t, shadow=False), lambda c, t, D: waves2(c, 1450, t, amp=26)], bm=0.25), 10),
    (G(lambda c, t: sea_bg(c, t, True), pre=[lambda c, t, D: lightning(c, t, 0.2, x=300), lambda c, t, D: person(c, 540, 1420, 900, "pedro", "bracos", "medo", t, shadow=False), lambda c, t, D: waves2(c, 1450, t, amp=50)]), 12),
    (G(lambda c, t: sea_bg(c, t, True), pre=[lambda c, t, D: person(c, 540, 1420 + 260 * clamp(t / max(D, 0.1)), 900, "pedro", "cai", "medo", t, shadow=False), lambda c, t, D: waves2(c, 1450, t, amp=56)]), 15),
    (G(lambda c, t: sea_bg(c, t, True), pre=[lambda c, t, D: person(c, 540, 1620, 900, "pedro", "bracos", "medo", t, shadow=False, talk=1.0), lambda c, t, D: waves2(c, 1450, t, amp=56)], lb=[L("SENHOR, ME SALVA!", 0.2, 560, 100)]), 16),
    (G(lambda c, t: sea_bg(c, t, True), pre=[lambda c, t, D: person(c, 640, 1420, 880, "jesus", "aponta", "fe", t, shadow=False, flip=-1), lambda c, t, D: person(c, 360, 1520, 760, "pedro", "bracos", "fe", t, shadow=False), lambda c, t, D: waves2(c, 1460, t, amp=40)], bm=0.35), 17),
    (G(lambda c, t: sea_bg(c, t, True), pre=[lambda c, t, D: lightning(c, t, 0.4, x=820), lambda c, t, D: waves2(c, 1300, t, amp=60)]), 18),
    (G("ouro", p("jesus", 540, "bracos", "feliz", 920), bm=0.4), 19),
    (G("tempest", p("fiel", 540, "maos_rosto", "medo", 920)), 20),
    (G("ouro", p("fiel", 540, "bracos", "feliz", 920), bm=0.45), 21),
    (CTA("pedro"), 22)],
}

def label_none(): return None

SERIE = None
SCENES = CENAS[STORY_ID]
# indices unicos e crescentes
_seen = {}
for f, i in SCENES: _seen[i] = f
SCENES = sorted(((f, i) for i, f in _seen.items()), key=lambda x: x[1])
SCENES[0] = (SCENES[0][0], 0)

def draw_header(img):
    pass

_TL = {}
def draw_caption(img, chunks, T):
    title_block(img, T1, T2, SERIE, t=T)
    if "s" not in _TL: _TL["s"] = timeline()[2]
    ss = _TL["s"]; k = max(i for i, s in enumerate(ss) if s <= T + 1e-6)
    for lb in getattr(SCENES[k][0], "labels", []):
        x, y, txt, at = lb[:4]; size = lb[4] if len(lb) > 4 else 64; col = lb[5] if len(lb) > 5 else GOLD
        label(img, x, y, txt, T - ss[k] - at, size, col)
    anim_caption(img, chunks, T)

# junta cenas curtas demais (<1.6s) na anterior, usando o tempo real da voz (mesmo corte do TIGHT do motor)
def _merge_short():
    global SCENES, VOICE, SENTS
    SENTS = _re.split(r"(?<=[.?!])\s+", TEXT)
    src = os.environ.get("VOICE_FILE") or f"{BASE}/voices/{STORY}.mp3"
    out = f"{BASE}/out_{STORY}"; os.makedirs(out, exist_ok=True); tv = f"{out}/voz_tight.wav"
    if not os.path.exists(tv):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-af",
                        "silenceremove=stop_periods=-1:stop_duration=0.32:stop_threshold=-35dB:stop_silence=0.3,atempo=1.07",
                        "-ar", "44100", tv], check=True)
    VOICE = tv
    st, vd = sentence_times()
    starts = [0.0 if k == 0 else st[i][0] for k, (_, i) in enumerate(SCENES)]
    ends = starts[1:] + [LEAD + vd + 1.2]
    keep = [k for k in range(len(SCENES)) if k == 0 or k == len(SCENES) - 1 or ends[k] - starts[k] >= 1.6]
    SCENES = [SCENES[k] for k in keep]
_merge_short()
