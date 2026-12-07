# Serie "Oracoes" (lote 3). Um arquivo por video define ORACAO = "<chave>" e executa este.
import json as _json
TEXT = _json.load(open(f"{BASE}/stories/lote3.json"))[ORACAO]
DISP = []
HEADER = globals().get("HEADER_OVR", "ORAÇÃO DE HOJE")
BIG_HOOK = True
GLOW_STYLE = "HEADER_OVR" in globals()
MUSIC = {"style": "piano"}


def story_sfx(S, fx):
    a, D = S(0); fx["chime"](a + 0.05, 0.35)


def _fit(text, size, maxw=960):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 10, 10); c = cairo.Context(sf)
    c.select_font_face("Noto Serif CJK HK", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
    while size > 40:
        c.set_font_size(size); w = sum(c.text_extents(ch).x_advance for ch in text) + 0.06 * size * (len(text) - 1)
        if w <= maxw: break
        size -= 4
    return size


def two_line_title(ctx, l1, l2, a, size=92):
    s = min(_fit(l1, size), _fit(l2, size))
    serif_title(ctx, l1, 450, s, a, spacing=0.06); serif_title(ctx, l2, 450 + int(s * 1.3), s, a, spacing=0.06)


# ---------------------------------------------------------------- elementos
def motes(ctx, t, n=40, seed=11, col=(1, 0.92, 0.7), a=0.55):
    """Particulas de luz subindo (da vida a todas as cenas)."""
    rnd = random.Random(seed)
    for i in range(n):
        x0, sp, r, ph = rnd.uniform(0, W), rnd.uniform(25, 70), rnd.uniform(2, 6), rnd.uniform(0, 6.3)
        y = (rnd.uniform(0, H) - t * sp) % H
        x = x0 + 18 * math.sin(t * 0.7 + ph)
        al = a * (0.35 + 0.65 * abs(math.sin(t * 1.3 + ph)))
        g = cairo.RadialGradient(x, y, 0, x, y, r * 4)
        g.add_color_stop_rgba(0, col[0], col[1], col[2], al); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
        ctx.set_source(g); ctx.arc(x, y, r * 4, 0, 6.3); ctx.fill()


def vignette(ctx, a=0.55):
    g = cairo.RadialGradient(W / 2, H * 0.55, H * 0.25, W / 2, H * 0.55, H * 0.75)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, a)
    ctx.set_source(g); ctx.rectangle(0, 0, W, H); ctx.fill()


def beam(ctx, x, top, bottom, w0, w1, t, a=0.35, col=(1, 0.95, 0.78)):
    g = cairo.LinearGradient(0, top, 0, bottom)
    al = a * (0.85 + 0.15 * math.sin(t * 2))
    g.add_color_stop_rgba(0, col[0], col[1], col[2], al); g.add_color_stop_rgba(1, col[0], col[1], col[2], al * 0.15)
    ctx.move_to(x - w0 / 2, top); ctx.line_to(x + w0 / 2, top); ctx.line_to(x + w1 / 2, bottom); ctx.line_to(x - w1 / 2, bottom); ctx.close_path()
    ctx.set_source(g); ctx.fill()


def candle(ctx, x, y, s, t, a=1.0):
    glow_box(ctx, x, y - s * 1.25, s * 2.6, col=(1, 0.72, 0.3), a=0.55 * a * (0.9 + 0.1 * math.sin(t * 9)))
    ctx.set_source_rgba(0.93, 0.88, 0.78, a); ctx.rectangle(x - s * 0.22, y - s, s * 0.44, s); ctx.fill()
    ctx.set_source_rgba(0.2, 0.15, 0.1, a); ctx.set_line_width(s * 0.03); ctx.move_to(x, y - s); ctx.line_to(x, y - s * 1.06); ctx.stroke()
    fl = 1 + 0.08 * math.sin(t * 13) + 0.05 * math.sin(t * 7.3)
    sw = 0.04 * math.sin(t * 5)
    for k, (c, sc) in enumerate((((1, 0.6, 0.15), 1.0), ((1, 0.92, 0.55), 0.6))):
        ctx.save(); ctx.translate(x, y - s * 1.06); ctx.rotate(sw); ctx.scale(s * 0.11 * sc, s * 0.36 * sc * fl)
        ctx.move_to(0, 0); ctx.curve_to(1.2, -0.3, 0.6, -0.8, 0, -1.25); ctx.curve_to(-0.6, -0.8, -1.2, -0.3, 0, 0)
        ctx.restore(); ctx.set_source_rgba(c[0], c[1], c[2], a * 0.95); ctx.fill()


def house(ctx, x, y, s, light=1.0, a=1.0):
    ctx.set_source_rgba(0.06, 0.04, 0.08, a)
    ctx.rectangle(x - s * 0.5, y - s * 0.55, s, s * 0.55); ctx.fill()
    ctx.move_to(x - s * 0.62, y - s * 0.55); ctx.line_to(x, y - s * 0.95); ctx.line_to(x + s * 0.62, y - s * 0.55); ctx.close_path(); ctx.fill()
    for wx in (-0.27, 0.15):
        window_frame(ctx, x + wx * s, y - s * 0.42, s * 0.16, s * 0.16, a=light * a)
    ctx.set_source_rgba(1, 0.82, 0.45, 0.85 * light * a); ctx.rectangle(x - s * 0.06, y - s * 0.3, s * 0.12, s * 0.3); ctx.fill()


def bed(ctx, x, y, s, a=1.0):
    ctx.set_source_rgba(0.08, 0.06, 0.1, a)
    ctx.rectangle(x - s * 0.6, y - s * 0.25, s * 1.2, s * 0.12); ctx.fill()
    ctx.rectangle(x - s * 0.6, y - s * 0.45, s * 0.06, s * 0.45); ctx.fill(); ctx.rectangle(x + s * 0.54, y - s * 0.32, s * 0.06, s * 0.32); ctx.fill()
    ctx.set_source_rgba(0.85, 0.85, 0.9, 0.9 * a); ctx.save(); ctx.translate(x - s * 0.42, y - s * 0.31); ctx.scale(s * 0.12, s * 0.05); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(0.55, 0.6, 0.75, 0.9 * a); ctx.rectangle(x - s * 0.3, y - s * 0.34, s * 0.85, s * 0.1); ctx.fill()


