#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Giovedi' 3/12 — storia d'avviso "manutenzione" (ordine diretto di Alessandro in chat il 3/12: «per via di aggiornamenti
i servizi saranno in manutenzione fino al 7 dicembre», «devo avvisare gli utenti ma poco, non roba persistente»): una
storia sola, che dura 24 ore, niente post nel feed. Stessa famiglia grafica dei cartelli dell'Avvento (fondo notte, marchio
NXTY in alto, occhiello oro, logo in basso), ma senza finestrella, senza pallini e senza «Rispondi a questa storia»: e'
un avviso, non una domanda. Niente adesivi, niente sagome umane, niente loghi di altri, nessuna funzione promessa.
Il token Meta e' scaduto dal 29/11: la storia la pubblica Alessandro dall'app, oppure, se rinnova il token, la pubblica
il workflow con una richiesta.json (entry "tipo": "storia", come la 72 del 4/10). Scritto e controllato prima del lancio."""
from playwright.sync_api import sync_playwright
from PIL import Image
import os, re
BASE = "/home/claude/nxty/demo"
FONTS = f"{BASE}/node_modules/@fontsource/plus-jakarta-sans/files"
REPO = "/home/claude/nxty/repo"
GOLD, NOTTE, CREMA = "#DCA659", "#0B0B12", "#FDFBF6"
NOME = "avviso_manutenzione"
FILE = f"{REPO}/stories/daily/1203_{NOME}.jpg"
TITOLO = "Stiamo aggiornando&nbsp;NXTY."
TESTO = "Fino a luned&igrave; 7&nbsp;dicembre i servizi sono in&nbsp;manutenzione."
CHIUSA = "Grazie della pazienza. Ci&nbsp;risentiamo&nbsp;presto."

def k(t):
    """avvicina punto e virgola alla parola precedente (solo testo, mai attributi) e stringe l'apostrofo"""
    t = re.sub(r'([.,:])(?![^<]*>)', r'<span class="pt">\1</span>', t)
    return t.replace('&rsquo;', '<span class="ap">&rsquo;</span>')

S = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family:'PJS'; src:url('file://{FONTS}/plus-jakarta-sans-latin-600-normal.woff2') format('woff2'); font-weight:600; }}
@font-face {{ font-family:'PJS'; src:url('file://{FONTS}/plus-jakarta-sans-latin-700-normal.woff2') format('woff2'); font-weight:700; }}
@font-face {{ font-family:'PJS'; src:url('file://{FONTS}/plus-jakarta-sans-latin-800-normal.woff2') format('woff2'); font-weight:800; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html,body {{ width:1080px; height:1920px; font-family:'PJS',sans-serif; -webkit-font-smoothing:antialiased; }}
.wm {{ display:flex; align-items:center; gap:16px; font-weight:800; letter-spacing:.32em; font-size:36px; justify-content:center; color:{CREMA}; }}
.wm i {{ color:{GOLD}; font-size:48px; font-style:normal; letter-spacing:0; font-weight:700; transform:translateY(-4px); }}
.kick {{ font-weight:700; letter-spacing:.3em; font-size:29px; color:{GOLD}; text-transform:uppercase; text-align:center; }}
.filetto {{ width:132px; height:7px; border-radius:4px; background:{GOLD}; }}
.pt {{ margin-left:-.075em; }}
.ap {{ margin:0 -.05em; }}
</style></head><body>
<div style="width:1080px; height:1920px; position:relative; overflow:hidden; display:flex; flex-direction:column; align-items:center;
  background:radial-gradient(1100px 900px at 50% 38%, #17162C 0%, #08080E 74%); color:{CREMA}; padding:112px 110px 270px;">
  <div class="wm"><i>&#8734;</i>NXTY</div>
  <div style="margin:auto 0; display:flex; flex-direction:column; align-items:center; text-align:center;">
    <div class="kick">Avviso</div>
    <div class="filetto" style="margin-top:40px;"></div>
    <div style="margin-top:64px; max-width:860px; font-size:80px; font-weight:800; line-height:1.1; letter-spacing:-.012em;">{k(TITOLO)}</div>
    <div style="margin-top:52px; max-width:820px; font-size:46px; font-weight:700; line-height:1.3; color:rgba(253,251,246,.78);">{k(TESTO)}</div>
    <div style="margin-top:56px; max-width:820px; font-size:46px; font-weight:800; line-height:1.3; color:{GOLD};">{k(CHIUSA)}</div>
  </div>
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
