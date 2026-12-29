#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audio ORIGINALE del reel 31/12 "Per chi verra'", speciale di Capodanno «Le tre e un quarto», generato qui senza brani di
terzi. Stesso disegno dello speciale di Natale (audio_1225.py) e dell'ep. 17, con quattro righe di risposta e il salto di
quarantatre' anni: i tic seguono la curva dell'animazione e restano a non meno di 14 ms l'uno dall'altro (quanti ne restano lo
stampa lo script). Parente del tema della nonna (stesso pad in Re maggiore, stesse due note che salgono sulle righe, stesso
arpeggio sul cartello), con i segni propri della serie:
- un clic di registratore all'inizio (il pallino che pulsa);
- il salto degli anni: i tic di un contatore meccanico (43 anni), con la stessa curva
  cubic-bezier(.65,0,.35,1) dell'animazione, sopra un soffio che sale; il pad passa da Re a Sol;
- le righe della risposta suonano le stesse due note del messaggio, con un'eco: la risposta fa eco.
Suono nuovo per la serie, tenuto per questo speciale: i botti lontani, i fuochi della notte sentiti da una stanza con la luce
spenta. Sulla seconda riga di tutte e due le schede («Le due, avevamo detto.») quattro botti in tre quarti di secondo, a
distanze irregolari e di forza diversa: ogni botto e' un tonfo basso che scende (da 95 a 55 Hz, coda di 120 ms), un soffio
scuro (rumore passato due volte in un passa-basso a 700 Hz, coda di 180 ms) e l'eco dei palazzi (lo stesso botto 120 ms dopo,
piu' piano e piu' scuro); dopo il secondo e il quarto botto un crepitio lontano (pochi scoppiettii fini, passati a 2500 Hz).
Dura 0,76 s come il brindisi del 25/12, per non toccare la riga dopo nella risposta (9,62-10,38 s, la terza riga parte a
10,40), con la dissolvenza negli ultimi 120 ms. Uguale nella risposta.
Il brindisi dello speciale di Natale non c'e' piu'.
Tempi = reel_1231.py. Mai suoni presi da altri."""
import numpy as np
from scipy.io import wavfile
SR, DUR = 48000, 15.9
N = int(SR * DUR); t_all = np.arange(N) / SR
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(1231)
SALTO, SALTO_DUR, ANNI = 6.0, 1.5, 43
DISTANZA_MIN = 0.014                # s fra due tic: sotto, a meta' salto, i tic diventano un ronzio
AMP_BOTTI = 0.045                   # i botti lontani: picco del suono, regolato sugli ep. 10-17 e sul 153 nel video finale

def add(sig, start_s, pan=0.0):
    i0 = int(start_s * SR); i1 = min(N, i0 + len(sig))
    if i1 <= i0: return
    gl, gr = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    L[i0:i1] += sig[:i1-i0] * gl * 1.41; R[i0:i1] += sig[:i1-i0] * gr * 1.41

def pluck(f, amp=0.15, tau=0.30, dur=1.3):
    t = np.arange(int(SR * dur)) / SR
    y = (np.sin(2*np.pi*f*t)*np.exp(-t/tau) + 0.28*np.sin(2*np.pi*2*f*t)*np.exp(-t/(tau*.45))
         + 0.08*np.sin(2*np.pi*3*f*t)*np.exp(-t/(tau*.25)))
    return amp * y * np.minimum(1, t/0.004)

def click(amp=0.07):
    n = int(SR*0.025); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    z = np.convolve(z, np.ones(5)/5, mode="same") - np.convolve(z, np.ones(36)/36, mode="same")
    return amp * z * np.exp(-t/0.005)

def tic(amp=0.035):
    """tic di contatore meccanico: un colpetto legnoso breve, due risonanze smorzate"""
    n = int(SR*0.03); t = np.arange(n)/SR
    y = 0.6*np.sin(2*np.pi*1650*t)*np.exp(-t/0.004) + 0.4*np.sin(2*np.pi*2950*t)*np.exp(-t/0.0025)
    z = rng.standard_normal(n)
    z = np.convolve(z, np.ones(3)/3, mode="same") - np.convolve(z, np.ones(18)/18, mode="same")
    return amp * (y + 0.3*z*np.exp(-t/0.002)) * np.minimum(1, t/0.0008)

def soffio(dur, amp=0.03):
    """soffio che sale: rumore filtrato che passa da scuro a chiaro, inviluppo a campana"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 400)
    scuro = (np.convolve(z, np.ones(24)/24, mode="same") - np.convolve(z, np.ones(160)/160, mode="same"))[200:200+n]
    chiaro = (np.convolve(z, np.ones(4)/4, mode="same") - np.convolve(z, np.ones(30)/30, mode="same"))[200:200+n]
    w = t / dur
    return amp * ((1-w)*scuro*1.6 + w*chiaro*0.7) * np.sin(np.pi*w)**1.5

