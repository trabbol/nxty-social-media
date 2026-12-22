#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Giovedi' 24/12 (id 152): CAROSELLO della Vigilia «Stasera fanne una», campagna "Per chi verra'" (direttiva 43), compagno
del cartello 24 dell'Avvento dei ricordi («Stasera, a tavola, fanne una. E, se e' d'accordo, registra la risposta.», la storia
della sera, batch_1224.py). Contenuto legato alla data: gli arretrati non lo prendono. 8 slide 1080x1350 (4:5), grafica dei
caroselli delle domande ai nonni (caro_1222.py):
- Copertina su fondo scuro: occhiello oro «LA VIGILIA», «Stasera fanne una.» con «una» in oro, sottotitolo «Una domanda, a
  tavola, a chi ha piu' Vigilie di te.» e la fila dei sei numeri in cerchi oro.
- Sei slide su crema, una per consiglio: numero grande in cerchio oro, il consiglio grande, e la seconda parte (dopo il punto,
  i due punti o la virgola) in oro sotto, quando c'e'.
- Chiusura su fondo scuro: «Stasera la sua voce resta.» / «Buona Vigilia.» in oro, logo e NEXT TO YOU.
Testi del documento della campagna (rev 91, blocco mnx4bym3tdr.34198), ricontrollati il 22/12 con tmp/controllo_vigilia_152.py
(terne bloccanti contro serie, didascalie, TikTok, 24 cartelli e documento alla rev 108). Nessuna funzione dell'app promessa: si
registra con il telefono. Apostrofi stretti con .ap dentro k()."""
from playwright.sync_api import sync_playwright
from PIL import Image
import os, re
BASE = "/home/claude/nxty/demo"
FONTS = f"{BASE}/node_modules/@fontsource/plus-jakarta-sans/files"
REPO = "/home/claude/nxty/repo"
OUTDIR = f"{REPO}/posts/daily"
GOLD, NOTTE, CREMA = "#DCA659", "#0B0B12", "#FDFBF6"
W, H = 1080, 1350
ID = 152
OCCHIELLO = "La Vigilia"
SOTTOTITOLO = "Una domanda, a&nbsp;tavola, a&nbsp;chi ha&nbsp;pi&ugrave; Vigilie di&nbsp;te."

# (il consiglio, la seconda parte in oro o None): uniti con uno spazio danno il testo del documento
CONSIGLI = [
    ("Scegline una&nbsp;sola."                           , "Una basta."),
    ("Aspetta che nessuno abbia pi&ugrave;&nbsp;fretta."  , None),
    ("Chiedi prima se puoi&nbsp;registrare."             , None),
    ("Il telefono a&nbsp;faccia&nbsp;in&nbsp;gi&ugrave;:" , "registra lo stesso."),
    ("Non riempire le&nbsp;pause:"                       , "fanno parte della&nbsp;risposta."),
    ("Alla fine,"                                        , "basta un&nbsp;grazie."),
]

def font(w, it=False):
    st = "italic" if it else "normal"
    return (f"@font-face {{ font-family:'PJS'; src:url('file://{FONTS}/plus-jakarta-sans-latin-{w}-{st}.woff2') "
            f"format('woff2'); font-weight:{w}; font-style:{st}; }}")

HEAD = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
{font(600)} {font(700)} {font(800)}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html,body {{ width:{W}px; height:{H}px; font-family:'PJS',sans-serif; -webkit-font-smoothing:antialiased; overflow:hidden; }}
.slide {{ width:{W}px; height:{H}px; position:relative; overflow:hidden; }}
.wm {{ display:flex; align-items:center; gap:14px; font-weight:800; letter-spacing:.32em; font-size:30px; }}
.wm i {{ color:{GOLD}; font-size:40px; font-style:normal; letter-spacing:0; font-weight:700; transform:translateY(-3px); }}
.kick {{ font-weight:800; letter-spacing:.24em; font-size:24px; color:{GOLD}; text-transform:uppercase; }}
.filetto {{ width:132px; height:7px; border-radius:4px; background:{GOLD}; }}
.cerchio {{ width:74px; height:74px; border-radius:50%; border:4px solid {GOLD}; color:{GOLD}; display:flex;
  align-items:center; justify-content:center; font-size:36px; font-weight:800; }}
.pt {{ margin-left:-.075em; }}
.gc {{ margin-left:-.07em; }}
.ap {{ margin:0 -.05em; }}
</style></head><body>"""
FOOT = "</body></html>"

def k(t):
    """avvicina punto e virgola alla parola precedente (solo testo, mai attributi) e stringe l'apostrofo,
    che in Plus Jakarta Sans ha spalle larghe («vent' anni» -> «vent'anni»)"""
    t = re.sub(r'([.,])(?![^<]*>)', r'<span class="pt">\1</span>', t)
    t = t.replace('&rsquo;', '<span class="ap">&rsquo;</span>')
    return t.replace('&hellip;', '<span class="pt">&hellip;</span>')

