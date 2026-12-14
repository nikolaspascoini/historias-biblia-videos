# Series em episodios no estilo "Biblia Animada". Stub: EP_ID = "jonas_ep1"; exec(serie_ep.py)
import json as _json, re as _re
TEXT = _json.load(open(f"{BASE}/stories/lote3.json"))[EP_ID]
DISP = []
TIGHT = True
PUNCH = True
MUSIC = {"style": "piano"}
exec(open(f"{BASE}/stories/anim.py").read())
exec(open(f"{BASE}/stories/anim_tpl.py").read())

def story_sfx(S, fx):
    a, D = S(0); fx["chime"](a + 0.05, 0.35)

PALS.update({
    "jose":    dict(robe="#c4702e", robe2="#2f7a5a", skin="#9a6440", hair="#1b120d", beard=None, head="cabelo"),
    "jose_eg": dict(robe="#f1ead8", robe2="#e8b23e", skin="#9a6440", hair="#1b120d", beard=None, head="egipcio"),
    "irmao":   dict(robe="#7a5a3a", robe2="#4a3020", skin="#8a5a3c", hair="#1b120d", beard="#1b120d", head="turbante", head_col="#a8845a"),
    "irmao2":  dict(robe="#5a6a7a", robe2="#3a4652", skin="#7c4e33", hair="#1b120d", beard="#1b120d", head="cabelo"),
    "saul":    dict(robe="#6b3f8c", robe2="#e3b54a", skin="#a06a44", hair="#2a1a10", beard="#2a1a10", head="coroa", head_col="#6b3f8c"),
    "golias":  dict(robe="#5a5a62", robe2="#8a8a92", skin="#8a5a3c", hair="#120806", beard="#120806", head="turbante", head_col="#6a6a72"),
    "samuel":  dict(robe="#e9dcc4", robe2="#8c6a2a", skin="#8a5a3c", hair="#e6e1d6", beard="#e6e1d6", head="turbante", head_col="#e6e1d6"),
    "rei_niv": dict(robe="#8a7a5a", robe2="#5a4a32", skin="#a06a44", hair="#1b120d", beard="#1b120d", head="cabelo"),
    "egipcio": dict(robe="#f1ead8", robe2="#b8392d", skin="#9a6440", hair="#1b120d", beard=None, head="egipcio"),
    "princesa":dict(robe="#f6f1e6", robe2="#2f5fa8", skin="#a06a44", hair="#1b120d", beard=None, head="veu", head_col="#e8b23e"),
})

def _ep(draw, labels=()):
    return _mk(draw, labels)

# ---------------------------------------------------------------- pecas novas
def big_fish(ctx, x, y, s, t, mouth=0.3, col="#2e5a6a"):
    ctx.save(); ctx.translate(x, y + 12 * math.sin(t * 1.5))
    ctx.move_to(-s, 0); ctx.curve_to(-s * 0.6, -s * 0.55, s * 0.5, -s * 0.5, s * 0.8, -s * 0.05)
    ctx.line_to(s * 1.25, -s * 0.45 + 0.08 * s * math.sin(t * 3)); ctx.line_to(s * 1.15, 0); ctx.line_to(s * 1.25, s * 0.45 + 0.08 * s * math.sin(t * 3))
    ctx.line_to(s * 0.8, s * 0.05); ctx.curve_to(s * 0.5, s * 0.5, -s * 0.6, s * 0.55, -s, 0); ctx.close_path(); _fill(ctx, col)
    ctx.move_to(-s, 0); ctx.curve_to(-s * 0.6, s * 0.55, s * 0.5, s * 0.5, s * 0.8, s * 0.05); ctx.line_to(-s, 0); _fill(ctx, "#bcd6c8", 0.35)
    ctx.move_to(-s, -s * 0.02); ctx.line_to(-s * 0.55, -s * 0.02 - mouth * s * 0.4); ctx.line_to(-s * 0.55, s * 0.05); ctx.close_path(); _fill(ctx, "#0e1c22")
    ctx.arc(-s * 0.6, -s * 0.22, s * 0.06, 0, 6.3); _fill(ctx, "#f7f1e6"); ctx.arc(-s * 0.6, -s * 0.22, s * 0.03, 0, 6.3); _fill(ctx, "#0e1c22")
    ctx.restore()

def underwater(ctx, t):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, *hexc("#1c4a5e")); g.add_color_stop_rgba(1, *hexc("#06141c"))
    ctx.set_source(g); ctx.rectangle(-60, -60, W + 120, H + 120); ctx.fill()
    for i in range(5): beam(ctx, 150 + i * 200, -50, 1400, 40, 160, t + i, a=0.12)
    rnd = random.Random(6)
    for _ in range(40):
        x0, sp, r = rnd.uniform(0, W), rnd.uniform(40, 120), rnd.uniform(4, 12)
        y = H - ((t * sp + rnd.uniform(0, H)) % H); ctx.set_source_rgba(0.8, 0.95, 1, 0.35); ctx.set_line_width(2.5); ctx.arc(x0, y, r, 0, 6.3); ctx.stroke()

def belly(ctx, t):
    ctx.rectangle(-60, -60, W + 120, H + 120); _fill(ctx, "#1a0a0c")
    for i in range(7):
        ctx.set_source_rgba(0.45, 0.12, 0.14, 0.5); ctx.set_line_width(26)
        ctx.arc(540, 1700, 300 + i * 160 + 8 * math.sin(t * 2 + i), math.pi * 1.05, math.pi * 1.95); ctx.stroke()

