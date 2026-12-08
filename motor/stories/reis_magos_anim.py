# Piloto do estilo "Biblia Animada" (2D com personagens). Mesmo audio do reis_magos.
import json as _json
TEXT = _json.load(open(f"{BASE}/stories/lote3.json"))["reis_magos"]
DISP = []
TIGHT = True
PUNCH = True
MUSIC = {"style": "piano"}
exec(open(f"{BASE}/stories/anim.py").read())

T1, T2, SERIE = "ERAM TRÊS", "REIS?", "A Bíblia responde"

def story_sfx(S, fx):
    a, D = S(0); fx["chime"](a + 0.05, 0.35)

def night_desert(ctx, t, star=(760, 560)):
    sky2(ctx, "noite"); night_stars(ctx, t)
    if star: big_star(ctx, star[0], star[1], 40, t)
    dunes(ctx, 1420, "#3a2a3c")

def finish(ctx, t, emb=True):
    if emb: embers(ctx, t, 18, col=(1, 0.9, 0.65), a=0.45)
    vig2(ctx, 0.55); grain(ctx, t)

def sc_open(ctx, t, D):           # 0: tres magos sob a estrela
    night_desert(ctx, t)
    for i, (who, x) in enumerate((("gaspar", 250), ("melchior", 540), ("baltasar", 830))):
        figure(ctx, x, 1640 + (i == 1) * 20, 640 + (i == 1) * 60, who, "pe", "fe", t + i, look=0.5)
    finish(ctx, t)

def sc_scholar(ctx, t, D):        # 1: "a Biblia nao diz"
    sky2(ctx, "ouro", sun=(540, 1100), sun_r=300, sun_col="#ffd98a"); dunes(ctx, 1380, "#9c6a30")
    figure(ctx, 540, 1690, 1000, "velho", "aponta", "neutro", t, talk=1.0, look=0.4)
    finish(ctx, t)

def sc_star(ctx, t, D):           # 2: magos do oriente, estudiosos das estrelas
    night_desert(ctx, t, star=(820, 470))
    for i, (who, x, y, sc, col) in enumerate((("baltasar", 240, 1500, 250, "#3a2216"), ("gaspar", 820, 1530, 270, "#2e1a12"), ("melchior", 520, 1700, 330, "#20120c"))):
        xx = x + 50 * clamp(t / max(D, 0.1))
        camel(ctx, xx, y, sc, col=col, t=t + i)
        figure(ctx, xx - sc * 0.05, y - sc * 0.86, sc * 1.25, who, "pe", "fe", t + i, look=0.6, shadow=False)
    finish(ctx, t)

def sc_how_many(ctx, t, D):       # 3: nao eram reis, nao diz quantos
    sky2(ctx, "sangue", sun=(540, 1180), sun_r=250); dunes(ctx, 1400, "#4a2018")
    xs = (130, 320, 540, 760, 950)
    for i, x in enumerate(xs):
        k = P(t, 0.15 * i, 0.35)
        figure(ctx, x, 1660, 520 if i != 2 else 620, "melchior" if i == 2 else "escravo", "pe", "medo" if i == 2 else "neutro", t + i, a=k,
               pal=None if i == 2 else dict(PALS["escravo"], robe="#3a1c16", robe2="#2a120e", skin="#2a140e", hair="#120806", beard="#120806", head_col="#2a120e"))
        if i != 2: qmark(ctx, x - 10, 1040 - 20 * math.sin(t * 3 + i), 120, k)
    finish(ctx, t)

def sc_gifts(ctx, t, D):          # 4: ouro, incenso e mirra
    sky2(ctx, "ouro"); ctx.rectangle(0, 1450, W, 500); _fill(ctx, "#4a2c16")
    for i, (x, kind) in enumerate(((220, "ouro"), (540, "incenso"), (860, "mirra"))):
        k = max(P(t, 0.4 * i, 0.4), 0.01); ctx.save(); ctx.translate(x, 1520); ctx.scale(k, k); chest(ctx, 0, 0, 150, t, kind); ctx.restore()
    finish(ctx, t)
sc_gifts.labels = [(220, 1230, "OURO", 0.0), (540, 1230, "INCENSO", 0.4), (860, 1230, "MIRRA", 0.8)]

def sc_manger(ctx, t, D):         # 5: rei, Deus, morrer por nos
    sky2(ctx, "noite"); night_stars(ctx, t); big_star(ctx, 540, 420, 36, t)
    beam(ctx, 540, 420, 1600, 60, 700, t, a=0.3)
    k = P(t, D * 0.62, 0.8)
    if k > 0: cross_sil(ctx, 540, 1250, 520, a=0.55 * k, col="#f2dcae")
    ctx.rectangle(0, 1560, W, 400); _fill(ctx, "#2c1c22")
    figure(ctx, 290, 1700, 760, "maria", "ajoelha_ora", "feliz", t)
    manger(ctx, 700, 1640, 230, t)
    finish(ctx, t)

def sc_names(ctx, t, D):          # 6: Gaspar, Melchior, Baltasar - tradicao
    sky2(ctx, "egito", sun=(540, 1250), sun_r=330); dunes(ctx, 1420, "#7a3a1e")
    for i, (who, x) in enumerate((("gaspar", 200), ("melchior", 540), ("baltasar", 880))):
        figure(ctx, x, 1660, 620, who, "pe", "feliz", t + i, look=0.3, a=P(t, 0.3 * i, 0.3))
    finish(ctx, t)
sc_names.labels = [(200, 920, "GASPAR", 0.0), (540, 920, "MELCHIOR", 0.6), (880, 920, "BALTASAR", 1.2)]

def sc_cta(ctx, t, D):            # 7-8: compartilha
    night_desert(ctx, t, star=(540, 600))
    for i, (who, x) in enumerate((("baltasar", 260), ("melchior", 540), ("gaspar", 820))):
        figure(ctx, x, 1650, 600, who, "ajoelha_ora", "fe", t + i)
    finish(ctx, t)

SCENES = [(sc_open, 0), (sc_scholar, 1), (sc_star, 2), (sc_how_many, 3), (sc_gifts, 4), (sc_manger, 5), (sc_names, 6), (sc_cta, 7)]

# ---------------- textos: titulo fixo no topo + legenda + rotulos por cena
def draw_header(img):
    pass

_TL = {}
def _starts():
    if "s" not in _TL:
        st, vd, starts, ends = timeline(); _TL["s"] = starts
    return _TL["s"]

def draw_caption(img, chunks, T):
    title_block(img, T1, T2, SERIE, t=T)
    ss = _starts(); k = max(i for i, s in enumerate(ss) if s <= T + 1e-6)
    for (x, y, txt, at) in getattr(SCENES[k][0], "labels", []):
        label(img, x, y, txt, T - ss[k] - at, 64, GOLD)
    anim_caption(img, chunks, T)