def door(ctx, x, y, w, h, open_, t, a=1.0):
    beam(ctx, x, y - h, y + 260, w, w * 2.6, t, a=0.3 * open_)
    ctx.set_source_rgba(1, 0.9, 0.6, 0.95 * open_ * a); ctx.rectangle(x - w / 2, y - h, w, h); ctx.fill()
    ctx.set_source_rgba(0.12, 0.08, 0.06, a)
    ctx.rectangle(x - w / 2 - 22, y - h - 22, w + 44, 22); ctx.fill(); ctx.rectangle(x - w / 2 - 22, y - h, 22, h); ctx.fill(); ctx.rectangle(x + w / 2, y - h, 22, h); ctx.fill()
    pw = w * (1 - open_ * 0.85)
    ctx.set_source_rgba(0.2, 0.13, 0.09, a); ctx.rectangle(x - w / 2, y - h, pw, h); ctx.fill()


def bg(ctx, mood, t, D, z=(1.0, 1.07), cy=1100, sun=None, sun_r=0):
    zoom(ctx, t, D, z[0], z[1], cy=cy)
    sky(ctx, mood, sun, sun_r, horizon=1500)
    if mood in ("moon", "night", "storm"): stars(ctx, 0.6 if mood != "storm" else 0.15)


# ---------------------------------------------------------------- cenas (fabricas)

# ---- personagens no estilo "manto brilhante" (referencia: @voceebiblia)
PALETA = [((0.20, 0.78, 0.70), (0.55, 1.0, 0.92)), ((0.26, 0.45, 0.90), (0.62, 0.78, 1.0)),
          ((0.86, 0.33, 0.58), (1.0, 0.70, 0.85)), ((0.93, 0.62, 0.22), (1.0, 0.86, 0.55)),
          ((0.55, 0.38, 0.88), (0.80, 0.68, 1.0))]
_cor_i = [0]

def cloak(ctx, x, y, h, face=1, kneel=False, glow=0.0, pal=None, armF=-0.6, **_):
    if pal is None:
        pal = PALETA[int(abs(x) / 97 + h / 53) % len(PALETA)]
    base, rim = pal
    hh = h * (0.72 if kneel else 1.0)
    if glow > 0:
        rg = cairo.RadialGradient(x, y - hh * 0.55, 0, x, y - hh * 0.55, hh * 0.9)
        rg.add_color_stop_rgba(0, *rim, 0.35 * glow); rg.add_color_stop_rgba(1, *rim, 0)
        ctx.set_source(rg); ctx.arc(x, y - hh * 0.55, hh * 0.9, 0, 6.3); ctx.fill()
    ctx.save(); ctx.translate(x, y); ctx.scale(hh * face, hh)
    def path():
        ctx.new_path()
        ctx.move_to(-0.30, 0.0)
        ctx.curve_to(-0.26, -0.35, -0.22, -0.62, -0.16, -0.80)
        ctx.curve_to(-0.12, -1.02, 0.14, -1.04, 0.17, -0.82)
        ctx.curve_to(0.22, -0.62, 0.27, -0.35, 0.31, 0.0)
        ctx.curve_to(0.10, 0.03, -0.10, 0.03, -0.30, 0.0)
        ctx.close_path()
    # brilho do contorno
    for lw, al in ((0.09, 0.10), (0.05, 0.22), (0.022, 0.95)):
        path(); ctx.set_source_rgba(*rim, al); ctx.set_line_width(lw); ctx.stroke()
    path()
    lg = cairo.LinearGradient(0, -1, 0, 0)
    lg.add_color_stop_rgb(0, *[min(1, c * 1.15) for c in base]); lg.add_color_stop_rgb(1, *[c * 0.45 for c in base])
    ctx.set_source(lg); ctx.fill()
    # abertura do capuz (rosto escondido)
    ctx.save(); ctx.translate(0.04, -0.80); ctx.scale(0.075, 0.10); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
    ctx.set_source_rgb(0.04, 0.03, 0.08); ctx.fill()
    # manga / braco
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ax, ay = 0.08, -0.66
    ex, ey = ax + 0.30 * math.sin(-armF if armF < 0 else 0.5), ay + 0.30 * math.cos(-armF if armF < 0 else 0.5) * (-1 if armF < -1.5 else 1)
    for lw, col, al in ((0.11, rim, 0.25), (0.075, base, 1.0)):
        ctx.set_source_rgba(*col, al); ctx.set_line_width(lw); ctx.move_to(ax, ay); ctx.line_to(ex, ey); ctx.stroke()
    ctx.restore()

if GLOW_STYLE:
    person = cloak


def S_hook(l1, l2, mood="night"):
    def f(ctx, t, D):
        k = 1 + 0.03 * math.sin(t * 2.2)
        zoom(ctx, t, D, 1.12, 1.0, cy=900)
        sky(ctx, mood, (540, 1050), 180, horizon=1800)
        rays(ctx, 540, 1050, 22, 0.12 * k, rot=t * 0.08)
        glow_box(ctx, 540, 1050, 520, col=(1, 0.85, 0.55), a=0.45 * k)
        person(ctx, 540, 1900, 820, face=1, kneel=True, robe=True, armF=-2.5, armB=-2.3, head_tilt=-0.3, glow=0.4)
        motes(ctx, t, 55)
        vignette(ctx)
        if not BIG_HOOK: two_line_title(ctx, l1, l2, 1.0, size=96)
    if BIG_HOOK: f.hook = (l1, l2)
    return f


def S_kneel(mood="moon", light=True):
    def f(ctx, t, D):
        bg(ctx, mood, t, D, sun=(780, 360) if mood == "moon" else (540, 1250), sun_r=80 if mood == "moon" else 240)
        hills(ctx, 1380, layers=("#1d1b3a", "#141229", "#0a0916")); ground(ctx, GY + 40)
        if light: beam(ctx, 540, 0, GY + 60, 120, 520, t)
        person(ctx, 540, GY + 60, 640, face=1, kneel=True, robe=True, armF=-1.9, armB=-1.7, head_tilt=0.35, glow=0.35 if light else 0)
        motes(ctx, t); vignette(ctx)
    return f