def bezier_tempi(n, p1=(0.65, 0.0), p2=(0.35, 1.0)):
    """istanti (0-1) in cui il contatore cambia anno: progresso y = (k-0.5)/n sulla curva cubic-bezier"""
    def xy(s):
        a, b = 3*(1-s)**2*s, 3*(1-s)*s**2
        return a*p1[0] + b*p2[0] + s**3, a*p1[1] + b*p2[1] + s**3
    out = []
    for k in range(1, n+1):
        y_t = (k - 0.5) / n; lo, hi = 0.0, 1.0
        for _ in range(60):
            mid = (lo + hi) / 2
            if xy(mid)[1] < y_t: lo = mid
            else: hi = mid
        out.append(xy((lo+hi)/2)[0])
    return out

def botti_lontani(amp=0.045, dur=0.76, coda=0.12):
    """i botti lontani: quattro botti di fuochi lontani, attutiti dai vetri, in tre quarti di secondo (a distanze irregolari e
    di forza diversa); ogni botto: un tonfo basso che scende (da 95 a 55 Hz, coda di 120 ms), un soffio scuro (rumore passato
    due volte in un passa-basso a 700 Hz, coda di 180 ms) e l'eco dei palazzi (lo stesso botto 120 ms dopo, a 0,35, passato a
    400 Hz); dopo il secondo e il quarto botto un crepitio lontano (sette scoppiettii di 3 ms, passati a 2500 Hz);
    dissolvenza negli ultimi `coda` secondi; amp e' il picco del suono"""
    from scipy.signal import lfilter
    n = int(SR*dur); t = np.arange(n)/SR
    out = np.zeros(n)
    def passabasso(x, fc):
        a = np.exp(-2*np.pi*fc/SR)
        return lfilter([1 - a], [1, -a], x)
    for c, forza in ((0.00, 1.00), (0.17, 0.70), (0.37, 0.85), (0.55, 0.60)):
        c = max(0.0, c + 0.01*rng.standard_normal())
        i0 = int(c*SR); m = n - i0; tt = np.arange(m)/SR
        f = 55.0 + 40.0*np.exp(-tt/0.05)                                    # il tonfo che scende
        tonfo = np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt/0.12)
        soffio = passabasso(passabasso(rng.standard_normal(m), 700.0), 700.0)*np.exp(-tt/0.18)
        soffio /= np.max(np.abs(soffio)) + 1e-12
        botto = (0.55*tonfo + 0.45*soffio)*np.minimum(1.0, tt/0.004)
        eco = np.zeros(m); k = int(0.12*SR)
        if k < m: eco[k:] = 0.35*passabasso(botto[:m - k], 400.0)
        out[i0:] += forza*(botto + eco)
    crepitio = np.zeros(n)
    for c in (0.26, 0.62):                                                  # il crepitio lontano
        for _ in range(7):
            i0 = int((c + 0.12*rng.random())*SR)
            if i0 >= n: continue
            kk = min(n - i0, int(0.003*SR))
            crepitio[i0:i0 + kk] += (0.5 + 0.5*rng.random())*rng.standard_normal(kk)*np.exp(-np.arange(kk)/(0.0006*SR))
    out += 0.06*passabasso(crepitio, 2500.0)/(np.max(np.abs(passabasso(crepitio, 2500.0))) + 1e-12)*np.max(np.abs(out))
    out *= np.clip((dur - t)/coda, 0.0, 1.0)
    return amp * out / (np.max(np.abs(out)) + 1e-12)

