#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Reel di lunedi' 21 dicembre (id 149) — "Il vocale della nonna", ep. 25, dentro la campagna "Per chi verra'"
(direttiva 43: lei ti passa un saper fare di casa; a dicembre ci si avvicina al Natale, ma niente temi dei cartelli).
Generato dal modello dell'ep. 24, stessa forma della serie: intestazione di chat, bolla del vocale con la forma d'onda che
si riempie d'oro seguendo i minuti della trascrizione, scheda TRASCRIZIONE riga per riga. Vocale da 25:56 (poco piu' di
un minuto oltre il 24:52 dell'ep. 24): lei ti insegna a fare la treccia sui suoi capelli, che sono ancora lunghi; si
sentono le forcine posate nel piattino e i capelli sciolti; tre ciocche, quella di fuori va in mezzo; non si tira, si
stringe piano; e domani si siede lei. Il tratto della forma d'onda "forcine e treccia" (una barra bassa per la mano che
cerca la prima forcina, una alta per la prima forcina nel piattino, una bassa per la pausa, una alta per la seconda
forcina, una bassa, una medio-alta per la terza forcina, due medie e medio-alte per i capelli che si sciolgono, una media
per le dita che dividono le ciocche, tre medie per le ciocche che si incrociano, una alta per l'elastico e una bassa per la
mano che lascia) e' la treccia. Suono, battute, tema e chiusura mai usati (vedi layout_usati.md e il documento della
campagna; controllo in tmp/controllo_nonna_149.py); caporale di chiusura con .gc, nessun apostrofo nelle righe. Chiusura
«stammi vicino»."""
import random, re
BASE = "/home/claude/nxty/demo"
FONTS = f"{BASE}/node_modules/@fontsource/plus-jakarta-sans/files"
GOLD, NOTTE, CREMA = "#DCA659", "#0B0B12", "#FDFBF6"

def k(t):
    """avvicina punto e virgola alla parola precedente (Plus Jakarta Sans 800 li stacca; solo testo, mai attributi)"""
    t = re.sub(r'([.,])(?![^<]*>)', r'<span class="pt">\1</span>', t)
    return t.replace('&hellip;', '<span class="pt">&hellip;</span>')

# (ms di comparsa, minuto del vocale, testo, e' silenzio?)
RIGHE = [
    (0,    "0:00", "&laquo;Ti insegno<br>a fare la treccia.<span class='gc'>&raquo;</span>", False),
    (1300, "0:44", "&laquo;Prova sui miei capelli.<br>Sono ancora lunghi.<span class='gc'>&raquo;</span>", False),
    (2700, "1:16", "[le forcine nel piattino,<br>i capelli sciolti]", True),
    (4200, "10:05", "&laquo;Tre ciocche.<br>Quella di fuori va in mezzo.<span class='gc'>&raquo;</span>", False),
    (5700, "17:48", "&laquo;Non tirare.<br>Si stringe piano.<span class='gc'>&raquo;</span>", False),
    (7100, "25:11", "&laquo;Domani<br>mi siedo io.<span class='gc'>&raquo;</span>", False),
]
DUR_VOCALE = 1556
ONDA_MS = 9000
VIA = 9150
FINE = 9350
DURATA = FINE + 2450          # 11800

# forma d'onda: 40 barre; fra 1:16 e 10:05 la treccia: una barra bassa (la mano che cerca la prima forcina), una alta (la
# prima forcina nel piattino), una bassa (la pausa), una alta (la seconda forcina), una bassa, una medio-alta (la terza
# forcina), due medie e medio-alte (i capelli che si sciolgono), una media (le dita che dividono le ciocche), tre medie (le
# ciocche che si incrociano), una alta (l'elastico), una bassa (la mano che lascia)
random.seed(1221)
N_BARRE = 40
barre = []
treccia = [i for i in range(N_BARRE) if 76 <= (i + 0.5) / N_BARRE * DUR_VOCALE < 605]
FORCINE = [14, 46, 10, 50, 12, 42, 36, 40, 26, 32, 28, 34, 56, 16]   # mano, forcina, pausa, forcina, pausa, forcina, capelli, dita, ciocche, elastico, mano
assert len(treccia) == len(FORCINE), treccia
for i in range(N_BARRE):
    if i in treccia:                         # le forcine nel piattino, i capelli sciolti e la treccia
        h = FORCINE[treccia.index(i)]
    else:                                    # parlato
        h = random.choice([18, 26, 34, 44, 52, 40, 30])
    barre.append(h)
def ONDA(col):
    return "".join(f'<i style="height:{h}px; background:{col};"></i>' for h in barre)

# il riempimento segue i tempi della trascrizione, non una retta
stops = [(0, 0), (1300, 44), (2700, 76), (4200, 605), (5700, 1068), (7100, 1511), (ONDA_MS, 1556)]
kf = " ".join(f"{t/ONDA_MS*100:.2f}% {{ clip-path: inset(0 {100 - s/DUR_VOCALE*100:.2f}% 0 0); }}" for t, s in stops)

righe_html = []
for t, minuto, testo, silenzio in RIGHE:
    anim = "opacity:1; max-height:160px; margin-top:22px;" if t == 0 else f"animation:cresce 380ms {t}ms both;"
    cls = "riga silenzio" if silenzio else "riga"
    righe_html.append(f'<div class="{cls}" style="{anim}"><span class="min">{minuto}</span><span class="txt">{k(testo)}</span></div>')

HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:'PJS'; src:url('file://{FONTS}/plus-jakarta-sans-latin-600-normal.woff2') format('woff2'); font-weight:600; }}
@font-face {{ font-family:'PJS'; src:url('file://{FONTS}/plus-jakarta-sans-latin-700-normal.woff2') format('woff2'); font-weight:700; }}
@font-face {{ font-family:'PJS'; src:url('file://{FONTS}/plus-jakarta-sans-latin-800-normal.woff2') format('woff2'); font-weight:800; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html,body {{ width:1080px; height:1920px; font-family:'PJS',sans-serif; -webkit-font-smoothing:antialiased;
  background:{CREMA}; color:{NOTTE}; overflow:hidden; }}
.scena {{ position:absolute; inset:0; background:{CREMA}; }}
@keyframes entra {{ to {{ opacity:1; }} }}
@keyframes esci  {{ to {{ opacity:0; }} }}
@keyframes cresce {{ 0% {{ opacity:0; max-height:0; margin-top:0; }} 55% {{ opacity:0; }} 100% {{ opacity:1; max-height:160px; margin-top:22px; }} }}
@keyframes riempi {{ {kf} }}
.main {{ position:absolute; inset:0; animation:esci 380ms {VIA}ms forwards; }}

.wmd {{ position:absolute; top:186px; left:0; right:0; display:flex; align-items:center; justify-content:center;
  gap:16px; font-weight:800; letter-spacing:.32em; font-size:34px; color:{NOTTE}; }}
.wmd i {{ color:{GOLD}; font-size:46px; font-style:normal; letter-spacing:0; font-weight:700; transform:translateY(-4px); }}

.testata {{ position:absolute; top:340px; left:76px; display:flex; align-items:center; gap:24px; }}
.avatar {{ width:88px; height:88px; border-radius:50%; background:{GOLD}; color:{CREMA}; display:flex; align-items:center;
  justify-content:center; font-size:42px; font-weight:800; }}
.nome {{ font-size:42px; font-weight:800; color:{NOTTE}; line-height:1.1; }}
.sotto {{ font-size:26px; font-weight:600; color:rgba(11,11,18,.48); margin-top:6px; }}

.bolla {{ position:absolute; top:464px; left:76px; width:840px; height:150px; background:#FFFFFF;
  border:2px solid rgba(11,11,18,.08); border-radius:44px 44px 44px 12px; box-shadow:0 18px 50px rgba(11,11,18,.06); }}
.play {{ position:absolute; left:32px; top:31px; width:88px; height:88px; border-radius:50%; background:{GOLD}; }}
.play:after {{ content:""; position:absolute; left:34px; top:25px; border-left:30px solid {CREMA};
  border-top:19px solid transparent; border-bottom:19px solid transparent; }}
.onda {{ position:absolute; left:150px; top:0; height:150px; width:560px; display:flex; align-items:center; gap:6px; }}
.onda i {{ display:block; width:8px; border-radius:4px; flex:0 0 auto; }}
.onda.letta {{ clip-path:inset(0 100% 0 0); animation:riempi {ONDA_MS}ms linear forwards; }}
.durata {{ position:absolute; right:36px; top:55px; font-size:30px; font-weight:700; color:rgba(11,11,18,.46); }}

.scheda {{ position:absolute; top:660px; left:76px; right:76px; border-radius:40px;
  background:rgba(220,166,89,.12); border:2px solid rgba(220,166,89,.36); padding:42px 50px 46px; }}
.etichetta {{ font-size:25px; font-weight:800; letter-spacing:.22em; color:{GOLD}; }}
.riga {{ display:grid; grid-template-columns:96px 1fr; column-gap:18px; margin-top:0; max-height:0; overflow:hidden; opacity:0; }}
.min {{ font-size:28px; font-weight:700; color:rgba(11,11,18,.42); padding-top:11px; }}
.txt {{ font-size:46px; font-weight:800; line-height:1.18; color:{NOTTE}; }}
.silenzio .txt {{ font-size:40px; font-weight:600; color:rgba(11,11,18,.42); }}
.pt {{ margin-left:-.075em; }}
.gc {{ margin-left:-.06em; }}

.serie {{ position:absolute; top:264px; left:0; right:0; text-align:center; font-size:26px; font-weight:800;
  letter-spacing:.20em; color:{GOLD}; }}

.fine {{ position:absolute; inset:0; z-index:5; display:flex; flex-direction:column; align-items:center; justify-content:center;
  background:{CREMA}; opacity:0; animation:entra 600ms {FINE}ms forwards; padding-bottom:120px; }}
.fine .riga-f {{ font-size:66px; font-weight:800; line-height:1.16; text-align:center; color:{NOTTE}; }}
.fine .marchio {{ display:flex; align-items:center; gap:16px; font-weight:800; letter-spacing:.34em; font-size:40px; color:{NOTTE}; }}
.fine .marchio i {{ color:{GOLD}; font-size:52px; font-style:normal; letter-spacing:0; font-weight:700; transform:translateY(-4px); }}
</style></head><body>
<div class="scena">
  <div class="main">
    <div class="wmd"><i>&#8734;</i>NXTY</div>
    <div class="testata">
      <div class="avatar">N</div>
      <div><div class="nome">Nonna</div><div class="sotto">messaggio vocale</div></div>
    </div>
    <div class="bolla">
      <div class="play"></div>
      <div class="onda">{ONDA("rgba(11,11,18,.16)")}</div>
      <div class="onda letta">{ONDA(GOLD)}</div>
      <div class="durata">25:56</div>
    </div>
    <div class="scheda">
      <div class="etichetta">TRASCRIZIONE</div>
      {''.join(righe_html)}
    </div>
    <div class="serie">IL VOCALE DELLA NONNA &middot; EP. 25</div>
  </div>
  <div class="fine">
    <div class="riga-f">Venticinque minuti<br>e cinquantasei secondi<br>per dire<br><span style="color:{GOLD};">&laquo;stammi<br>vicino&raquo;{k('.')}</span></div>
    <img src="file://{BASE}/logo_oro.png" style="width:118px; margin-top:92px;">
    <div class="marchio" style="margin-top:34px;"><i>&#8734;</i>NXTY</div>
    <div style="margin-top:30px; font-size:29px; font-weight:600; color:rgba(11,11,18,.50);">Link in bio</div>
  </div>
</div>
</body></html>"""

with open(f"{BASE}/reel_1221.html", "w", encoding="utf-8") as f:
    f.write(HTML)
print(f"scritto reel_1221.html — righe a {[r[0] for r in RIGHE]} ms, onda {ONDA_MS} ms, via {VIA}, cartello {FINE}, durata {DURATA} ms")