def S_candle(mood="night"):
    def f(ctx, t, D):
        zoom(ctx, t, D, 1.0, 1.1, cy=1250)
        ctx.set_source_rgba(*hexc("#07050a")); ctx.rectangle(0, 0, W, H); ctx.fill()
        glow_box(ctx, 540, 1150, 900, col=(1, 0.55, 0.2), a=0.18)
        for i, (x, s) in enumerate(((330, 230), (540, 330), (760, 260))):
            candle(ctx, x, 1560 - (i % 2) * 40, s, t + i * 1.7)
        ctx.set_source_rgba(0.04, 0.03, 0.05, 1); ctx.rectangle(0, 1560, W, H); ctx.fill()
        motes(ctx, t, 30, col=(1, 0.75, 0.4)); vignette(ctx, 0.7)
    return f


def S_verse(l1, l2, ref, mood="dawn"):
    def f(ctx, t, D):
        bg(ctx, mood, t, D, z=(1.0, 1.06), cy=1300, sun=(540, 1300), sun_r=260)
        rays(ctx, 540, 1300, 18, 0.10, rot=t * 0.05)
        hills(ctx, 1420, layers=("#6b4a7e", "#3a2752", "#1b1226")); ground(ctx, GY + 80)
        scroll(ctx, 540, 1640, 520, 150, a=0.95)
        motes(ctx, t)
        two_line_title(ctx, l1, l2, P(t, 0.1, 0.5), size=78)
        serif_title(ctx, ref, 700, 48, P(t, 0.6, 0.5), color="#ffd64a", spacing=0.08)
    return f


def S_sunrise(arms=True):
    def f(ctx, t, D):
        bg(ctx, "dawn", t, D, cy=1250, sun=(540, 1330 - 60 * clamp(t / D)), sun_r=250)
        rays(ctx, 540, 1300, 20, 0.12, rot=t * 0.05)
        hills(ctx, 1380, layers=("#8a5a7e", "#4a2f5e", "#22142e")); ground(ctx, GY + 40)
        person(ctx, 540, GY + 50, 600, face=1, robe=True, armF=-2.6 if arms else 0.2, armB=-2.4 if arms else -0.2, head_tilt=-0.25)
        motes(ctx, t); vignette(ctx, 0.4)
    return f


def S_storm(alone=True):
    def f(ctx, t, D):
        sh = 2 * math.sin(t * 19); ctx.translate(sh, 0)
        bg(ctx, "storm", t, D, cy=1200)
        hills(ctx, 1380, layers=("#1a1f2a", "#11151e", "#080a10")); ground(ctx, GY + 40)
        rain(ctx, t, n=200, a=0.4)
        lightning(ctx, t, D * 0.45, x=760, seed=5)
        person(ctx, 520, GY + 60, 560, face=1, robe=True, hood=True, armF=0.6, armB=0.5, head_tilt=0.45, lean=0.08)
        vignette(ctx, 0.65)
    return f


def S_presence():
    """Pessoa na chuva com uma luz/figura ao lado (Deus presente na tempestade)."""
    def f(ctx, t, D):
        bg(ctx, "storm", t, D, cy=1200)
        hills(ctx, 1380, layers=("#1a1f2a", "#11151e", "#080a10")); ground(ctx, GY + 40)
        rain(ctx, t, n=160, a=0.3)
        k = P(t, 0.2, 0.8)
        beam(ctx, 600, 0, GY + 60, 160, 700, t, a=0.4 * k)
        person(ctx, 470, GY + 60, 560, face=1, robe=True, hood=True, armF=0.5, head_tilt=0.3)
        person(ctx, 660, GY + 60, 620, face=-1, robe=True, long_hair=True, beard=True, armF=1.5 * k, glow=0.9 * k, a=0.9 * k)
        motes(ctx, t, 30); vignette(ctx, 0.55)
    return f


def S_burden():
    def f(ctx, t, D):
        bg(ctx, "dusk", t, D, cy=1250, sun=(300, 1250), sun_r=200)
        hills(ctx, 1380); ground(ctx, GY + 40)
        st, aF, aB, bob = walking(t, 3)
        x = 300 + 120 * clamp(t / D)
        ctx.set_source_rgba(0.1, 0.07, 0.09, 1); ctx.arc(x - 40, GY - 470, 150, 0, 6.3); ctx.fill()  # fardo nas costas
        person(ctx, x, GY + 50, 560, face=1, robe=True, stride=st * 0.6, bob=bob, lean=0.25, head_tilt=0.4, armF=0.4)
        motes(ctx, t, 20); vignette(ctx, 0.6)
    return f


def S_light_on():
    def f(ctx, t, D):
        bg(ctx, "moon", t, D, cy=1200, sun=(820, 330), sun_r=70)
        hills(ctx, 1380, layers=("#1d1b3a", "#141229", "#0a0916")); ground(ctx, GY + 40)
        k = P(t, 0.15, 0.7)
        beam(ctx, 540, 0, GY + 60, 140, 600, t, a=0.5 * k)
        person(ctx, 540, GY + 60, 600, face=1, robe=True, armF=-2.2 * k + 0.2, armB=-2.0 * k, head_tilt=-0.35 * k, glow=0.6 * k)
        motes(ctx, t, 50); vignette(ctx, 0.5)
    return f


def S_family(n=4, mood="dusk", house_=True):
    def f(ctx, t, D):
        bg(ctx, mood, t, D, cy=1250, sun=(540, 1260) if mood != "moon" else (820, 330), sun_r=230 if mood != "moon" else 70)
        hills(ctx, 1380); ground(ctx, GY + 40)
        if house_: house(ctx, 540, GY - 220, 520)
        hs = [560, 520, 330, 280, 360][:n]; xs = [300, 470, 640, 780, 900][:n]
        for i, (x, h) in enumerate(zip(xs, hs)):
            kw = dict(face=1 if i % 2 == 0 else -1, armF=1.4, armB=-1.4, robe=True)
            if i == 1: kw["long_hair"] = True
            person(ctx, x, GY + 70, h, **kw)
        beam(ctx, 540, 0, GY + 80, 200, 900, t, a=0.18)
        motes(ctx, t); vignette(ctx, 0.5)
    return f