def basket(ctx, x, y, s, t):
    _ell(ctx, x, y, s, s * 0.35); _fill(ctx, "#b8873e")
    for k in range(-4, 5): ctx.set_source_rgba(0.45, 0.3, 0.12, 0.6); ctx.set_line_width(4); ctx.move_to(x + k * s * 0.2, y - s * 0.3); ctx.line_to(x + k * s * 0.22, y + s * 0.3); ctx.stroke()
    _ell(ctx, x, y - s * 0.18, s * 0.6, s * 0.2); _fill(ctx, "#f4efe4")
    ctx.arc(x - s * 0.35, y - s * 0.3, s * 0.2, 0, 6.3); _fill(ctx, "#a06a44")

def nile(ctx, t, y=1450):
    sky2(ctx, "egito", sun=(780, 1150), sun_r=230); pyramids(ctx, y - 40)
    for x in (80, 990): palm(ctx, x, y, 300, sway=math.sin(t + x))
    waves2(ctx, y, t, col="#2f6a7a", amp=10, layers=3)
    for x in (60, 160, 940, 1030):
        for k in range(5): ctx.set_source_rgba(*_rgb("#4a6a2a")); ctx.set_line_width(10); ctx.move_to(x + k * 14, y + 80); ctx.line_to(x + k * 14 + 20 * math.sin(t + k), y - 120 - k * 20); ctx.stroke()

def bush_fire(ctx, x, y, s, t):
    for k in range(9):
        ang = -math.pi / 2 + (k - 4) * 0.28; ctx.set_source_rgba(*_rgb("#3a2414")); ctx.set_line_width(14)
        ctx.move_to(x, y); ctx.line_to(x + math.cos(ang) * s, y + math.sin(ang) * s); ctx.stroke()
    flames(ctx, x - s * 0.9, x + s * 0.9, y - s * 0.2, s * 1.3, t, a=0.95)
    gl = cairo.RadialGradient(x, y - s * 0.6, 0, x, y - s * 0.6, s * 2.5); gl.add_color_stop_rgba(0, 1, 0.75, 0.3, 0.45); gl.add_color_stop_rgba(1, 1, 0.75, 0.3, 0)
    ctx.set_source(gl); ctx.arc(x, y - s * 0.6, s * 2.5, 0, 6.3); ctx.fill()

