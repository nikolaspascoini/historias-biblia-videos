# Videos programados refeitos no estilo novo. Stub: ANIM_ID = "<id>"; exec(anim_serie.py)
import json as _json
TEXT = _json.load(open(f"{BASE}/stories/lote3.json"))[ANIM_ID]
DISP = []
TIGHT = True
PUNCH = True
MUSIC = {"style": "piano"}
exec(open(f"{BASE}/stories/anim.py").read())
exec(open(f"{BASE}/stories/anim_tpl.py").read())

def story_sfx(S, fx):
    a, D = S(0); fx["chime"](a + 0.05, 0.35)

OR, BR = "Oração de hoje", "A Bíblia responde"
CFG = {
 "padre_casa": ("POR QUE O PADRE", "NÃO CASA?", BR, [(T_padre(None), 0), (T_multidao("padre", "cidade"), 1), (T_casal("paz", "verde"), 2),
                (T_jesus("deserto", "pe"), 3), (T_igreja(), 4), (T_padre(None, bg="aurora"), 5)]),
 "terco": ("O TERÇO É", "REPETIÇÃO VÃ?", BR, [(T_ora("mulher", "noite"), 0), (T_verso("MATEUS 6"), 1), (T_jesus("ouro"), 2),
                (T_criancas(), 3), (T_verso("SALMO 136", "velho", "aurora"), 4), (T_jesus("noite", "ajoelha_ora", 0.4), 5), (T_maria(), 6), (T_coracao("mulher"), 7)]),
 "imagens": ("CATÓLICO ADORA", "IMAGEM?", BR, [(T_multidao("fiel", "egito"), 0), (T_verso("ÊXODO 20", "velho", "egito"), 2), (T_big("ÊXODO 25", "velho", "ouro", "2 QUERUBINS DE OURO"), 3),
                (T_big("NÚMEROS 21", "velho", "deserto", "SERPENTE DE BRONZE"), 4), (T_coracao(), 5), (T_cruz("fiel", "aurora"), 6), (T_familia("interior", house=False), 7)]),
 "irmaos_jesus": ("JESUS TINHA", "IRMÃOS?", BR, [(T_jesus("cidade", "pe", 0.0), 0), (T_multidao("maria", "cidade"), 1), (T_verso("MARCOS 6"), 2),
                (T_cruz("mulher", "deserto"), 3), (T_big("IRMÃO = PRIMO", "paulo", "ouro"), 4), (T_cruz("maria", "sangue"), 5), (T_maria(bg="aurora"), 6)]),
 "missa": ("FALTAR À MISSA", "É PECADO?", BR, [(T_igreja("aurora"), 0), (T_padre(None, bg="cidade"), 1), (T_verso("3º MANDAMENTO", "velho", "egito"), 2),
                (T_big("Nº 2181", "padre", "interior", "CATECISMO"), 3), (T_cama("crianca"), 4), (T_jesus("ouro"), 5), (T_eucaristia(), 7)]),
 "mulher_caim": ("COM QUEM", "CAIM CASOU?", BR, [(T_hook("adao", "verde"), 0), (T_multidao("fiel", "verde"), 1), (T_verso("GÊNESIS 5:4", "velho", "verde"), 2),
                (T_adao(), 3), (T_casal("paz", "verde"), 4), (T_verso("LEI DE MOISÉS", "velho", "egito"), 5), (T_livros(5, 0, "interior"), 6)]),
 "comungar": ("COMUNGAR", "EM PECADO?", BR, [(T_eucaristia(), 0), (T_multidao("fiel", "interior"), 1), (T_verso("1 CORÍNTIOS 11"), 2), (T_padre("fiel"), 3),
                (T_jesus("aurora", "bracos", 0.4), 4), (T_eucaristia("aurora"), 6), (T_casa_noite(), 7)]),
 "manha": ("ANTES DO", "CELULAR", OR, [(T_sol("fiel", "pe"), 0), (T_ora("fiel", "aurora"), 1), (T_sol(), 2), (T_portas(), 5), (T_trabalho(), 6),
                (T_jesus("aurora", "bracos", 0.5, "fiel", "fe"), 8), (T_verso("SALMO 118:24", "velho", "aurora"), 10), (T_sol("mulher"), 11), (T_ora("mulher", "aurora", False), 12)]),
 "deus_fala": ("PARE UM", "MINUTO", OR, [(T_hook("fiel", "noite", "pe", "neutro", False), 0), (T_triste(), 2), (T_fardo(), 3), (T_triste("mulher", "noite"), 4),
                (T_jesus("ouro", "bracos", 0.0), 5), (T_verso("MATEUS 11:28", "velho", "ouro"), 6), (T_jesus("tempest", "bracos", 0.5, "fiel"), 7),
                (T_cruz("fiel", "deserto"), 9), (T_ora("fiel", "lua"), 11), (T_sol(), 13)]),
 "dormir": ("ORAÇÃO", "PARA DORMIR", OR, [(T_casa_noite(), 0), (T_ora("fiel", "lua"), 1), (T_contas("fiel"), 4), (T_verso("SALMO 4:8", "velho", "lua"), 6),
                (T_familia("noite"), 7), (T_casa_noite(True), 10), (T_sol(), 11), (T_ora("mulher", "lua"), 12)]),
 "familia": ("PELA SUA", "FAMÍLIA", OR, [(T_familia(), 0), (T_ora("fiel", "lua"), 1), (T_casa_noite(), 2), (T_criancas(), 5), (T_casal("briga", "interior"), 6),
                (T_casal("paz"), 7), (T_cama("fiel"), 9), (T_verso("JOSUÉ 24:15", "velho", "aurora"), 11), (T_familia("aurora", "fe"), 12)]),
 "ansiedade": ("RESPIRA", "FUNDO", OR, [(T_triste("fiel", "tempest"), 0), (T_multidao("fiel", "tempest", True), 1), (T_verso("FILIPENSES 4:6", "paulo", "noite"), 3),
                (T_jesus("tempest", "bracos", 0.4, "fiel"), 5), (T_contas("fiel", 0.4), 6), (T_cama("mulher", False), 8), (T_familia("ouro"), 9),
                (T_ora("fiel", "lua"), 10), (T_sol(), 13)]),
 "salmo91": ("SALMO 91", "PROTEÇÃO", OR, [(T_big("SALMO 91", "velho", "noite"), 0), (T_ora("fiel", "lua"), 1), (T_jesus("noite", "bracos", 0.3), 2),
                (T_verso("MEU REFÚGIO", "velho", "egito"), 3), (T_anjo("fiel", "noite"), 5), (T_mar(True), 6), (T_casa_noite(True), 8)]),
 "trabalho": ("ORAÇÃO PELO", "TRABALHO", OR, [(T_trabalho(), 0), (T_contas("fiel", 0.5), 2), (T_familia("interior", "triste", False), 3), (T_portas(), 6),
                (T_trabalho("fiel2"), 8), (T_verso("FILIPENSES 4:19", "paulo"), 9), (T_ora("fiel", "aurora"), 10)]),
 "filhos": ("PELOS SEUS", "FILHOS", OR, [(T_familia(), 0), (T_ora("mulher", "lua"), 1), (T_criancas(), 2), (T_multidao("crianca", "cidade", False), 4),
                (T_anjo("crianca2", "noite"), 6), (T_verso("PROVÉRBIOS 22:6", "velho", "aurora"), 9), (T_ora("fiel", "aurora"), 10)]),
 "conversa": ("UMA CONVERSA", "COM DEUS", OR, [(T_triste("fiel", "noite", "pe"), 0), (T_triste("fiel", "tempest"), 1), (T_jesus("noite", "bracos", 0.8), 3),
                (T_triste("fiel", "noite", "ajoelha_ora"), 6), (T_jesus("noite", "pe", 0.8, "fiel", "fe"), 7), (T_jesus("ouro", "bracos", 0.8), 12),
                (T_verso("HEBREUS 13:5", "velho", "aurora"), 14), (T_mar(True), 15)]),
 "saude": ("ORAÇÃO", "PELA SAÚDE", OR, [(T_cama("fiel"), 0), (T_jesus("ouro", "bracos", 0.3), 1), (T_cama("mulher", False), 2), (T_familia("interior", "fe", False), 5),
                (T_jesus("interior", "bracos", 0.4, "fiel", "triste"), 6), (T_verso("ISAÍAS 53:5", "velho", "deserto"), 8), (T_ora("mulher", "aurora"), 9)]),
 "gratidao": ("OBRIGADO,", "SENHOR", OR, [(T_sol(), 0), (T_ora("fiel", "aurora", False), 1), (T_sol("mulher"), 2), (T_portas(), 4), (T_familia(), 5),
                (T_mar(True), 6), (T_coracao("fiel", "ouro"), 7), (T_verso("1 TESS. 5:18", "paulo", "aurora"), 8), (T_sol("fiel", "ora"), 9)]),
 "medo": ("NÃO TENHA", "MEDO", OR, [(T_triste("fiel", "tempest"), 0), (T_multidao("fiel", "noite", False), 2), (T_jesus("noite", "bracos", 0.3, "fiel"), 3),
                (T_mar(True), 4), (T_ora("fiel", "lua"), 5), (T_verso("ISAÍAS 41:10", "velho", "aurora"), 7), (T_sol(), 8)]),
 "provisao": ("AS CONTAS", "APERTARAM?", OR, [(T_contas("fiel", 0.5), 0), (T_contas("mulher"), 1), (T_ora("fiel", "lua"), 3), (T_portas(), 4),
                (T_bispo("pobre"), 5), (T_verso("SALMO 23:1", "velho", "verde"), 7), (T_sol(), 8)]),
 "casamento": ("PELO SEU", "CASAMENTO", OR, [(T_casal("paz", "aurora"), 0), (T_ora("fiel", "lua"), 1), (T_casal("briga", "interior"), 2), (T_casal("longe", "noite"), 3),
                (T_casal("paz", "ouro"), 4), (T_cruz("mulher", "deserto"), 6), (T_mulher("mulher2", "aurora", "ora"), 7), (T_verso("1 CORÍNTIOS 13:7", "paulo", "ouro"), 8), (T_casal("paz", "aurora"), 9)]),
 "bencao": ("RECEBA ESSA", "BÊNÇÃO", OR, [(T_jesus("aurora", "bracos", 0.6), 0), (T_sol("mulher"), 1), (T_familia("ouro"), 2)]),
 "natal_25": ("JESUS NASCEU", "EM 25/12?", BR, [(T_presepio(), 0), (T_livros(4, 0, "interior"), 1), (T_big("ANO 336", "padre", "cidade", "ROMA"), 3),
                (T_estrelas("sombra"), 4), (T_big("25 DE MARÇO", "velho", "aurora", "+ 9 MESES"), 5), (T_maria(), 6), (T_presepio(), 7)]),
 "tatuagem": ("TATUAGEM", "É PECADO?", BR, [(T_hook("fiel2", "deserto", "aponta", "neutro"), 0), (T_multidao("fiel2", "cidade"), 1), (T_verso("LEVÍTICO 19:28", "velho", "egito"), 3),
                (T_multidao("velho", "egito", False), 4), (T_verso("1 CORÍNTIOS 6:19", "paulo"), 5), (T_hook("fiel2", "noite", "pe", "neutro"), 6), (T_coracao("fiel2"), 8), (T_sol("fiel2", "aponta"), 11)]),
 "brigado": ("DORMIR", "BRIGADO?", BR, [(T_casal("briga", "noite"), 0), (T_verso("EFÉSIOS 4:26", "paulo", "deserto"), 2), (T_casal("longe", "noite"), 3),
                (T_big("1", "paulo", "ouro", "VERDADE COM AMOR"), 8), (T_big("2", "paulo", "ouro", "PERDOAR"), 9), (T_big("3", "paulo", "ouro", "PROCURAR A PAZ"), 10),
                (T_casal("briga", "interior"), 11), (T_casal("paz", "lua"), 12)]),
 "sogra": ("SOGRA PODE", "MANDAR?", BR, [(T_hook("mulher", "cidade", "aponta", "bravo"), 0), (T_verso("GÊNESIS 2:24", "velho", "verde"), 2), (T_familia("ouro", "feliz", False), 3),
                (T_casal("paz", "aurora"), 5), (T_casal("briga", "interior"), 6), (T_big("HONRAR", "paulo", "ouro", "SIM"), 8), (T_casal("paz", "ouro"), 10)]),
 "papai_noel": ("PAPAI NOEL", "É DE DEUS?", BR, [(T_hook("bispo", "noite", "pe", "feliz"), 0), (T_bispo("pobre"), 2), (T_bispo("janela"), 4),
                (T_big("SÃO NICOLAU", "bispo", "noite", "SANTA CLAUS"), 5), (T_bispo("pobre"), 6)]),
 "dividas": ("A BÍBLIA E AS", "DÍVIDAS", BR, [(T_contas("fiel", 0.4), 0), (T_verso("PROVÉRBIOS 22:7", "velho", "egito"), 2), (T_verso("ROMANOS 13:8", "paulo"), 3),
                (T_triste("fiel", "noite", "maos_rosto"), 4), (T_big("1", "paulo", "ouro", "NÃO GASTAR DEMAIS"), 7), (T_big("2", "paulo", "ouro", "PAGAR O QUE DEVE"), 8),
                (T_big("3", "paulo", "ouro", "CONFIAR EM DEUS"), 9), (T_ora("fiel", "aurora"), 10)]),
 "namoro": ("NAMORAR SEM", "FÉ PODE?", BR, [(T_casal("longe", "aurora"), 0), (T_verso("2 CORÍNTIOS 6:14", "paulo"), 2), (T_jugo(), 3), (T_casal("paz", "verde"), 5),
                (T_casal("longe", "noite"), 6), (T_ora("mulher", "lua"), 7), (T_casal("paz", "aurora"), 8)]),
 "jesus_bravo": ("JESUS FICOU", "BRAVO?", BR, [(T_jesus("cidade", "pe", 0.0), 0), (T_templo(), 2), (T_cruz(None, "sangue"), 5), (T_jesus("deserto", "bracos", 0.8), 7),
                (T_casal("briga", "interior"), 8), (T_ora("fiel", "lua"), 9)]),
 "vinho": ("CRISTÃO", "PODE BEBER?", BR, [(T_hook("fiel", "cidade", "pe", "neutro"), 0), (T_cana(), 2), (T_verso("SALMO 104:15", "velho", "ouro"), 3),
                (T_verso("EFÉSIOS 5:18", "paulo", "deserto"), 6), (T_copo(), 7), (T_jesus("interior", "bracos", 0.4, "fiel"), 9)]),
 "esposa": ("O QUE DEUS PEDE", "À ESPOSA?", BR, [(T_mulher("mulher", "aurora"), 0), (T_verso("PROVÉRBIOS 31", "velho", "ouro"), 2), (T_casal("paz", "ouro"), 3),
                (T_mulher("mulher2", "cidade", "segura"), 4), (T_big("1", "paulo", "ouro", "CONFIÁVEL"), 7), (T_big("2", "paulo", "ouro", "FORTE"), 8), (T_big("3", "paulo", "ouro", "TEME A DEUS"), 9), (T_mulher("mulher", "aurora", "ora"), 10)]),
 "anjo": ("ANJO DA", "GUARDA EXISTE?", BR, [(T_anjo("fiel", "noite"), 0), (T_verso("SALMO 91:11", "velho", "noite"), 2), (T_verso("MATEUS 18:10", "velho", "aurora"), 3),
                (T_criancas(), 4), (T_anjo("crianca2", "verde"), 6), (T_jesus("ouro", "bracos", 0.3), 7), (T_ora("fiel", "lua"), 8), (T_anjo("mulher", "aurora"), 9)]),
 "sinal_cruz": ("POR QUE O", "SINAL DA CRUZ?", BR, [(T_sinal_cruz(), 0), (T_multidao("fiel", "cidade"), 1), (T_sinal_cruz("mulher"), 2), (T_verso("MATEUS 28:19", "velho"), 3),
                (T_cruz("fiel", "deserto"), 4), (T_verso("GÁLATAS 6:14", "paulo", "ouro"), 6), (T_sinal_cruz("fiel2"), 7)]),
 "biblia_livros": ("BÍBLIA CATÓLICA", "TEM MAIS LIVROS?", BR, [(T_livros(6, 0, "interior", "73 × 66"), 0), (T_livros(7, 7, "ouro", "+7 LIVROS"), 2),
                (T_verso("SÉCULO IV", "paulo", "egito"), 3), (T_big("1534", "padre", "cidade", "LUTERO"), 4), (T_livros(7, 7, "aurora"), 5)]),
 "confissao": ("CONFESSAR", "COM O PADRE?", BR, [(T_padre("fiel"), 0), (T_multidao("fiel", "interior"), 1), (T_verso("JOÃO 20:23", "velho", "ouro"), 2),
                (T_jesus("aurora", "bracos", 0.8), 3), (T_verso("TIAGO 5:16", "paulo", "deserto"), 4), (T_cruz("fiel", "aurora"), 5), (T_padre("mulher"), 6), (T_sol(), 7)]),
 "horoscopo": ("HORÓSCOPO", "É PECADO?", BR, [(T_estrelas(), 0), (T_multidao("fiel", "noite"), 1), (T_verso("DEUTERONÔMIO 18", "velho", "noite"), 2),
                (T_verso("ISAÍAS 47", "velho", "sangue"), 3), (T_big("Nº 2116", "padre", "interior", "CATECISMO"), 4), (T_estrelas("mulher"), 5), (T_jesus("noite", "bracos", 0.3), 6)]),
 "pecado_espirito": ("O PECADO SEM", "PERDÃO", BR, [(T_triste("fiel", "sangue", "maos_rosto"), 0), (T_verso("MATEUS 12:31", "velho", "sangue"), 1), (T_multidao("fiel", "noite", False), 2),
                (T_big("Nº 1864", "padre", "interior", "CATECISMO"), 4), (T_jesus("aurora", "bracos", 0.3), 5), (T_portas(), 6), (T_jesus("ouro", "bracos", 0.5, "fiel", "fe"), 7)]),
 "maria_morreu": ("MARIA", "MORREU?", BR, [(T_maria(), 0), (T_maria(True), 2), (T_big("1950", "padre", "cidade", "DOGMA DA ASSUNÇÃO"), 2), (T_maria(bg="aurora"), 3),
                (T_maria(True, "aurora"), 4), (T_presepio(), 5)]),
}

T1, T2, SERIE, _sc = CFG[ANIM_ID]
_sc = sorted({i: f for f, i in _sc}.items())   # um por frase, ordem crescente
SENTS0 = __import__("re").split(r'(?<=[.?!])\s+', TEXT)
_cta = next(i for i, s in enumerate(SENTS0) if i > 1 and __import__("re").search(r"^(Manda|Se essa oração|Se essa mensagem|Se você fez|Se você crê|Se você está nessa|Se você precisava|Digite|Escreva|Escreve aqui|Marque|Marca|Se essa mensagem)", s))
SCENES = [(f, i) for i, f in _sc if i < _cta] + [(T_cta(), _cta)]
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