def S_parent_child(mood="dawn"):
    def f(ctx, t, D):
        bg(ctx, mood, t, D, cy=1250, sun=(780, 1250), sun_r=220)
        hills(ctx, 1380); ground(ctx, GY + 40)
        st, aF, aB, bob = walking(t, 4)
        dx = 80 * clamp(t / D)
        person(ctx, 420 + dx, GY + 60, 600, face=1, robe=True, long_hair=True, stride=st * 0.6, bob=bob, armF=0.9)
        person(ctx, 600 + dx, GY + 60, 330, face=1, stride=st * 0.6, bob=bob, armB=-0.9)
        motes(ctx, t); vignette(ctx, 0.45)
    return f


def S_bedroom(sick=False):
    def f(ctx, t, D):
        zoom(ctx, t, D, 1.0, 1.08, cy=1300)
        ctx.set_source_rgba(*hexc("#0b0c18")); ctx.rectangle(0, 0, W, H); ctx.fill()
        window_frame(ctx, 760, 620, 260, 320, light="#9fb4ff")
        beam(ctx, 760, 780, 1650, 260, 520, t, a=0.22, col=(0.7, 0.8, 1))
        bed(ctx, 500, 1600, 760)
        if sick:
            person(ctx, 820, 1620, 560, face=-1, robe=True, long_hair=True, kneel=True, armF=-1.8, armB=-1.6, head_tilt=0.3)
        motes(ctx, t, 25, col=(0.8, 0.85, 1)); vignette(ctx, 0.6)
    return f


def S_house_angels():
    def f(ctx, t, D):
        bg(ctx, "moon", t, D, cy=1200, sun=(820, 320), sun_r=70)
        hills(ctx, 1380, layers=("#1d1b3a", "#141229", "#0a0916")); ground(ctx, GY + 40)
        house(ctx, 540, GY + 20, 560)
        k = P(t, 0.2, 0.8)
        for i, x in enumerate((170, 910)):
            angel(ctx, x, GY - 40 + 12 * math.sin(t * 1.5 + i), 520, a=0.9 * k, t=t)
        motes(ctx, t, 40); vignette(ctx, 0.55)
    return f


def S_shelter():
    """Debaixo das asas: grande anjo/asas cobrindo uma pessoa."""
    def f(ctx, t, D):
        bg(ctx, "night", t, D, cy=1100)
        rays(ctx, 540, 900, 18, 0.08, rot=t * 0.04)
        archangel(ctx, 540, 1700, 1250, t, sword_up=0.0, shield=True, glow=0.8)
        person(ctx, 540, 1760, 420, face=1, kneel=True, robe=True, armF=-1.9, armB=-1.7, head_tilt=0.3)
        motes(ctx, t, 50); vignette(ctx, 0.5)
    return f


def S_door():
    def f(ctx, t, D):
        bg(ctx, "night", t, D, cy=1250)
        ctx.set_source_rgba(*hexc("#0c0a12")); ctx.rectangle(0, 0, W, H); ctx.fill()
        door(ctx, 600, 1560, 300, 640, P(t, 0.2, D * 0.6), t)
        person(ctx, 330, 1600, 560, face=1, robe=True, armF=0.6, head_tilt=-0.1)
        ctx.set_source_rgba(0.03, 0.02, 0.04, 1); ctx.rectangle(0, 1580, W, H); ctx.fill()
        motes(ctx, t, 30); vignette(ctx, 0.55)
    return f


def S_bills():
    def f(ctx, t, D):
        zoom(ctx, t, D, 1.0, 1.06, cy=1300)
        ctx.set_source_rgba(*hexc("#100c10")); ctx.rectangle(0, 0, W, H); ctx.fill()
        glow_box(ctx, 540, 1150, 520, col=(1, 0.8, 0.45), a=0.35)
        rnd = random.Random(4)
        for i in range(9):
            x, y, r = 240 + rnd.uniform(0, 600), 1180 + rnd.uniform(0, 260), rnd.uniform(-0.5, 0.5)
            ctx.save(); ctx.translate(x, y + 30 * P(t, i * 0.15, 0.5)); ctx.rotate(r)
            ctx.set_source_rgba(0.95, 0.93, 0.88, 0.95); ctx.rectangle(-90, -120, 180, 240); ctx.fill()
            ctx.set_source_rgba(0.6, 0.6, 0.6, 1)
            for ln in range(6): ctx.rectangle(-65, -90 + ln * 30, 130 if ln % 2 else 90, 8); ctx.fill()
            ctx.restore()
        person(ctx, 540, 1950, 900, face=1, robe=True, armF=-2.6, armB=-2.5, head_tilt=0.5)
        vignette(ctx, 0.7)
    return f


def S_amen(mood="dawn"):
    def f(ctx, t, D):
        bg(ctx, mood, t, D, z=(1.0, 1.1), cy=1000, sun=(540, 1050), sun_r=280)
        rays(ctx, 540, 1050, 22, 0.14, rot=t * 0.06)
        glow_box(ctx, 540, 1050, 560, col=(1, 0.9, 0.6), a=0.5)
        hills(ctx, 1480, layers=("#6b4a7e", "#3a2752", "#1b1226")); ground(ctx, GY + 120)
        motes(ctx, t, 60)
        pop = 1 + 0.25 * (1 - P(t, 0, 0.5))
        serif_title(ctx, "AMÉM", 560, int(210 * pop), P(t, 0, 0.3))
    return f


def S_cta(mood="dawn"):
    def f(ctx, t, D):
        cta_scene(ctx, t, D, mood=mood, fig=lambda c: person(c, 540, GY + 40, 420, face=1, kneel=True, robe=True, armF=-1.9, armB=-1.7, head_tilt=0.3, a=0.9))
        motes(ctx, t, 35)
    return f