def sheep(ctx, x, y, s, t, face=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(face, 1)
    for lx in (-0.35, 0.3): ctx.rectangle(lx * s, -s * 0.25, s * 0.1, s * 0.25); _fill(ctx, "#2a1a14")
    for dx, dy, r in ((-0.3, -0.45, 0.28), (0, -0.55, 0.3), (0.3, -0.45, 0.28), (0, -0.35, 0.32)):
        ctx.arc(dx * s, dy * s, r * s, 0, 6.3); _fill(ctx, "#f2ede2")
    _ell(ctx, s * 0.55, -s * 0.5 + 4 * math.sin(t * 2), s * 0.16, s * 0.12); _fill(ctx, "#3a2a24")
    ctx.restore()

def cave(ctx, t):
    ctx.rectangle(-60, -60, W + 120, H + 120); _fill(ctx, "#140c0a")
    ctx.move_to(-60, 1500); ctx.curve_to(100, 300, 980, 300, W + 60, 1500); ctx.line_to(W + 60, H + 60); ctx.line_to(-60, H + 60); ctx.close_path()
    g = cairo.RadialGradient(540, 900, 50, 540, 900, 800); g.add_color_stop_rgba(0, *_rgb("#4a3424")); g.add_color_stop_rgba(1, *_rgb("#1e140e"))
    ctx.set_source(g); ctx.fill()
    beam(ctx, 820, 0, 1700, 60, 420, t, a=0.18)

def prison(ctx, t):
    BG(ctx, t, "interior")
    for i in range(9): ctx.rectangle(60 + i * 120, 300, 22, 1300); _fill(ctx, "#1a1210")
    ctx.rectangle(40, 300, W - 80, 30); _fill(ctx, "#1a1210")
    beam(ctx, 860, 0, 1600, 80, 300, t, a=0.25)

def chains(ctx, x, y, s):
    ctx.set_source_rgba(0.6, 0.6, 0.62, 1); ctx.set_line_width(s * 0.08)
    for k in range(6): _ell(ctx, x - s + k * s * 0.4, y, s * 0.18, s * 0.11); ctx.stroke()

def throne(ctx, x, y, s):
    ctx.rectangle(x - s * 0.5, y - s * 1.3, s, s * 1.3); _fill(ctx, "#c9902e")
    ctx.rectangle(x - s * 0.62, y - s * 0.55, s * 1.24, s * 0.12); _fill(ctx, "#e8b23e")
    ctx.rectangle(x - s * 0.4, y - s * 1.2, s * 0.8, s * 0.55); _fill(ctx, "#2f5fa8")

def palace(ctx, t):
    sky2(ctx, "ouro", sun=(540, 900), sun_r=260, sun_col="#ffd98a")
    for i, x in enumerate((90, 300, 780, 990)): ctx.rectangle(x - 45, 300, 90, 1200); _fill(ctx, "#e9d8b0", 1, 0.85 + 0.05 * (i % 2))
    ctx.rectangle(0, 250, W, 70); _fill(ctx, "#d9c08a"); ctx.rectangle(0, 1480, W, 500); _fill(ctx, "#8a6a3a")

def spear(ctx, x0, y0, x1, y1):
    ctx.set_source_rgba(*_rgb("#5a3a20")); ctx.set_line_width(12); ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
    a = math.atan2(y1 - y0, x1 - x0); ctx.move_to(x1 + math.cos(a) * 60, y1 + math.sin(a) * 60)
    ctx.line_to(x1 + math.cos(a + 1.6) * 18, y1 + math.sin(a + 1.6) * 18); ctx.line_to(x1 + math.cos(a - 1.6) * 18, y1 + math.sin(a - 1.6) * 18); ctx.close_path(); _fill(ctx, "#bfc4c8")

def stone_fly(ctx, x, y, s):
    ctx.arc(x, y, s, 0, 6.3); _fill(ctx, "#8a8a8a")
    ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(5)
    for k in range(3): ctx.move_to(x - s * (2 + k), y - s * 0.6 + k * s * 0.6); ctx.line_to(x - s * 4.5 - k * s, y - s * 0.6 + k * s * 0.6); ctx.stroke()

def wheat(ctx, x, y, h, col="#e8b23e", a=1.0):
    ctx.set_source_rgba(*_rgb(col, a)); ctx.set_line_width(6); ctx.move_to(x, y); ctx.line_to(x, y - h); ctx.stroke()
    for k in range(6):
        for sx in (-1, 1): _ell(ctx, x + sx * 10, y - h + k * 18, 9, 16, sx * 0.4); ctx.set_source_rgba(*_rgb(col, a)); ctx.fill()

def cow(ctx, x, y, s, fat=True, a=1.0):
    k = 1.0 if fat else 0.6; col = "#c9a27a" if fat else "#7a5a44"
    _ell(ctx, x, y - s * 0.55, s * 0.55, s * 0.32 * k); _fill(ctx, col, a)
    for lx in (-0.35, -0.15, 0.2, 0.38): ctx.rectangle(x + lx * s, y - s * 0.35, s * 0.08, s * 0.35); _fill(ctx, col, a, 0.8)
    _ell(ctx, x + s * 0.6, y - s * 0.7, s * 0.18, s * 0.14); _fill(ctx, col, a, 0.9)

def povo(ctx, x0, x1, y, h, n, t, face=1, walk=False, panic=0.0, seed=1):
    rnd = random.Random(seed); whos = ["fiel", "mulher", "fiel2", "mulher2", "crianca", "irmao", "irmao2", "velho"]
    for i in range(n):
        x = x0 + (x1 - x0) * (i + 0.5) / n + rnd.uniform(-20, 20) + (t * 40 * face if walk else 0)
        hh = h * rnd.uniform(0.8, 1.1); w = whos[i % len(whos)]
        figure(ctx, x, y + rnd.uniform(-10, 10), hh, w, "bracos" if panic and i % 2 else ("pe" if not panic else "maos_rosto"),
               "medo" if panic else "neutro", t + i, flip=face, look=face * 0.6, shadow=False)

def carro(ctx, x, y, s, t, face=1, col="#2a1410"):
    ctx.save(); ctx.translate(x, y); ctx.scale(face * s, s); ctx.set_source_rgba(*_rgb(col))
    g = math.sin(t * 8) * 0.06
    ctx.move_to(0.1, -0.55); ctx.curve_to(0.35, -0.8, 0.75, -0.75, 0.85, -0.6); ctx.line_to(1.05, -0.95); ctx.line_to(1.15, -0.9); ctx.line_to(1.0, -0.5)
    ctx.curve_to(0.8, -0.4, 0.4, -0.35, 0.1, -0.4); ctx.close_path(); ctx.fill()
    ctx.set_line_width(0.06); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for lx, ph in ((0.25, 1), (0.4, -1), (0.75, -1), (0.9, 1)): ctx.move_to(lx, -0.45); ctx.line_to(lx + ph * g * 2, 0); ctx.stroke()
    ctx.move_to(-0.6, -0.55); ctx.line_to(0.1, -0.5); ctx.stroke()
    ctx.rectangle(-0.75, -0.8, 0.35, 0.35); ctx.fill()
    ctx.set_line_width(0.05); ctx.arc(-0.58, -0.25, 0.25, 0, 6.3); ctx.stroke()
    ctx.arc(-0.65, -1.0, 0.1, 0, 6.3); ctx.fill(); ctx.rectangle(-0.72, -0.9, 0.14, 0.15); ctx.fill()
    ctx.restore()

# ---------------------------------------------------------------- cenas
def S_mar_fuga(storm=False, jonas_pose="pe", jonas_mood="medo", sleep=False):
    def d(ctx, t, D):
        if storm:
            sky2(ctx, "tempest"); rain(ctx, t, n=150, a=0.3); lightning(ctx, t, D * 0.4, x=820)
        else:
            sky2(ctx, "aurora", sun=(800, 1100), sun_r=180, sun_col="#ffd98a")
        boat(ctx, 540, 1330, 400, rock=(0.12 if storm else 0.03) * math.sin(t * 2))
        if not sleep:
            person(ctx, 520, 1310, 560, "jonas", jonas_pose, jonas_mood, t, shadow=False)
        waves2(ctx, 1440, t, amp=36 if storm else 10)
    return _ep(d)

def S_marinheiros():
    def d(ctx, t, D):
        sky2(ctx, "tempest"); rain(ctx, t, n=150, a=0.3); lightning(ctx, t, 0.3, x=300)
        boat(ctx, 540, 1350, 420, rock=0.14 * math.sin(t * 2.3))
        for i, (x, who) in enumerate(((330, "fiel"), (540, "fiel2"), (750, "irmao"))):
            person(ctx, x, 1330, 520, who, "bracos" if i != 1 else "maos_rosto", "medo", t + i, shadow=False, talk=1.0)
        waves2(ctx, 1440, t, amp=40)
    return _ep(d)

def S_dorme():
    def d(ctx, t, D):
        BG(ctx, t, "interior"); rain(ctx, t, n=60, a=0.15)
        ctx.save(); ctx.translate(540, 960); ctx.rotate(0.05 * math.sin(t * 2)); ctx.translate(-540, -960)
        bed(ctx, 560, FG, 820, "jonas", 0.0); ctx.restore()
        ctx.select_font_face("Oswald", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
        for k in range(3):
            z = 1180 - k * 110 - (t * 50) % 110; ctx.set_font_size(80 + k * 25)
            ctx.move_to(260 + k * 70, z); ctx.set_source_rgba(1, 1, 1, 0.75); ctx.show_text("Z")
    return _ep(d)

def S_cai_mar():
    def d(ctx, t, D):
        sky2(ctx, "tempest"); rain(ctx, t, n=150, a=0.3)
        y = 700 + 700 * clamp(t / max(D, 0.1)) ** 1.5
        person(ctx, 540, y, 640, "jonas", "cai", "medo", t * 3, shadow=False)
        waves2(ctx, 1450, t, amp=36)
    return _ep(d)

def S_calmo():
    def d(ctx, t, D):
        sky2(ctx, "aurora", sun=(540, 1200), sun_r=300, sun_col="#ffd98a"); boat(ctx, 540, 1340, 380, rock=0.02 * math.sin(t))
        for i, x in enumerate((420, 660)): person(ctx, x, 1320, 480, "fiel2" if i else "fiel", "ajoelha_ora", "fe", t + i, shadow=False)
        waves2(ctx, 1450, t, amp=8)
    return _ep(d)

def S_afunda():
    def d(ctx, t, D):
        underwater(ctx, t); person(ctx, 540, 1000 + 300 * clamp(t / max(D, 0.1)), 760, "jonas", "cai", "medo", t, shadow=False)
    return _ep(d)

def S_peixe(engole=False):
    def d(ctx, t, D):
        underwater(ctx, t)
        k = clamp(t / max(D, 0.1))
        big_fish(ctx, 540 + (1 - k) * 300 if engole else 540, 950, 520, t, mouth=0.6 if engole else 0.2)
        if engole and k < 0.7: person(ctx, 140 + k * 200, 1100, 360, "jonas", "cai", "medo", t * 3, shadow=False, a=1 - k)
    return _ep(d)

def S_barriga(pose="ajoelha_ora", mood="triste", luz=False):
    def d(ctx, t, D):
        belly(ctx, t)
        if luz: beam(ctx, 540, 0, 1700, 80, 600, t, a=0.35 * P(t, 0.2, 0.6))
        person(ctx, 540, 1650, 900, "jonas", pose, mood, t)
    return _ep(d)

def S_praia():
    def d(ctx, t, D):
        sky2(ctx, "aurora", sun=(540, 1150), sun_r=280, sun_col="#ffd98a"); waves2(ctx, 1380, t, amp=10, layers=2)
        ctx.rectangle(-60, 1480, W + 120, 500); _fill(ctx, "#d9b47a")
        big_fish(ctx, 250, 1300, 260, t, mouth=0.5)
        person(ctx, 700, FG, 900, "jonas", "bracos", "feliz", t)
    return _ep(d)

def S_ninive(who="jonas", pose="aponta", mood="bravo", talk=0.0, crowd_n=4, bg="cidade"):
    def d(ctx, t, D):
        BG(ctx, t, bg)
        for i, x in enumerate((140, 300, 780, 940)[:crowd_n]):
            person(ctx, x, FG, 520, "sombra", "maos_rosto" if mood != "bravo" else "pe", "medo", t + i, a=P(t, 0.1 * i, 0.3), flip=1 if x < 540 else -1)
        person(ctx, 540, FG, 920, who, pose, mood, t, talk=talk)
    return _ep(d)

def S_rei_cinzas():
    def d(ctx, t, D):
        BG(ctx, t, "sangue"); ctx.rectangle(0, 1560, W, 400); _fill(ctx, "#3a3a3a")
        rnd = random.Random(2)
        for _ in range(40): ctx.arc(rnd.uniform(200, 880), 1600 + rnd.uniform(0, 60), rnd.uniform(6, 16), 0, 6.3); _fill(ctx, "#5a5a5a")
        person(ctx, 540, FG, 760, "rei_niv", "ajoelha_ora", "triste", t)
        k = clamp(t / 1.2); ctx.save(); ctx.translate(820, 1640 - 120 * (1 - k)); ctx.rotate(0.4 * k)
        ctx.move_to(-60, 0)
        for px, py in ((-60, -60), (-30, -20), (0, -80), (30, -20), (60, -60), (60, 0)): ctx.line_to(px, py)
        ctx.close_path(); _fill(ctx, "#e8b23e"); ctx.restore()
    return _ep(d)

def S_jonas_bravo():
    def d(ctx, t, D):
        sky2(ctx, "deserto" if False else "sangue", sun=(820, 900), sun_r=200); city(ctx, 1400, "#c9a27a")
        ctx.rectangle(0, 1400, W, 600); _fill(ctx, "#6a3a22")
        tree(ctx, 250, FG - 20, 600, t=t)
        person(ctx, 560, FG, 900, "jonas", "pe", "bravo", t, look=0.8)
    return _ep(d)

def S_egito_ordem():
    def d(ctx, t, D):
        palace(ctx, t); throne(ctx, 540, 1560, 420)
        person(ctx, 540, 1600, 760, "farao", "aponta", "bravo", t, talk=1.0, shadow=False)
        for i, x in enumerate((140, 940)): person(ctx, x, FG, 760, "egipcio", "segura", "neutro", t + i, flip=1 if i == 0 else -1)
    return _ep(d)

def S_mae_esconde():
    def d(ctx, t, D):
        BG(ctx, t, "interior"); candle(ctx, 880, 1500, 140, t)
        person(ctx, 480, FG, 960, "mulher", "abraca", "medo", t, look=0.5)
        basket(ctx, 480, 1300, 110, t)
    return _ep(d)

def S_cesto_rio(princesa=False):
    def d(ctx, t, D):
        nile(ctx, t); x = 300 + 200 * clamp(t / max(D, 0.1))
        basket(ctx, x, 1470 + 6 * math.sin(t * 2), 120, t)
        if princesa: person(ctx, 820, 1680, 820, "princesa", "aponta", "feliz", t, flip=-1, look=-0.8)
    return _ep(d)

def S_princesa_bebe():
    def d(ctx, t, D):
        palace(ctx, t); person(ctx, 540, FG, 1000, "princesa", "abraca", "feliz", t)
        basket(ctx, 540, 1180, 120, t)
    return _ep(d)

def S_moises_principe(mood="fe"):
    def d(ctx, t, D):
        BG(ctx, t, "egito"); person(ctx, 540, FG, 1000, "moises", "pe", mood, t)
    return _ep(d)

def S_escravo_apanha():
    def d(ctx, t, D):
        BG(ctx, t, "egito")
        person(ctx, 380, FG, 940, "egipcio", "bracos", "bravo", t)
        person(ctx, 760, FG, 760, "escravo", "ajoelha", "medo", t, flip=-1)
    return _ep(d)

def S_moises_mata():
    def d(ctx, t, D):
        BG(ctx, t, "sangue"); person(ctx, 540, FG, 1000, "moises", "maos_rosto", "medo", t)
    return _ep(d)

def S_ovelhas(who="moises", bg="deserto", pose="segura", mood="triste"):
    def d(ctx, t, D):
        BG(ctx, t, bg); pal = dict(PALS["moises"], robe="#a8845a", head="turbante", head_col="#c9a27a", beard="#3a2a20") if who == "moises" else None
        for i, (x, y) in enumerate(((180, 1700), (320, 1760), (820, 1720), (960, 1780))): sheep(ctx, x, y, 150, t + i, face=1 if x < 540 else -1)
        person(ctx, 540, FG, 960, who, pose, mood, t, pal=pal)
    return _ep(d)

def S_sarca(fala=False):
    def d(ctx, t, D):
        BG(ctx, t, "deserto"); bush_fire(ctx, 700, 1640, 230, t)
        pal = dict(PALS["moises"], robe="#a8845a", head="turbante", head_col="#c9a27a", beard="#3a2a20")
        person(ctx, 300, FG, 880, "moises", "maos_rosto" if not fala else "ajoelha", "medo", t, pal=pal, look=1)
    return _ep(d)

def S_faraonao():
    def d(ctx, t, D):
        palace(ctx, t); throne(ctx, 760, 1600, 380)
        pal = dict(PALS["moises"], robe="#a8845a", head="turbante", head_col="#c9a27a", beard="#e6e1d6", hair="#e6e1d6")
        person(ctx, 300, FG, 900, "moises", "aponta", "bravo", t, pal=pal, talk=0.6, look=1)
        person(ctx, 760, 1640, 760, "farao", "aponta", "bravo", t, flip=-1, talk=1.0, shadow=False)
    return _ep(d)

def S_pragas():
    def d(ctx, t, D):
        sky2(ctx, "sangue"); pyramids(ctx, 1380); lightning(ctx, t, 0.4, x=300)
        rnd = random.Random(5)
        for _ in range(80):
            x, y0 = rnd.uniform(0, W), rnd.uniform(0, H); y = (y0 + t * 300) % H
            ctx.arc(x, y, 6, 0, 6.3); ctx.set_source_rgba(0.12, 0.08, 0.06, 0.8); ctx.fill()
        waves2(ctx, 1450, t, col="#7a1a1a", amp=10, layers=3)
        big("10 PRAGAS")
    return _ep(d, [(540, 760, "10 PRAGAS", 0.0, 150, GOLD)])

def big(*_): pass

def S_exodo(army=False):
    def d(ctx, t, D):
        BG(ctx, t, "deserto")
        povo(ctx, 80, 1000, 1700, 300, 9, t, face=1, walk=True)
        if army:
            for i in range(3): carro(ctx, 980 - i * 300 + 40 * t, 1520, 230, t, face=1)
    return _ep(d)

def S_encurralado():
    def d(ctx, t, D):
        sky2(ctx, "tempest"); waves2(ctx, 1300, t, amp=30, layers=3)
        for i in range(4): carro(ctx, 60 + i * 130 + 20 * t, 1600, 190, t, face=1)
        povo(ctx, 560, 1060, 1720, 320, 6, t, face=-1, panic=0.8)
    return _ep(d)

def S_mar_abre(open_=True, walk=False):
    def d(ctx, t, D):
        sky2(ctx, "tempest" if not walk else "aurora", sun=None if not walk else (540, 500), sun_r=160)
        k = clamp(t / 1.5) if open_ and not walk else 1.0
        gap = 80 + 340 * k
        water_wall(ctx, -60, 540 - gap, 500, 1750, t); water_wall(ctx, 540 + gap, W + 60, 500, 1750, t)
        ctx.rectangle(540 - gap, 1500, gap * 2, 300); _fill(ctx, "#c9a27a")
        if walk: povo(ctx, 540 - gap + 40, 540 + gap - 40, 1720, 300, 5, t, face=1, walk=True)
        pal = dict(PALS["moises"], robe="#a8845a", head="turbante", head_col="#c9a27a", beard="#e6e1d6", hair="#e6e1d6")
        if not walk: person(ctx, 540, FG, 700, "moises", "bracos", "fe", t, pal=pal)
    return _ep(d)

def S_jesse(filhos=1, samuel_pose="aponta"):
    def d(ctx, t, D):
        BG(ctx, t, "verde")
        person(ctx, 200, FG, 860, "samuel", samuel_pose, "neutro", t, look=1, talk=0.5)
        for i in range(filhos):
            x = 480 + i * 160
            person(ctx, x, FG, 900 - i * 40, "irmao" if i % 2 == 0 else "irmao2", "pe", "neutro", t + i, look=-0.5, a=P(t, 0.15 * i, 0.3))
    return _ep(d)

def S_davi_ovelhas(ungido=False):
    def d(ctx, t, D):
        BG(ctx, t, "verde")
        for i, (x, y) in enumerate(((170, 1700), (330, 1760), (800, 1730), (950, 1780))): sheep(ctx, x, y, 150, t + i, face=1 if x < 540 else -1)
        if ungido: beam(ctx, 540, 0, FG, 120, 600, t, a=0.35)
        person(ctx, 540, FG, 880, "davi", "bracos" if ungido else "pe", "feliz", t)
    return _ep(d)

def S_golias(davi=False, riso=False, cai=False):
    def d(ctx, t, D):
        BG(ctx, t, "deserto")
        if cai:
            ctx.save(); ctx.translate(700, FG); ctx.rotate(-math.pi / 2 * clamp(t / 0.8)); figure(ctx, 0, 0, 1300, "golias", "pe", "medo", t, shadow=False); ctx.restore()
        else:
            person(ctx, 720 if davi else 540, FG, 1350, "golias", "bracos" if riso else "aponta", "bravo", t, talk=1.0 if riso else 0.5, flip=-1 if davi else 1)
            ctx.save(); ctx.translate(720 if davi else 540, FG); spear(ctx, 260, -1100, 220, -300); ctx.restore()
        if davi: person(ctx, 200, FG, 520, "davi", "aponta", "fe", t, look=1)
    return _ep(d)

def S_exercito_medo():
    def d(ctx, t, D):
        BG(ctx, t, "deserto")
        for i, x in enumerate((150, 330, 750, 930)): person(ctx, x, FG, 640, "irmao2" if i % 2 else "irmao", "maos_rosto", "medo", t + i)
        person(ctx, 540, FG, 760, "saul", "pe", "medo", t)
    return _ep(d)

def S_pedras():
    def d(ctx, t, D):
        BG(ctx, t, "verde"); waves2(ctx, 1600, t, col="#4a8aa8", amp=6, layers=2)
        person(ctx, 540, FG - 40, 880, "davi", "segura", "fe", t)
        for i in range(5): ctx.arc(380 + i * 80, 1720, 26, 0, 6.3); _fill(ctx, "#9a9a9a", P(t, 0.2 * i, 0.2))
    return _ep(d)

def S_pedra_voa():
    def d(ctx, t, D):
        BG(ctx, t, "deserto"); k = clamp(t / max(D * 0.8, 0.1))
        person(ctx, 180, FG, 520, "davi", "bracos", "bravo", t)
        stone_fly(ctx, 260 + 520 * k, 1200 - 300 * k, 26)
        person(ctx, 800, FG, 1300, "golias", "pe", "medo", t, flip=-1)
    return _ep(d)

def S_saul_lanca():
    def d(ctx, t, D):
        palace(ctx, t)
        person(ctx, 300, FG, 940, "saul", "aponta", "bravo", t, look=1)
        k = clamp(t / 0.8); spear(ctx, 380, 1100, 380 + 400 * k, 1100 - 60 * k)
        person(ctx, 860, FG, 780, "davi", "maos_rosto", "medo", t, flip=-1)
    return _ep(d)

def S_caverna(saul=False, davi_pose="pe", homens=False, manto=False):
    def d(ctx, t, D):
        cave(ctx, t)
        if saul: person(ctx, 760, FG, 900, "saul", "pe", "neutro", t, flip=-1, look=0.8)
        if homens:
            for i, x in enumerate((120, 280)): person(ctx, x, FG, 620, "irmao" if i else "irmao2", "aponta", "bravo", t + i, talk=1.0, look=1)
        person(ctx, 460 if saul else 540, FG, 760, "davi", davi_pose, "neutro" if not manto else "fe", t, look=0.8)
        if manto:
            ctx.save(); ctx.translate(560, 1400 + 30 * math.sin(t * 2)); ctx.rotate(0.3); ctx.rectangle(-60, -30, 120, 60); _fill(ctx, "#6b3f8c"); ctx.restore()
    return _ep(d)

def S_jose_casa(irmaos=True, sonho=False):
    def d(ctx, t, D):
        BG(ctx, t, "noite" if sonho else "verde")
        if sonho:
            for i in range(6):
                wheat(ctx, 220 + i * 130, 1050, 260, col="#e8b23e", a=0.6 if i != 2 else 1.0)
        person(ctx, 540, FG, 880, "jose", "aponta" if sonho else "pe", "feliz", t, talk=0.8 if sonho else 0)
        if irmaos:
            for i, x in enumerate((140, 300, 780, 940)): person(ctx, x, FG, 660, "irmao" if i % 2 else "irmao2", "pe", "bravo", t + i, flip=1 if x < 540 else -1, look=1 if x < 540 else -1)
    return _ep(d)

def S_poco():
    def d(ctx, t, D):
        BG(ctx, t, "deserto"); well(ctx, 540, 1650, 380)
        person(ctx, 540, 1600 + 260 * clamp(t / max(D, 0.1)), 520, "jose", "bracos", "medo", t, shadow=False)
        ctx.rectangle(330, 1650, 420, 400); _fill(ctx, "#5a3a24")
        for i, x in enumerate((180, 900)): person(ctx, x, FG, 760, "irmao" if i else "irmao2", "aponta", "bravo", t + i, flip=1 if i == 0 else -1)
    return _ep(d)

def S_vendido():
    def d(ctx, t, D):
        BG(ctx, t, "deserto"); camel(ctx, 880, 1640, 300, t=t, flip=-1)
        person(ctx, 300, FG, 800, "irmao", "segura", "bravo", t, look=1)
        person(ctx, 640, FG, 640, "jose", "maos_rosto", "triste", t)
        for k in range(8): ctx.arc(330 + (k % 4) * 22, 1180 - (k // 4) * 20 - 30 * math.sin(t * 3 + k) * (1 - clamp(t / 1.5)), 14, 0, 6.3); _fill(ctx, "#c9c9cf")
    return _ep(d, [(540, 760, "20 MOEDAS", 0.2, 130, (220, 220, 228))])

def S_pai_chora():
    def d(ctx, t, D):
        BG(ctx, t, "noite")
        person(ctx, 540, FG, 920, "velho", "maos_rosto", "triste", t)
        ctx.save(); ctx.translate(780, 1680); ctx.rotate(0.2); ctx.rectangle(-90, -40, 180, 50); _fill(ctx, "#c4702e"); ctx.rectangle(-40, -30, 30, 30); _fill(ctx, "#8c1c2a"); ctx.restore()
    return _ep(d)

def S_acorrentado():
    def d(ctx, t, D):
        BG(ctx, t, "egito"); x = 380 + 160 * clamp(t / max(D, 0.1))
        person(ctx, x, FG, 900, "jose", "segura", "triste", t); chains(ctx, x, 1300, 60)
    return _ep(d)

def S_jose_chefe():
    def d(ctx, t, D):
        palace(ctx, t); person(ctx, 540, FG, 960, "jose", "aponta", "fe", t, talk=0.6)
        table(ctx, 830, FG, 360, 4, t)
    return _ep(d)

def S_mentira():
    def d(ctx, t, D):
        palace(ctx, t)
        person(ctx, 320, FG, 900, "princesa", "aponta", "bravo", t, talk=1.0, look=1, pal=dict(PALS["princesa"], robe="#b8392d", head_col="#2f5fa8"))
        person(ctx, 780, FG, 900, "jose", "maos_rosto", "medo", t, flip=-1)
    return _ep(d)

def S_prisao(pose="ajoelha_ora", mood="triste", presos=False):
    def d(ctx, t, D):
        prison(ctx, t)
        if presos:
            for i, x in enumerate((220, 860)): person(ctx, x, FG, 640, "irmao2" if i else "fiel", "pe", "neutro", t + i, flip=1 if i == 0 else -1, look=1 if i == 0 else -1)
        person(ctx, 540, FG, 880, "jose", pose, mood, t, talk=0.6 if presos else 0)
    return _ep(d)

def S_farao_sonho():
    def d(ctx, t, D):
        sky2(ctx, "noite"); night_stars(ctx, t)
        for i in range(4): cow(ctx, 160 + i * 250, 900, 200, True, a=0.85)
        for i in range(4): cow(ctx, 160 + i * 250, 1250, 200, False, a=0.85)
        person(ctx, 540, FG, 760, "farao", "maos_rosto", "medo", t)
    return _ep(d)

def S_jose_farao(gov=False):
    def d(ctx, t, D):
        palace(ctx, t)
        if gov:
            beam(ctx, 540, 0, FG, 120, 600, t, a=0.35); throne(ctx, 540, 1560, 420)
            person(ctx, 540, 1600, 900, "jose_eg", "bracos", "feliz", t, shadow=False)
        else:
            person(ctx, 300, FG, 880, "jose", "aponta", "fe", t, talk=0.9, look=1)
            throne(ctx, 760, 1600, 380); person(ctx, 760, 1640, 760, "farao", "pe", "neutro", t, flip=-1, shadow=False)
    return _ep(d)

def S_fartura_fome():
    def d(ctx, t, D):
        ctx.rectangle(0, 0, W / 2, H); _fill(ctx, "#d89a45"); ctx.rectangle(W / 2, 0, W / 2, H); _fill(ctx, "#5a3a2a")
        for i in range(5): wheat(ctx, 70 + i * 100, 1500, 400)
        for i in range(5): wheat(ctx, 610 + i * 100, 1500, 220, col="#6a5a3a")
    return _ep(d, [(270, 700, "7 ANOS", 0.0, 110, (255, 255, 255)), (810, 700, "7 ANOS", 0.4, 110, (255, 255, 255)),
                   (270, 830, "FARTURA", 0.0, 70, GOLD), (810, 830, "FOME", 0.4, 70, (232, 72, 58))])

def S_fome():
    def d(ctx, t, D):
        sky2(ctx, "sangue", sun=(540, 900), sun_r=360, sun_col="#ffb25a"); ctx.rectangle(0, 1400, W, 600); _fill(ctx, "#6a4a2a")
        for i in range(6): wheat(ctx, 140 + i * 160, 1560, 180, col="#5a4a2a")
        for i, x in enumerate((240, 540, 840)): person(ctx, x, FG, 720, "irmao" if i % 2 else "irmao2", "segura", "triste", t + i)
    return _ep(d)

def S_irmaos_curvam(chora=False, abraco=False):
    def d(ctx, t, D):
        palace(ctx, t)
        if abraco:
            person(ctx, 420, FG, 900, "jose_eg", "abraca", "triste", t, look=0.6)
            person(ctx, 660, FG, 880, "irmao", "abraca", "triste", t, flip=-1, look=-0.6)
            for i, x in enumerate((140, 940)): person(ctx, x, FG, 680, "irmao2", "pe", "feliz", t + i, flip=1 if i == 0 else -1)
            heart(ctx, 540, 700, 80, t)
        else:
            throne(ctx, 540, 1400, 340)
            person(ctx, 540, 1440, 760, "jose_eg", "maos_rosto" if chora else "pe", "triste" if chora else "neutro", t, shadow=False, talk=0.8 if chora else 0)
            for i, x in enumerate((140, 340, 740, 940)): person(ctx, x, FG, 640, "irmao" if i % 2 else "irmao2", "ajoelha_ora", "medo", t + i, flip=1 if x < 540 else -1)
    return _ep(d)

def S_cta_ep(who):
    def d(ctx, t, D):
        BG(ctx, t, "aurora"); heart(ctx, 540, 800, 100, t, a=P(t, 0.3, 0.4))
        person(ctx, 540, FG, 820, who, "ajoelha_ora", "feliz", t)
    return _ep(d)

PALS["jonas"] = PALS["jonas"]
EPS = {
 "jonas_ep1": ("SE DEUS TE CHAMAR...", "NÃO FUJA.", "Jonas · Episódio 1", [
    (S_ninive("jonas", "pe", "neutro", 0.0, 4, "cidade"), 0), (S_mar_fuga(False, "pe", "medo"), 1), (S_mar_fuga(True, "maos_rosto", "medo"), 3),
    (S_marinheiros(), 4), (S_dorme(), 6), (S_mar_fuga(True, "bracos", "triste"), 8), (S_cai_mar(), 9), (S_calmo(), 10), (S_afunda(), 11)], "jonas"),
 "jonas_ep2": ("MESMO QUANDO ESTIVER TUDO ESCURO...", "ORE.", "Jonas · Episódio 2", [
    (S_afunda(), 0), (S_peixe(True), 2), (S_barriga("maos_rosto", "triste"), 3), (S_barriga("ajoelha", "medo"), 4),
    (S_barriga("ajoelha_ora", "fe"), 6), (S_barriga("ajoelha_ora", "fe", True), 8), (S_praia(), 9), (S_barriga("ora", "fe", True), 10)], "jonas"),
 "jonas_ep3": ("DEUS PERDOOU.", "E ELE FICOU COM RAIVA.", "Jonas · Episódio 3", [
    (S_ninive("jonas", "pe", "fe", 0.0, 0, "aurora"), 0), (S_ninive("jonas", "aponta", "bravo", 1.0, 4), 2), (S_rei_cinzas(), 4),
    (S_ninive("rei_niv", "ajoelha_ora", "triste", 0.0, 4, "sangue"), 5), (T_jesus("aurora", "bracos", 0.0), 6), (S_jonas_bravo(), 7), (T_jesus("ouro", "bracos", 0.8, "jonas", "triste"), 9)], "jonas"),
 "moises_ep1": ("O BEBÊ QUE", "DEVIA MORRER.", "Moisés · Episódio 1", [
    (S_egito_ordem(), 0), (S_mae_esconde(), 1), (S_cesto_rio(), 2), (S_cesto_rio(True), 3), (S_princesa_bebe(), 4), (S_moises_principe("feliz"), 6)], "moises"),
 "moises_ep2": ("O PRÍNCIPE", "ASSASSINO.", "Moisés · Episódio 2", [
    (S_moises_principe(), 0), (S_escravo_apanha(), 1), (S_moises_mata(), 2), (S_ovelhas(), 3), (S_sarca(), 5), (S_sarca(True), 6), (S_ovelhas("moises", "aurora", "aponta", "fe"), 9)], "moises"),
 "moises_ep3": ("SEM SAÍDA?", "DEUS ABRE O MAR.", "Moisés · Episódio 3", [
    (S_faraonao(), 0), (S_pragas(), 2), (S_exodo(), 3), (S_exodo(True), 4), (S_encurralado(), 5), (S_mar_abre(), 8), (S_mar_abre(True, True), 10)], "moises"),
 "davi_ep1": ("NINGUÉM CHAMOU", "O CAÇULA.", "Davi · Episódio 1", [
    (S_jesse(0, "pe"), 0), (S_jesse(3), 1), (S_jesse(1, "aponta"), 2), (S_jesse(1, "bracos"), 3), (T_coracao("samuel", "ouro"), 4),
    (S_jesse(4, "maos_rosto"), 5), (S_davi_ovelhas(), 7), (S_davi_ovelhas(True), 9)], "davi"),
 "davi_ep2": ("O GAROTO CONTRA", "O GIGANTE.", "Davi · Episódio 2", [
    (S_golias(), 0), (S_exercito_medo(), 2), (S_golias(True), 3), (S_pedras(), 7), (S_golias(True, True), 8), (S_pedra_voa(), 10), (S_golias(True, False, True), 12)], "davi"),
 "davi_ep3": ("ELE PODIA MATAR", "O REI.", "Davi · Episódio 3", [
    (S_davi_ovelhas(True), 0), (S_saul_lanca(), 1), (S_caverna(False, "maos_rosto"), 3), (S_caverna(True, "pe"), 4), (S_caverna(True, "pe", True), 5),
    (S_caverna(True, "aponta", False, True), 7), (S_caverna(False, "ajoelha_ora"), 8)], "davi"),
 "jose_ep1": ("VENDIDO PELOS", "PRÓPRIOS IRMÃOS.", "José · Episódio 1", [
    (S_jose_casa(), 0), (S_jose_casa(False, True), 1), (S_poco(), 3), (S_vendido(), 4), (S_pai_chora(), 5), (S_acorrentado(), 6)], "jose"),
 "jose_ep2": ("DA PRISÃO", "AO PALÁCIO.", "José · Episódio 2", [
    (S_acorrentado(), 0), (S_jose_chefe(), 1), (S_mentira(), 2), (S_prisao(), 3), (S_prisao("aponta", "fe", True), 4), (S_farao_sonho(), 5),
    (S_jose_farao(), 6), (S_fartura_fome(), 7), (S_jose_farao(True), 8)], "jose"),
 "jose_ep3": ("ELE PODIA SE VINGAR.", "E CHOROU.", "José · Episódio 3", [
    (S_fome(), 0), (S_irmaos_curvam(), 2), (S_jose_farao(True), 4), (S_irmaos_curvam(True), 7), (S_irmaos_curvam(False, True), 9)], "jose_eg"),
}

T1, T2, SERIE, _sc, _cta_who = EPS[EP_ID]
_sc = sorted({i: f for f, i in _sc}.items())
SENTS0 = _re.split(r'(?<=[.?!])\s+', TEXT)
_cta = next(i for i, s in enumerate(SENTS0) if i > 1 and _re.search(r"^(Segue o perfil|Manda pra)", s))
SCENES = [(f, i) for i, f in _sc if i < _cta] + [(S_cta_ep(_cta_who), _cta)]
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