def freccia(color):
    return (f'<svg width="92" height="40" viewBox="0 0 92 40" style="display:block">'
            f'<path d="M2 20 H84 M66 4 L86 20 L66 36" fill="none" stroke="{color}" stroke-width="6" '
            f'stroke-linecap="round" stroke-linejoin="round"/></svg>')

def copertina():
    cerchi = "".join(f'<div class="cerchio">{n}</div>' for n in range(1, 7))
    return HEAD + f"""
<div class="slide" style="background:radial-gradient(1000px 820px at 50% 40%, #17162C 0%, #08080E 76%); color:{CREMA};">
  <div class="wm" style="position:absolute; top:92px; left:0; right:0; justify-content:center; color:{CREMA};"><i>&#8734;</i>NXTY</div>
  <div style="position:absolute; left:96px; right:96px; top:360px;">
    <div class="kick" style="margin-bottom:36px;">{OCCHIELLO}</div>
    <div style="font-size:124px; font-weight:800; line-height:1.02; letter-spacing:-.015em;">
      Stasera<br>fanne <span style="color:{GOLD};">una</span>{k('.')}</div>
    <div style="margin-top:44px; font-size:46px; font-weight:700; line-height:1.25; color:rgba(253,251,246,.72);">{k(SOTTOTITOLO)}</div>
    <div style="margin-top:72px; display:flex; gap:22px;">{cerchi}</div>
  </div>
  <div style="position:absolute; right:96px; bottom:92px;">{freccia(GOLD)}</div>
</div>""" + FOOT

def consiglio(n, testo, oro):
    lung = len(re.sub(r'&\w+;', 'x', testo))
    size = 100 if lung <= 26 else (88 if lung <= 40 else 78)
    seconda = (f'<div style="margin-top:28px; font-size:72px; font-weight:800; line-height:1.1; letter-spacing:-.01em; '
               f'color:{GOLD};">{k(oro)}</div>') if oro else ""
    return HEAD + f"""
<div class="slide" style="background:{CREMA}; color:{NOTTE};">
  <div class="kick" style="position:absolute; top:96px; left:120px;">{OCCHIELLO}</div>
  <div style="position:absolute; top:96px; right:120px; font-size:24px; font-weight:800; letter-spacing:.12em;
    color:rgba(11,11,18,.34);">{n}/6</div>
  <div style="position:absolute; left:120px; right:110px; top:0; bottom:0; display:flex; flex-direction:column; justify-content:center; padding-bottom:80px;">
    <div class="cerchio" style="width:104px; height:104px; font-size:54px; border-width:5px; margin-bottom:48px;">{n}</div>
    <div style="font-size:{size}px; font-weight:800; line-height:1.07; letter-spacing:-.012em;">{k(testo)}</div>
    {seconda}
    <div class="filetto" style="margin-top:56px;"></div>
  </div>
  <div class="wm" style="position:absolute; bottom:88px; left:120px; color:{NOTTE}; font-size:24px;"><i style="font-size:32px;">&#8734;</i>NXTY</div>
</div>""" + FOOT

def chiusura():
    return HEAD + f"""
<div class="slide" style="background:radial-gradient(1000px 820px at 50% 40%, #17162C 0%, #08080E 76%); color:{CREMA};">
  <div style="position:absolute; left:96px; right:96px; top:0; bottom:300px; display:flex; flex-direction:column; justify-content:center;">
    <div style="font-size:104px; font-weight:800; line-height:1.05; letter-spacing:-.015em;">Stasera<br>la sua voce<br>{k('resta.')}</div>
    <div style="margin-top:56px; font-size:64px; font-weight:800; line-height:1.2; color:{GOLD};">{k('Buona Vigilia.')}</div>
  </div>
  <div style="position:absolute; left:0; right:0; bottom:104px; display:flex; flex-direction:column; align-items:center; gap:26px;">
    <img src="file://{BASE}/logo_oro.png" style="width:116px;">
    <div style="font-size:26px; font-weight:800; letter-spacing:.3em; color:rgba(253,251,246,.62);">NEXT TO YOU</div>
  </div>
</div>""" + FOOT

SLIDES = [copertina()] + [consiglio(i + 1, t, o) for i, (t, o) in enumerate(CONSIGLI)] + [chiusura()]

if __name__ == "__main__":
    os.makedirs(OUTDIR, exist_ok=True)
    out = []
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--force-color-profile=srgb", "--font-render-hinting=none"])
        ctx = b.new_context(viewport={"width": W, "height": H}, device_scale_factor=1)
        pg = ctx.new_page()
        for i, pagina in enumerate(SLIDES, 1):
            hp = f"{BASE}/caro_1224_s{i}.html"
            with open(hp, "w", encoding="utf-8") as f: f.write(pagina)
            pg.goto(f"file://{hp}", wait_until="networkidle"); pg.wait_for_timeout(300)
            tmp = f"{BASE}/_caro_s{i}.png"
            pg.screenshot(path=tmp)
            jp = f"{OUTDIR}/caro_1224_{ID}_s{i}.jpg"
            Image.open(tmp).convert("RGB").save(jp, "JPEG", quality=92, optimize=True)
            out.append(jp)
        b.close()
    for o in out: print(o, os.path.getsize(o)//1024, "KB")
