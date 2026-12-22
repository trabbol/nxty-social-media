#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Giovedi' 24/12 — storia serale "avvento24" (19:30Z, ora solare): il ventiquattresimo e ultimo cartello dell'«Avvento dei ricordi»
(direttiva 43 e documento della campagna: dal 1° al 24/12 la storia delle 20:30 e' il cartello della sera, con la data e
una domanda da fare a tavola; al posto della storia del carosello della Vigilia, 152). Stessa grafica del
primo cartello (tools/batch_1201.py), che fissa la grafica dei 24:
fondo notte come le altre storie, marchio NXTY in alto, occhiello oro «L'AVVENTO DEI RICORDI», la finestrella del
calendario dell'Avvento disegnata (cornice oro, senza pomello: accanto al numero sembrava un punto) con il giorno grande in oro e «DICEMBRE», la domanda della
sera fra caporali oro, «Da fare a tavola, stasera.», i 24 pallini del calendario (quello del giorno pieno d'oro, quelli
passati oro tenue, quelli che mancano vuoti), «Rispondi a questa storia.» e il logo. Niente adesivi, niente sagome
umane, niente loghi di altri. Per i giorni dopo si cambiano solo GIORNO, DOMANDA e NOME (avvento02 … avvento24), e il
file si riscrive e si controlla prima di lanciarlo. Il 24 non e' una domanda: «Stasera, a tavola, fanne una. E, se e'
d'accordo, registra la risposta.» (documento della campagna, il cartello della Vigilia, compagno del carosello 152); la riga
fissa sotto la frase, che qui la ripeterebbe, diventa «Buona Vigilia.»; i 24 pallini tutti accesi, il ventiquattresimo pieno.
Riscritto e controllato prima di lanciarlo (nessun id vecchio)."""
from playwright.sync_api import sync_playwright
from PIL import Image
import os, re
BASE = "/home/claude/nxty/demo"
FONTS = f"{BASE}/node_modules/@fontsource/plus-jakarta-sans/files"
REPO = "/home/claude/nxty/repo"
GOLD, NOTTE, CREMA = "#DCA659", "#0B0B12", "#FDFBF6"
GIORNO = 24
DOMANDA = "Stasera, a&nbsp;tavola, fanne&nbsp;una. E,&nbsp;se&nbsp;&egrave;&nbsp;d&rsquo;accordo, registra la&nbsp;risposta."
NOME = "avvento24"
FILE = f"{REPO}/stories/daily/1224_2030_{NOME}.jpg"

def k(t):
    """avvicina punto, virgola e punto di domanda alla parola precedente (solo testo, mai attributi) e stringe l'apostrofo"""
    t = re.sub(r'([.,])(?![^<]*>)', r'<span class="pt">\1</span>', t)
    return t.replace('&rsquo;', '<span class="ap">&rsquo;</span>')

def pallini(g):
    out = []
    for n in range(1, 25):
        if n == g:   st = f"background:{GOLD}; border-color:{GOLD};"
        elif n < g:  st = "background:rgba(220,166,89,.38); border-color:rgba(220,166,89,.38);"
        else:        st = "background:transparent; border-color:rgba(220,166,89,.42);"
        out.append(f'<i style="{st}"></i>')
    return "".join(out)

S = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:'PJS'; src:url('file://{FONTS}/plus-jakarta-sans-latin-600-normal.woff2') format('woff2'); font-weight:600; }}
@font-face {{ font-family:'PJS'; src:url('file://{FONTS}/plus-jakarta-sans-latin-700-normal.woff2') format('woff2'); font-weight:700; }}
@font-face {{ font-family:'PJS'; src:url('file://{FONTS}/plus-jakarta-sans-latin-800-normal.woff2') format('woff2'); font-weight:800; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html,body {{ width:1080px; height:1920px; font-family:'PJS',sans-serif; -webkit-font-smoothing:antialiased; }}
.wm {{ display:flex; align-items:center; gap:16px; font-weight:800; letter-spacing:.32em; font-size:36px; justify-content:center; color:{CREMA}; }}
.wm i {{ color:{GOLD}; font-size:48px; font-style:normal; letter-spacing:0; font-weight:700; transform:translateY(-4px); }}
.kick {{ font-weight:700; letter-spacing:.3em; font-size:29px; color:{GOLD}; text-transform:uppercase; text-align:center; }}
.porta {{ position:relative; width:330px; height:400px; border:7px solid {GOLD}; border-radius:28px 28px 18px 18px;
  display:flex; flex-direction:column; align-items:center; justify-content:center; background:rgba(220,166,89,.06); }}
.porta .num {{ font-size:230px; font-weight:800; line-height:.9; color:{GOLD}; letter-spacing:-.02em; }}
.porta .mese {{ margin-top:18px; font-size:28px; font-weight:800; letter-spacing:.3em; color:{GOLD}; }}
.pallini {{ display:grid; grid-template-columns:repeat(12, 22px); gap:18px 20px; justify-content:center; }}
.pallini i {{ display:block; width:22px; height:22px; border-radius:50%; border:3px solid; }}
.pt {{ margin-left:-.075em; }}
.gc {{ margin-left:-.07em; }}
.ap {{ margin:0 -.05em; }}
</style></head><body>
<div style="width:1080px; height:1920px; position:relative; overflow:hidden; display:flex; flex-direction:column; align-items:center;
  background:radial-gradient(1100px 900px at 50% 30%, #17162C 0%, #08080E 74%); color:{CREMA}; padding:112px 90px 270px;">
  <div class="wm"><i>&#8734;</i>NXTY</div>
  <div class="kick" style="margin-top:40px;">L&rsquo;Avvento dei ricordi</div>
  <div style="margin:auto 0; display:flex; flex-direction:column; align-items:center;">
    <div class="porta"><div class="num">{GIORNO}</div><div class="mese">DICEMBRE</div></div>
    <div style="margin-top:84px; max-width:880px; font-size:72px; font-weight:800; line-height:1.14; text-align:center; color:{CREMA}; letter-spacing:-.01em;">
      <span style="color:{GOLD};">&laquo;</span>{k(DOMANDA)}<span class="gc" style="color:{GOLD};">&raquo;</span></div>
    <div style="margin-top:44px; font-size:38px; font-weight:700; text-align:center; color:rgba(253,251,246,.62);">{k('Buona Vigilia.')}</div>
    <div class="pallini" style="margin-top:86px;">{pallini(GIORNO)}</div>
  </div>
  <div style="font-size:30px; font-weight:600; text-align:center; color:rgba(253,251,246,.54);">Rispondi a questa storia<span class="pt">.</span></div>
  <div style="position:absolute; bottom:96px; left:0; right:0; display:flex; justify-content:center;">
    <img src="file://{BASE}/logo_oro.png" style="width:92px;">
  </div>
</div></body></html>"""

if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--force-color-profile=srgb", "--font-render-hinting=none"])
        with open(f"{BASE}/{NOME}.html", "w", encoding="utf-8") as f: f.write(S)
        ctx = b.new_context(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        pg = ctx.new_page(); pg.goto(f"file://{BASE}/{NOME}.html", wait_until="networkidle"); pg.wait_for_timeout(500)
        pg.screenshot(path=f"{BASE}/_tmp_{NOME}.png")
        Image.open(f"{BASE}/_tmp_{NOME}.png").convert("RGB").save(FILE, "JPEG", quality=92, optimize=True)
        b.close()
    print("ok", FILE, os.path.getsize(FILE)//1024, "KB")