def S_words(l1, l2, mood="night", fig="kneel"):
    """Frase forte na tela sobre um fundo."""
    base = {"kneel": S_kneel(mood, True), "sunrise": S_sunrise(), "storm": S_storm(), "light": S_light_on()}[fig]
    def f(ctx, t, D):
        base(ctx, t, D)
        two_line_title(ctx, l1, l2, P(t, 0.05, 0.4), size=84)
    return f


# ---------------------------------------------------------------- roteiros
_R = {
    "deus_fala": [(S_hook("PARE UM", "MINUTO"), 0), (S_light_on(), 1), (S_burden(), 2), (S_storm(), 4), (S_words("MAS DEUS", "VÊ", "night", "light"), 5),
                  (S_verse("VINDE A MIM,", "OS CANSADOS", "MATEUS 11:28"), 6), (S_presence(), 7), (S_words("ELE NÃO", "DESISTIU", "dawn", "sunrise"), 9),
                  (S_kneel("moon"), 11), (S_candle(), 13), (S_cta(), 15)],
    "dormir": [(S_hook("ORAÇÃO", "PARA DORMIR", "moon"), 0), (S_bedroom(), 1), (S_candle(), 3), (S_kneel("moon"), 5),
               (S_verse("EM PAZ", "ME DEITO", "SALMO 4:8", "moon"), 6), (S_family(4, "moon"), 7), (S_house_angels(), 9), (S_sunrise(), 11), (S_amen("moon"), 12), (S_cta("moon"), 13)],
    "ansiedade": [(S_hook("RESPIRA", "FUNDO", "night"), 0), (S_storm(), 1), (S_verse("NÃO ANDEIS", "ANSIOSOS", "FILIPENSES 4:6"), 3), (S_light_on(), 5),
                  (S_bills(), 6), (S_family(3, "dusk", False), 9), (S_kneel("moon"), 10), (S_candle(), 12), (S_amen(), 14), (S_cta(), 15)],
    "salmo91": [(S_hook("SALMO 91", "PROTEÇÃO", "night"), 0), (S_kneel("moon"), 1), (S_shelter(), 2), (S_verse("MEU REFÚGIO,", "MINHA FORTALEZA", "SALMO 91:2"), 3),
                (S_storm(), 4), (S_shelter(), 5), (S_house_angels(), 6), (S_words("NÃO SERÁS", "ATINGIDO", "night", "light"), 7), (S_house_angels(), 8), (S_cta(), 9)],
    "familia": [(S_hook("PELA SUA", "FAMÍLIA", "dusk"), 0), (S_kneel("dusk"), 1), (S_family(4, "dusk"), 2), (S_parent_child(), 4), (S_family(2, "dawn", False), 6),
                (S_light_on(), 7), (S_house_angels(), 10), (S_verse("EU E A MINHA CASA", "SERVIREMOS AO SENHOR", "JOSUÉ 24:15"), 11), (S_amen(), 13), (S_cta(), 14)],
    "filhos": [(S_hook("PELOS SEUS", "FILHOS", "dawn"), 0), (S_kneel("dusk"), 1), (S_parent_child(), 2), (S_storm(), 4), (S_sunrise(), 5), (S_presence(), 6),
               (S_family(4, "dawn"), 8), (S_verse("ENSINA A", "CRIANÇA", "PROVÉRBIOS 22:6"), 9), (S_amen(), 10), (S_cta(), 11)],
    "manha": [(S_hook("ANTES DO", "CELULAR", "dawn"), 0), (S_sunrise(False), 1), (S_sunrise(True), 2), (S_parent_child("day"), 5), (S_door(), 6), (S_light_on(), 8),
              (S_verse("ESTE É O DIA", "QUE O SENHOR FEZ", "SALMO 118:24", "day"), 10), (S_words("SEJA", "LUZ", "dawn", "sunrise"), 11), (S_amen("day"), 12), (S_cta("day"), 13)],
    "conversa": [(S_hook("UMA CONVERSA", "COM DEUS", "night"), 0), (S_storm(), 1), (S_light_on(), 3), (S_words("EU OUVI", "CADA ORAÇÃO", "night", "light"), 4), (S_kneel("moon", False), 6),
                 (S_presence(), 7), (S_words("EU TE AMO", "DO MESMO JEITO", "dawn", "sunrise"), 9), (S_sunrise(False), 11), (S_verse("NÃO TE", "DEIXAREI", "HEBREUS 13:5"), 14),
                 (S_presence(), 15), (S_cta(), 17)],
    "trabalho": [(S_hook("ORAÇÃO PELO", "TRABALHO", "night"), 0), (S_kneel("moon"), 1), (S_bills(), 2), (S_candle(), 4), (S_door(), 6), (S_sunrise(), 8),
                 (S_verse("DEUS SUPRIRÁ", "TUDO", "FILIPENSES 4:19"), 9), (S_amen(), 11), (S_cta(), 12)],
    "saude": [(S_hook("ORAÇÃO", "PELA SAÚDE", "night"), 0), (S_light_on(), 1), (S_bedroom(True), 2), (S_family(3, "dusk", False), 4), (S_candle(), 6),
              (S_verse("PELAS SUAS FERIDAS", "FOMOS SARADOS", "ISAÍAS 53:5"), 8), (S_presence(), 9), (S_amen(), 10), (S_cta(), 11)],
    "gratidao": [(S_hook("OBRIGADO,", "SENHOR", "dawn"), 0), (S_kneel("dusk"), 1), (S_sunrise(True), 2), (S_sunrise(False), 3), (S_door(), 4), (S_family(4, "dusk"), 5),
                 (S_storm(), 6), (S_presence(), 7), (S_verse("EM TUDO", "DAI GRAÇAS", "1 TESSALONICENSES 5:18"), 8), (S_words("ESCOLHO A", "GRATIDÃO", "dawn", "sunrise"), 9), (S_amen(), 10), (S_cta(), 11)],
    "medo": [(S_hook("NÃO TENHA", "MEDO", "night"), 0), (S_storm(), 1), (S_burden(), 2), (S_presence(), 3), (S_storm(False), 4), (S_light_on(), 5), (S_candle(), 6),
             (S_verse("NÃO TEMAS,", "EU SOU CONTIGO", "ISAÍAS 41:10"), 7), (S_words("EU NÃO ESTOU", "SOZINHO", "dawn", "sunrise"), 8), (S_amen(), 10), (S_cta(), 11)],
    "casamento": [(S_hook("PELO SEU", "CASAMENTO", "dusk"), 0), (S_kneel("dusk"), 1), (S_family(2, "dusk"), 2), (S_candle(), 4), (S_house_angels(), 5), (S_family(2, "dawn", False), 6),
                  (S_presence(), 7), (S_verse("O AMOR", "TUDO SUPORTA", "1 CORÍNTIOS 13:7"), 8), (S_amen(), 10), (S_cta(), 11)],
    "provisao": [(S_hook("AS CONTAS", "APERTARAM?", "night"), 0), (S_bills(), 1), (S_kneel("moon"), 3), (S_door(), 4), (S_candle(), 5), (S_sunrise(), 6),
                 (S_verse("O SENHOR É", "MEU PASTOR", "SALMO 23:1"), 7), (S_words("NADA ME", "FALTARÁ", "dawn", "sunrise"), 8), (S_amen(), 9), (S_cta(), 10)],
    "bencao": [(S_hook("RECEBA ESSA", "BÊNÇÃO", "dawn"), 0), (S_verse("O SENHOR", "TE ABENÇOE", "NÚMEROS 6:24"), 1), (S_house_angels(), 2), (S_amen(), 3), (S_cta(), 4)],
    "tatuagem": [(S_hook("TATUAGEM", "É PECADO?", "night"), 0), (S_words("SIM OU", "NÃO?", "night", "light"), 1), (S_verse("NÃO FAREIS", "MARCAS NO CORPO", "LEVÍTICO 19:28", "night"), 3),
                 (S_storm(), 4), (S_verse("O CORPO É", "TEMPLO", "1 CORÍNTIOS 6:19"), 5), (S_kneel("dusk"), 6), (S_words("DEUS OLHA", "O CORAÇÃO", "dawn", "sunrise"), 8),
                 (S_presence(), 9), (S_words("E VOCÊ,", "O QUE ACHA?", "dusk", "light"), 11), (S_cta(), 13)],
    "brigado": [(S_hook("DORMIR", "BRIGADO?", "night"), 0), (S_bedroom(), 1), (S_verse("NÃO SE PONHA", "O SOL SOBRE A IRA", "EFÉSIOS 4:26", "dusk"), 2), (S_storm(), 4),
                (S_family(2, "dusk", False), 7), (S_words("1. VERDADE", "COM AMOR", "dusk", "light"), 8), (S_words("2. PERDOAR", "COMO CRISTO", "dawn", "light"), 9),
                (S_words("3. PROCURAR", "A PAZ", "dawn", "sunrise"), 10), (S_candle(), 12), (S_cta("moon"), 14)],
    "dividas": [(S_hook("A BÍBLIA E AS", "DÍVIDAS", "night"), 0), (S_bills(), 1), (S_verse("QUEM TOMA EMPRESTADO", "É ESCRAVO", "PROVÉRBIOS 22:7", "night"), 2),
                (S_verse("A NINGUÉM", "FIQUEIS DEVENDO", "ROMANOS 13:8"), 3), (S_burden(), 4), (S_words("1. NÃO GASTAR", "MAIS DO QUE ENTRA", "dusk", "light"), 7),
                (S_words("2. PAGAR", "O QUE DEVE", "dusk", "light"), 8), (S_words("3. CONFIAR", "EM DEUS", "dawn", "sunrise"), 9), (S_kneel("moon"), 10), (S_sunrise(), 11), (S_cta(), 12)],
    "sogra": [(S_hook("SOGRA PODE", "MANDAR?", "dusk"), 0), (S_storm(), 1), (S_verse("DEIXARÁ PAI E MÃE", "E SE UNIRÁ", "GÊNESIS 2:24", "dusk"), 2), (S_door(), 3),
              (S_family(4, "dusk"), 4), (S_family(2, "dawn", False), 5), (S_house_angels(), 6), (S_words("HONRAR", "SIM", "dawn", "light"), 8), (S_words("GOVERNAR", "NÃO", "night", "light"), 9),
              (S_words("UM SÓ", "TIME", "dawn", "sunrise"), 10), (S_cta(), 12)],
    "namoro": [(S_hook("NAMORAR SEM", "FÉ PODE?", "dusk"), 0), (S_kneel("dusk"), 1), (S_verse("NÃO VOS PRENDAIS", "A JUGO DESIGUAL", "2 CORÍNTIOS 6:14", "dusk"), 2),
               (S_burden(), 3), (S_storm(False), 4), (S_presence(), 5), (S_family(2, "dusk", False), 6), (S_candle(), 7), (S_sunrise(), 8), (S_cta(), 9)],
    "anjo": [(S_hook("ANJO DA", "GUARDA EXISTE?", "night"), 0), (S_light_on(), 1), (S_verse("MANDARÁ OS", "SEUS ANJOS", "SALMO 91:11", "night"), 2), (S_house_angels(), 3),
             (S_parent_child(), 4), (S_shelter(), 6), (S_words("SÓ DEUS É", "ADORADO", "dawn", "light"), 7), (S_kneel("moon"), 8), (S_door(), 9), (S_cta(), 10)],
    "sinal_cruz": [(S_hook("POR QUE O", "SINAL DA CRUZ?", "dusk"), 0), (S_words("NÃO É", "SUPERSTIÇÃO", "night", "light"), 1), (S_kneel("dusk"), 2),
                   (S_verse("EM NOME DO PAI,", "DO FILHO E DO ESPÍRITO", "MATEUS 28:19"), 3), (S_candle(), 4), (S_presence(), 5), (S_words("EU PERTENÇO", "A DEUS", "dawn", "sunrise"), 7),
                   (S_kneel("moon", False), 8), (S_cta(), 9)],
    "jesus_bravo": [(S_hook("JESUS FICOU", "BRAVO?", "night"), 0), (S_storm(), 1), (S_words("O TEMPLO", "VIROU COMÉRCIO", "night", "light"), 2), (S_storm(False), 3),
                    (S_presence(), 4), (S_words("PAI,", "PERDOA-LHES", "dawn", "light"), 6), (S_light_on(), 7), (S_words("DEUS OU", "O SEU EGO?", "dusk", "light"), 9), (S_cta(), 10)],
    "vinho": [(S_hook("CRISTÃO", "PODE BEBER?", "dusk"), 0), (S_words("A RESPOSTA", "SURPREENDE", "night", "light"), 1), (S_family(4, "dusk"), 2),
              (S_verse("O VINHO ALEGRA", "O CORAÇÃO", "SALMO 104:15", "dusk"), 3), (S_storm(), 5), (S_verse("NÃO VOS", "EMBRIAGUEIS", "EFÉSIOS 5:18", "night"), 6),
              (S_burden(), 7), (S_kneel("moon"), 9), (S_cta(), 10)],
    "esposa": [(S_hook("O QUE DEUS PEDE", "À ESPOSA?", "dawn"), 0), (S_words("NÃO É", "SER CALADA", "dusk", "light"), 1), (S_verse("A MULHER", "VIRTUOSA", "PROVÉRBIOS 31", "dawn"), 2),
               (S_family(2, "dawn", False), 3), (S_house_angels(), 4), (S_words("1.", "CONFIÁVEL", "dawn", "light"), 7), (S_words("2.", "FORTE", "dawn", "light"), 8),
               (S_words("3. TEME", "A DEUS", "dawn", "sunrise"), 9), (S_cta(), 11)],
    "pets_ceu": [(S_hook("ANIMAIS VÃO", "PRO CÉU?", "dawn"), 0), (S_bedroom(), 1), (S_words("A BÍBLIA", "DÁ PISTAS", "dusk", "light"), 2),
                 (S_verse("A CRIAÇÃO SERÁ", "LIBERTADA", "ROMANOS 8:21", "dawn"), 3), (S_verse("O LOBO MORARÁ", "COM O CORDEIRO", "ISAÍAS 11:6", "dawn"), 4),
                 (S_sunrise(), 5), (S_words("ESCREVE O", "NOME DO SEU PET", "dawn", "sunrise"), 6), (S_cta(), 7)],
    "cremado": [(S_hook("PODE SER", "CREMADO?", "night"), 0), (S_words("NÃO É", "PECADO", "dusk", "light"), 1), (S_kneel("dusk"), 2),
                (S_words("A REGRA QUE", "NINGUÉM CONHECE", "night", "light"), 3), (S_storm(), 4), (S_candle(), 5),
                (S_verse("O CORPO É", "TEMPLO", "1 CORÍNTIOS 6:19"), 6), (S_cta(), 7)],
    "purgatorio": [(S_hook("O PURGATÓRIO", "EXISTE?", "night"), 0), (S_storm(), 1), (S_words("MAS", "OLHA ISSO", "night", "light"), 2),
                   (S_verse("SACRIFÍCIO", "PELOS MORTOS", "2 MACABEUS 12:46", "night"), 3), (S_verse("SALVOS COMO", "PELO FOGO", "1 CORÍNTIOS 3:15", "dusk"), 4),
                   (S_words("NÃO É UM", "2º INFERNO", "dusk", "light"), 5), (S_presence(), 6), (S_candle(), 7), (S_cta(), 8)],
    "padre_casa": [(S_hook("POR QUE O PADRE", "NÃO CASA?", "dusk"), 0), (S_words("NÃO É", "DOGMA", "dusk", "light"), 1),
                   (S_verse("A SOGRA", "DE PEDRO", "MATEUS 8:14", "dusk"), 2), (S_kneel("moon"), 3), (S_family(2, "dawn", False), 4),
                   (S_words("TODO DA", "IGREJA", "dawn", "sunrise"), 5), (S_cta(), 6)],
    "terco": [(S_hook("O TERÇO É", "REPETIÇÃO VÃ?", "night"), 0), (S_verse("NÃO USEIS DE", "VÃS REPETIÇÕES", "MATEUS 6:7", "night"), 1),
              (S_words("PALAVRAS", "SEM CORAÇÃO", "dusk", "light"), 2), (S_verse("SANTO, SANTO,", "SANTO", "APOCALIPSE 4:8"), 3),
              (S_verse("O SEU AMOR É", "PARA SEMPRE", "SALMO 136", "dawn"), 4), (S_kneel("moon"), 5), (S_candle(), 6),
              (S_words("REPETIR COM AMOR", "NÃO É VÃO", "dawn", "sunrise"), 7), (S_cta(), 8)],
    "imagens": [(S_hook("CATÓLICO ADORA", "IMAGEM?", "night"), 0), (S_storm(), 1), (S_verse("NÃO FARÁS", "ÍDOLOS", "ÊXODO 20:4", "night"), 2),
                (S_verse("DOIS QUERUBINS", "DE OURO", "ÊXODO 25:18", "dusk"), 3), (S_verse("A SERPENTE", "DE BRONZE", "NÚMEROS 21:8", "dusk"), 4),
                (S_presence(), 5), (S_words("ADORAÇÃO", "SÓ A DEUS", "dawn", "light"), 6), (S_candle(), 7), (S_cta(), 8)],
    "irmaos_jesus": [(S_hook("JESUS TINHA", "IRMÃOS?", "dusk"), 0), (S_storm(), 1), (S_verse("TIAGO", "E JOSÉ", "MARCOS 6:3", "dusk"), 2),
                     (S_verse("OUTRA", "MARIA", "MATEUS 27:56", "night"), 3), (S_family(4, "dusk"), 4), (S_parent_child(), 5),
                     (S_words("NÃO FARIA", "SENTIDO", "dawn", "sunrise"), 6), (S_cta(), 7)],
    "missa": [(S_hook("FALTAR À MISSA", "É PECADO?", "dawn"), 0), (S_words("SIM,", "E É GRAVE", "night", "light"), 1),
              (S_verse("GUARDAR DOMINGOS", "E FESTAS", "3º MANDAMENTO", "dawn"), 2), (S_words("CATECISMO", "Nº 2181", "dusk", "light"), 3),
              (S_parent_child(), 4), (S_presence(), 5), (S_words("ELE QUER", "ENCONTRO", "dawn", "light"), 6), (S_sunrise(), 7), (S_cta(), 8)],
    "mulher_caim": [(S_hook("COM QUEM", "CAIM CASOU?", "dusk"), 0), (S_storm(), 1), (S_verse("FILHOS", "E FILHAS", "GÊNESIS 5:4", "dusk"), 2),
                    (S_family(4, "dusk"), 3), (S_family(2, "dawn", False), 4), (S_words("SÓ DEPOIS,", "COM MOISÉS", "dusk", "light"), 5),
                    (S_words("A BÍBLIA NÃO", "ESCONDE NADA", "dawn", "light"), 6), (S_words("A GENTE É QUE", "LÊ POUCO", "dawn", "sunrise"), 7), (S_cta(), 8)],
    "comungar": [(S_hook("COMUNGAR", "EM PECADO?", "night"), 0), (S_storm(), 1), (S_verse("COME E BEBE", "A CONDENAÇÃO", "1 CORÍNTIOS 11:29", "night"), 2),
                 (S_kneel("moon"), 3), (S_words("NÃO É", "CASTIGO", "dusk", "light"), 4), (S_words("É", "CUIDADO", "dawn", "light"), 5),
                 (S_candle(), 6), (S_words("RECEBER", "UM REI", "dawn", "sunrise"), 7), (S_cta(), 8)],
    "natal_25": [(S_hook("JESUS NASCEU", "EM 25/12?", "night"), 0), (S_words("A BÍBLIA NÃO", "DIZ O DIA", "night", "light"), 1), (S_candle(), 2),
                 (S_words("ROMA,", "ANO 336", "dusk", "light"), 3), (S_sunrise(), 4), (S_words("9 MESES DEPOIS", "DE 25 DE MARÇO", "dawn", "light"), 5),
                 (S_presence(), 6), (S_parent_child(), 7), (S_cta("moon"), 8)],
    "papai_noel": [(S_hook("PAPAI NOEL", "É DE DEUS?", "night"), 0), (S_words("A HISTÓRIA", "VERDADEIRA", "night", "light"), 1),
                   (S_words("SÃO NICOLAU,", "BISPO", "dusk", "light"), 2), (S_door(), 3), (S_house_angels(), 4), (S_family(4, "dusk"), 5),
                   (S_words("UM SANTO QUE", "AMAVA OS POBRES", "dawn", "sunrise"), 6), (S_cta(), 7)],
    "reis_magos": [(S_hook("ERAM TRÊS", "REIS?", "night"), 0), (S_words("NEM TRÊS,", "NEM REIS", "night", "light"), 1),
                   (S_verse("MAGOS VINDOS", "DO ORIENTE", "MATEUS 2:1", "night"), 2), (S_storm(False), 3),
                   (S_words("OURO, INCENSO", "E MIRRA", "dusk", "light"), 4), (S_presence(), 5), (S_words("GASPAR, MELCHIOR", "E BALTASAR", "dawn", "light"), 6), (S_cta(), 7)],
    "biblia_livros": [(S_hook("BÍBLIA CATÓLICA", "TEM MAIS LIVROS?", "dusk"), 0), (S_words("73", "CONTRA 66", "dusk", "light"), 1),
                      (S_words("7 LIVROS", "A MAIS", "night", "light"), 2), (S_candle(), 3), (S_storm(), 4),
                      (S_words("NINGUÉM", "ACRESCENTOU", "dawn", "sunrise"), 5), (S_cta(), 6)],
    "confissao": [(S_hook("CONFESSAR", "COM O PADRE?", "night"), 0), (S_words("A BÍBLIA", "RESPONDE", "night", "light"), 1),
                  (S_verse("A QUEM PERDOARDES", "SERÃO PERDOADOS", "JOÃO 20:23", "dusk"), 2), (S_presence(), 3),
                  (S_verse("CONFESSAI", "UNS AOS OUTROS", "TIAGO 5:16", "dusk"), 4), (S_kneel("moon"), 5), (S_candle(), 6), (S_sunrise(), 7), (S_cta(), 8)],
    "horoscopo": [(S_hook("HORÓSCOPO", "É PECADO?", "night"), 0), (S_words("SÓ UMA", "BRINCADEIRA?", "night", "light"), 1),
                  (S_verse("NÃO CONSULTEIS", "OS ASTROS", "DEUTERONÔMIO 18", "night"), 2), (S_storm(), 3), (S_words("CATECISMO", "Nº 2116", "dusk", "light"), 4),
                  (S_words("NÃO ESTÁ NAS", "ESTRELAS", "night", "light"), 5), (S_presence(), 6), (S_cta(), 7)],
    "pecado_espirito": [(S_hook("O PECADO SEM", "PERDÃO", "night"), 0), (S_verse("NÃO SERÁ", "PERDOADO", "MATEUS 12:31", "night"), 1),
                        (S_burden(), 2), (S_words("O QUE A IGREJA", "ENSINA", "dusk", "light"), 3), (S_words("CATECISMO", "Nº 1864", "dusk", "light"), 4),
                        (S_presence(), 5), (S_door(), 6), (S_sunrise(), 7), (S_cta(), 8)],
    "maria_morreu": [(S_hook("MARIA", "MORREU?", "dawn"), 0), (S_kneel("dusk"), 1), (S_words("DOGMA DA", "ASSUNÇÃO", "dawn", "light"), 2),
                     (S_candle(), 3), (S_words("A", "DORMIÇÃO", "dusk", "light"), 4), (S_sunrise(), 5), (S_cta(), 6)],
}
SCENES = _R[ORACAO]
