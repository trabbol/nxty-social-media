#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sabato 26/12 (id 154): CAROSELLO "Le frasi che giuravi di non dire", ep. 11, il secondo dei sabati alterni di dicembre
(direttiva 43: 12/12 giuravi, 19/12 domande ai nonni, 26/12 giuravi), dentro la campagna "Per chi verra'". Generato dal
modello caro_1212.py (ep. 10). Formato fisso: frase fra caporali oro, firma sotto con il genitore barrato in oro e "tu." accanto.
8 slide 1080x1350 (4:5): copertina notte con il segno della serie gia' visibile (occhiello EPISODIO 11, sottotitolo nuovo
"Altre sei. Quelle che ti hanno cresciuto."), 6 frasi su crema, chiusura notte con il logo (testo fisso della serie). Frasi di
casa senza i temi di Natale e dei cartelli; l'ultima porta alla chiusura della serie, «Telefona alla nonna, che le fa piacere.»,
con la firma di mamma e papa' barrati, poi "tu.". Frasi mai usate: ne' le sessanta degli ep. 1-10, ne' le quarantasei del
mammese, ne' quelle dei TikTok, dei cartelli, della Vigilia e dello speciale di Natale (controllo con tmp/controllo_giuravi_154.py,
terne bloccanti anche contro il documento; scartate prima dei testi «Fai il bravo, mi raccomando», gia' nel vocabolario della
nonna, e «Non parlare con gli sconosciuti», gia' nell'eredita'). Apostrofi stretti con la classe .ap dentro k().
Per un nuovo episodio: cambiare FRASI (mai quelle gia' usate, vedi layout_usati.md)."""
from playwright.sync_api import sync_playwright
from PIL import Image
import os, sys, html
BASE = "/home/claude/nxty/demo"
FONTS = f"{BASE}/node_modules/@fontsource/plus-jakarta-sans/files"
REPO = "/home/claude/nxty/repo"
OUTDIR = f"{REPO}/posts/daily"
GOLD, NOTTE, CREMA = "#DCA659", "#0B0B12", "#FDFBF6"
W, H = 1080, 1350
ID = 154
EP = 11
GIORNO = "1226"
SOTTOTITOLO = "Altre sei. Quelle che ti hanno&nbsp;cresciuto."

# (frase, chi la diceva) — nessuna delle sessanta degli ep. 1-10, delle quarantasei del mammese, delle righe della nonna, del
# vocabolario, di "Per chi verra'", delle domande ai nonni, dell'eredita' (layout_usati.md) o dei TikTok; chi puo' essere una tupla
FRASI = [
    ("Scrivimi quando&nbsp;arrivi.",                                      "mamma"),
    ("Finch&eacute; stai sotto il&nbsp;mio&nbsp;tetto, decido&nbsp;io.",  "pap&agrave;"),
    ("Dimmi con chi vai e&nbsp;ti&nbsp;dir&ograve; chi&nbsp;sei.",        "nonna"),
    ("Studia, che &egrave; il&nbsp;tuo&nbsp;lavoro.",                     "pap&agrave;"),
    ("Hai preso tutto da&nbsp;tuo&nbsp;padre.",                           "mamma"),
    ("Telefona alla nonna, che le fa&nbsp;piacere.",                      ("mamma", "pap&agrave;")),
]

HEAD = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:'PJS'; src:url('file://{FONTS}/plus-jakarta-sans-latin-600-normal.woff2') format('woff2'); font-weight:600; }}
@font-face {{ font-family:'PJS'; src:url('file://{FONTS}/plus-jakarta-sans-latin-700-normal.woff2') format('woff2'); font-weight:700; }}
@font-face {{ font-family:'PJS'; src:url('file://{FONTS}/plus-jakarta-sans-latin-800-normal.woff2') format('woff2'); font-weight:800; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html,body {{ width:{W}px; height:{H}px; font-family:'PJS',sans-serif; -webkit-font-smoothing:antialiased; overflow:hidden; }}
.slide {{ width:{W}px; height:{H}px; position:relative; overflow:hidden; }}
.wm {{ display:flex; align-items:center; gap:14px; font-weight:800; letter-spacing:.32em; font-size:30px; }}
.wm i {{ color:{GOLD}; font-size:40px; font-style:normal; letter-spacing:0; font-weight:700; transform:translateY(-3px); }}
.kick {{ font-weight:800; letter-spacing:.24em; font-size:24px; color:{GOLD}; text-transform:uppercase; }}
/* la firma: genitore barrato in oro, poi "tu." */
.firma {{ display:flex; align-items:baseline; gap:22px; font-weight:800; }}
.firma .tratto {{ color:rgba(11,11,18,.36); }}
.barrato {{ position:relative; color:rgba(11,11,18,.40); }}
.barrato::after {{ content:''; position:absolute; left:-8px; right:-8px; top:58%; height:8px; border-radius:4px;
  background:{GOLD}; transform:rotate(-3deg); }}
.tu {{ color:{GOLD}; }}
.pt {{ margin-left:-.075em; }}
.gc {{ margin-left:-.07em; }}   /* caporale di chiusura vicino alla punteggiatura */
.ap {{ margin:0 -.05em; }}      /* apostrofo stretto */
</style></head><body>"""
FOOT = "</body></html>"

import re
def k(t):
    """avvicina punto e virgola alla parola precedente (solo testo, mai attributi)"""
    t = re.sub(r'([.,])(?![^<]*>)', r'<span class="pt">\1</span>', t)
    t = t.replace('&rsquo;', '<span class="ap">&rsquo;</span>')
    return t.replace('&hellip;', '<span class="pt">&hellip;</span>')

def freccia(color):
    return (f'<svg width="92" height="40" viewBox="0 0 92 40" style="display:block">'
            f'<path d="M2 20 H84 M66 4 L86 20 L66 36" fill="none" stroke="{color}" stroke-width="6" '
            f'stroke-linecap="round" stroke-linejoin="round"/></svg>')

def copertina():
    return HEAD + f"""
<div class="slide" style="background:radial-gradient(1000px 820px at 50% 34%, #17162C 0%, #08080E 76%); color:{CREMA};">
  <div class="wm" style="position:absolute; top:92px; left:0; right:0; justify-content:center; color:{CREMA};"><i>&#8734;</i>NXTY</div>
  <div style="position:absolute; left:96px; right:96px; top:250px;">
    <div class="kick" style="margin-bottom:34px;">Episodio {EP}</div>
    <div style="font-size:112px; font-weight:800; line-height:1.02; letter-spacing:-.015em;">
      Le frasi che<br><span style="color:{GOLD};">giuravi</span><br>di non dire{k('.')}</div>
    <div style="margin-top:46px; font-size:46px; font-weight:700; line-height:1.25; color:rgba(253,251,246,.62);">
      {k(SOTTOTITOLO)}</div>
    <div class="firma" style="margin-top:86px; font-size:56px;">
      <span class="tratto" style="color:rgba(253,251,246,.34);">&mdash;</span>
      <span class="barrato" style="color:rgba(253,251,246,.42);">mamma</span>
      <span class="barrato" style="color:rgba(253,251,246,.42);">pap&agrave;</span>
      <span class="tu">tu{k('.')}</span>
    </div>
  </div>
  <div style="position:absolute; right:96px; bottom:92px;">{freccia(GOLD)}</div>
</div>""" + FOOT

def frase(n, testo, chi):
    lung = len(html.unescape(testo))   # lettere vere: le entita' (&egrave;, &igrave;) contano uno, non otto
    # 84 px sopra i 38 caratteri: a 86 px «non è la televisione.»» misura 867 px su 850 disponibili
    size = 104 if lung <= 22 else (94 if lung <= 32 else (86 if lung <= 38 else 84))
    return HEAD + f"""
<div class="slide" style="background:{CREMA}; color:{NOTTE};">
  <div class="kick" style="position:absolute; top:96px; left:120px;">Le frasi che giuravi di non dire</div>
  <div style="position:absolute; top:96px; right:120px; font-size:24px; font-weight:800; letter-spacing:.12em;
    color:rgba(11,11,18,.34);">{n}/6</div>
  <div style="position:absolute; left:120px; right:110px; top:0; bottom:0; display:flex; flex-direction:column; justify-content:center; padding-bottom:90px;">
    <div style="position:relative; font-size:{size}px; font-weight:800; line-height:1.06; letter-spacing:-.012em;">
      <span style="position:absolute; left:-0.66em; color:{GOLD};">&laquo;</span>{k(testo)}<span class="gc" style="color:{GOLD};">&raquo;</span>
    </div>
    <div class="firma" style="margin-top:64px; font-size:58px;">
      <span class="tratto">&mdash;</span>{''.join(f'<span class="barrato">{c}</span>' for c in (chi if isinstance(chi, tuple) else (chi,)))}<span class="tu">tu{k('.')}</span>
    </div>
  </div>
  <div class="wm" style="position:absolute; bottom:88px; left:120px; color:{NOTTE}; font-size:24px;"><i style="font-size:32px;">&#8734;</i>NXTY</div>
</div>""" + FOOT

def chiusura():
    return HEAD + f"""
<div class="slide" style="background:radial-gradient(1000px 820px at 50% 40%, #17162C 0%, #08080E 76%); color:{CREMA};">
  <div style="position:absolute; left:96px; right:96px; top:0; bottom:300px; display:flex; flex-direction:column; justify-content:center;">
    <div style="font-size:100px; font-weight:800; line-height:1.05; letter-spacing:-.015em;">{k('Le frasi, ormai,')}<br>{k('sono tue.')}</div>
    <div style="margin-top:52px; font-size:54px; font-weight:800; line-height:1.2; color:{GOLD};">
      {k('La voce con cui te le dicevano, tienila.')}</div>
  </div>
  <div style="position:absolute; left:0; right:0; bottom:104px; display:flex; flex-direction:column; align-items:center; gap:26px;">
    <img src="file://{BASE}/logo_oro.png" style="width:116px;">
    <div style="font-size:26px; font-weight:800; letter-spacing:.3em; color:rgba(253,251,246,.62);">NEXT TO YOU</div>
  </div>
</div>""" + FOOT

SLIDES = [copertina()] + [frase(i + 1, t, c) for i, (t, c) in enumerate(FRASI)] + [chiusura()]

if __name__ == "__main__":
    os.makedirs(OUTDIR, exist_ok=True)
    out = []
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--force-color-profile=srgb", "--font-render-hinting=none"])
        ctx = b.new_context(viewport={"width": W, "height": H}, device_scale_factor=1)
        pg = ctx.new_page()
        for i, pagina in enumerate(SLIDES, 1):
            hp = f"{BASE}/caro_{GIORNO}_s{i}.html"
            with open(hp, "w", encoding="utf-8") as f: f.write(pagina)
            pg.goto(f"file://{hp}", wait_until="networkidle"); pg.wait_for_timeout(300)
            tmp = f"{BASE}/_caro_s{i}.png"
            pg.screenshot(path=tmp)
            jp = f"{OUTDIR}/caro_{GIORNO}_{ID}_s{i}.jpg"
            Image.open(tmp).convert("RGB").save(jp, "JPEG", quality=92, optimize=True)
            out.append(jp)
        b.close()
    for o in out: print(o, os.path.getsize(o)//1024, "KB")