def accordo(freqs, amps):
    y = np.zeros(N)
    for f, a in zip(freqs, amps):
        for d in (-0.5, 0.5):
            y += a*np.sin(2*np.pi*(f+d)*t_all)
    return y
re_ = accordo((146.83, 220.00, 369.99), (.020, .015, .011))
sol = accordo((196.00, 293.66, 493.88), (.018, .014, .010))
x = np.clip((t_all - SALTO) / SALTO_DUR, 0, 1); x = x*x*(3 - 2*x)
pad = re_*(1 - x) + sol*x
env = np.minimum(1, t_all/0.6) * np.clip((DUR - t_all)/0.8, 0, 1)
pad *= env * (0.85 + 0.15*np.sin(2*np.pi*0.25*t_all))
L += pad; R += pad

add(click(), 0.02, pan=-0.2)                                        # il registratore parte
for k, s in enumerate((0.0, 1.30, 2.90, 4.50)):                     # righe del messaggio
    p = 0.18 if k % 2 == 0 else -0.18
    add(pluck(587.33), s + 0.05, pan=p); add(pluck(880.00), s + 0.125, pan=p)
add(soffio(1.9), SALTO - 0.25, pan=0.0)                             # il salto
tempi = [SALTO + u*SALTO_DUR for u in bezier_tempi(ANNI)]           # i tic con la curva dell'animazione, diradati
tenuti = [tempi[0]]
for x in tempi[1:-1]:
    if x - tenuti[-1] >= DISTANZA_MIN: tenuti.append(x)
if tempi[-1] - tenuti[-1] < DISTANZA_MIN: tenuti[-1] = tempi[-1]
else: tenuti.append(tempi[-1])
for j, x in enumerate(tenuti):
    add(tic(amp=0.030 + 0.006*np.sin(np.pi*j/(len(tenuti)-1))), x, pan=(-0.25 if j % 2 == 0 else 0.25))
add(pluck(783.99, amp=0.10, tau=0.6, dur=1.8), SALTO + SALTO_DUR + 0.02, pan=0.0)   # l'arrivo, in Sol
for k, s in enumerate((7.70, 9.20, 10.40, 11.60)):                  # righe della risposta: stesse note, con eco
    p = -0.18 if k % 2 == 0 else 0.18
    for ritardo, g in ((0.0, 1.0), (0.21, 0.38), (0.42, 0.15)):
        add(pluck(587.33, amp=0.15*g), s + 0.05 + ritardo, pan=p*(1 - ritardo*2))
        add(pluck(880.00, amp=0.15*g), s + 0.125 + ritardo, pan=p*(1 - ritardo*2))
for s in (1.30, 9.20):                                               # i botti lontani, sulla seconda riga
    add(botti_lontani(amp=AMP_BOTTI), s + 0.42, pan=0.15)
for j, f in enumerate((146.83, 220.00, 293.66, 369.99, 440.00)):    # cartello: l'arpeggio della serie
    add(pluck(f, amp=0.11, tau=1.1, dur=2.4), 13.50 + j*0.045, pan=(-0.3 + j*0.15))

st = np.stack([L, R], axis=1); st /= np.max(np.abs(st)) / 0.70
wavfile.write("/home/claude/nxty/demo/audio_1231.wav", SR, (st*32767).astype(np.int16))
print("audio ok", DUR, "s, tic tenuti", len(tenuti), "su", ANNI, "- distanza minima",
      round(min(b - a for a, b in zip(tenuti, tenuti[1:]))*1000, 1), "ms")
