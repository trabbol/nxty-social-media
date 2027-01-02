#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audio ORIGINALE del reel 4/1 "Il vocale della nonna" ep. 29, generato qui senza brani di terzi.
Stesso tema della serie: pad in Re maggiore, clic di play, due note che salgono sulle righe parlate,
arpeggio sul cartello. Su [il cassetto che si apre, il sacchetto fra le maglie] il pad si abbassa e si sente la lavanda
messa nel cassetto: il cassetto di legno che si apre (il legno che scorre sulle guide a scatti irregolari, la cassa che
risuona appena e un tonfo sordo quando la mano lo ferma), la mano che prende il sacchetto (stoffa e qualche crepitio),
due strette del sacchetto fra le dita (il cotone che si stringe e la lavanda secca che scricchiola dentro, una pioggia di
crepitii minimi piu' fitti al centro della stretta), il sacchetto posato in fondo sulle maglie (un tonfo morbido), il
secondo sacchetto preso, stretto due volte e posato sopra, la mano che liscia la maglia (due fruscii scuri di lana), il
cassetto spinto dentro (il legno che scorre, piu' svelto), il colpo del cassetto che si chiude (il mobile che risuona, con
un piccolo rimbalzo) e la maniglia di ottone che ricade (due tic di metallo). Come le barre della forma d'onda «cassetto e
lavanda». Suono mai usato nella serie. Mai suoni presi da altri. Tempi = reel_0104.py."""
import numpy as np
from scipy.io import wavfile
SR, DUR = 48000, 11.8
AMP = {"cassetto": 0.0675, "lavanda": 0.0540, "posato": 0.0450, "maglia": 0.0360, "colpo": 0.1440, "maniglia": 0.0270}
N = int(SR * DUR); t_all = np.arange(N) / SR
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(104)

def add(sig, start_s, pan=0.0):
    i0 = int(start_s * SR); i1 = min(N, i0 + len(sig))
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

def clink(amp=0.05):
    t = np.arange(int(SR*0.35)) / SR
    y = sum(a*np.sin(2*np.pi*f*t) for f, a in ((1870, 1.0), (2655, .6), (3310, .45), (4790, .25)))
    return amp * y * np.exp(-t/0.06) * np.minimum(1, t/0.002)

def brusio(dur=1.45, amp=0.045):
    """voce di televisore lontano: banda 300-3000 Hz, inviluppo a 4-6 sillabe al secondo"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    z = np.convolve(z, np.ones(8)/8, mode="same") - np.convolve(z, np.ones(80)/80, mode="same")
    sill = np.zeros(n); k = 0
    while k < n:
        lung = int(SR*rng.uniform(0.11, 0.24)); pausa = int(SR*rng.uniform(0.03, 0.09))
        seg = np.sin(np.pi*np.arange(min(lung, n-k))/max(1, lung))**1.5
        sill[k:k+len(seg)] = seg * rng.uniform(0.6, 1.0); k += lung + pausa
    env = np.minimum(1, t/0.08) * np.minimum(1, (dur-t)/0.12)
    return amp * z * sill * env

def forchetta(amp=0.03):
    """un colpo di forchetta sulla ciotola: ceramica acuta che si spegne subito, piu' un filo di rumore"""
    n = int(SR*0.09); t = np.arange(n)/SR
    y = sum(a*np.sin(2*np.pi*f*t) for f, a in ((2310, 1.0), (3170, .55), (4420, .3)))
    z = rng.standard_normal(n)
    z = np.convolve(z, np.ones(3)/3, mode="same") - np.convolve(z, np.ones(20)/20, mode="same")
    return amp * (y * np.exp(-t/0.012) + 0.35 * z * np.exp(-t/0.006)) * np.minimum(1, t/0.0015)

def fruscio(dur=0.13, amp=0.04):
    """dito che scorre una foto sul vetro: rumore che passa da scuro a chiaro, inviluppo morbido"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 200)
    scuro = (np.convolve(z, np.ones(10)/10, mode="same") - np.convolve(z, np.ones(90)/90, mode="same"))[100:100+n]
    chiaro = (np.convolve(z, np.ones(3)/3, mode="same") - np.convolve(z, np.ones(24)/24, mode="same"))[100:100+n]
    w = t / dur
    return amp * ((1-w)*scuro + w*chiaro*0.8) * np.sin(np.pi*t/dur)**2

def tocco(amp=0.06):
    n = int(SR*0.02); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    z = np.convolve(z, np.ones(4)/4, mode="same") - np.convolve(z, np.ones(30)/30, mode="same")
    return amp * z * np.exp(-t/0.004)

def respiro(dur=0.85, amp=0.05):
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    z = np.convolve(z, np.ones(12)/12, mode="same") - np.convolve(z, np.ones(120)/120, mode="same")
    env = np.sin(np.pi * t / dur) ** 2
    return amp * z * env

def ferro(amp=0.05, f1=3300.0, f2=5150.0):
    """un tocco dei ferri da maglia: due risonanze chiare che si spengono in due o tre millesimi, piu' un filo di rumore"""
    n = int(SR*0.022); t = np.arange(n)/SR
    y = 0.65*np.sin(2*np.pi*f1*t)*np.exp(-t/0.0022) + 0.35*np.sin(2*np.pi*f2*t + 0.7)*np.exp(-t/0.0015)
    z = rng.standard_normal(n)
    z = np.convolve(z, np.ones(2)/2, mode="same") - np.convolve(z, np.ones(10)/10, mode="same")
    return amp * (y + 0.25*z*np.exp(-t/0.0008)) * np.minimum(1, t/0.0004)

def scatto(amp=0.05):
    """uno scatto della chiavetta del carillon: rumore chiaro brevissimo con una risonanza metallica a 4,1 kHz"""
    n = int(SR*0.018); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    z = np.convolve(z, np.ones(2)/2, mode="same") - np.convolve(z, np.ones(8)/8, mode="same")
    y = np.sin(2*np.pi*4100*t)*np.exp(-t/0.0018)
    return amp * (0.55*z*np.exp(-t/0.0012) + 0.45*y) * np.minimum(1, t/0.0003)

def lamella(f, amp=0.05, dur=0.9):
    """una nota del carillon: lamella metallica, fondamentale con due armonici inarmonici (5,4 e 8,9) brevissimi"""
    t = np.arange(int(SR*dur)) / SR
    y = (np.sin(2*np.pi*f*t)*np.exp(-t/0.32) + 0.22*np.sin(2*np.pi*f*5.4*t)*np.exp(-t/0.03)
         + 0.08*np.sin(2*np.pi*f*8.9*t)*np.exp(-t/0.012))
    return amp * y * np.minimum(1, t/0.0015)

def lana(dur=0.13, amp=0.03):
    """la lana tirata dal gomitolo: rumore morbido (banda media), inviluppo a campana con un leggero tremolio"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 200)
    z = (np.convolve(z, np.ones(6)/6, mode="same") - np.convolve(z, np.ones(40)/40, mode="same"))[100:100+n]
    env = np.sin(np.pi*t/dur)**2 * (0.8 + 0.2*np.sin(2*np.pi*31*t))
    return amp * z * env

def scoppio(amp=0.06):
    """uno scoppio di castagna nella padella: schiocco secco (rumore chiaro brevissimo), un colpo sordo sotto e due
    crepitii che seguono"""
    n = int(SR*0.12); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    hi = np.convolve(z, np.ones(2)/2, mode="same") - np.convolve(z, np.ones(14)/14, mode="same")
    y = 0.75*hi*np.exp(-t/0.0035) + 0.5*np.sin(2*np.pi*170*t)*np.exp(-t/0.018)
    for d, a in ((0.028, 0.35), (0.061, 0.2)):
        i = int(d*SR); m = int(SR*0.006)
        y[i:i+m] += a * hi[:m] * np.exp(-np.arange(m)/SR/0.0015)
    return amp * y * np.minimum(1, t/0.0003)

def rotola(amp=0.02):
    """una castagna che rotola e batte sulla padella di ferro: clic corto con due risonanze metalliche"""
    n = int(SR*0.03); t = np.arange(n)/SR
    f1, f2 = rng.uniform(1700, 2100), rng.uniform(2800, 3300)
    y = 0.6*np.sin(2*np.pi*f1*t)*np.exp(-t/0.006) + 0.4*np.sin(2*np.pi*f2*t)*np.exp(-t/0.004)
    z = rng.standard_normal(n)
    z = np.convolve(z, np.ones(3)/3, mode="same") - np.convolve(z, np.ones(16)/16, mode="same")
    return amp * (y + 0.4*z*np.exp(-t/0.002)) * np.minimum(1, t/0.0005)

def crepitio(dur, amp=0.008):
    """il fuoco sotto la padella: tanti crepitii minuscoli a caso, circa trenta al secondo"""
    n = int(SR*dur); out = np.zeros(n)
    k = int(rng.exponential(SR/30))
    while k < n - 300:
        m = 200; tt = np.arange(m)/SR
        z = rng.standard_normal(m)
        z = np.convolve(z, np.ones(2)/2, mode="same") - np.convolve(z, np.ones(10)/10, mode="same")
        out[k:k+m] += rng.uniform(0.4, 1.0) * z * np.exp(-tt/0.0008)
        k += int(rng.exponential(SR/30)) + 1
    tt = np.arange(n)/SR
    return amp * out * np.minimum(1, tt/0.08) * np.minimum(1, (dur-tt)/0.1)

def scossa(inizio, colpi=14, amp=0.02, swoosh=0.010):
    """la padella scossa una volta: le castagne che rotolano (colpi fitti al centro) e il fruscio basso del ferro"""
    dur = 0.17
    for s in np.sort(rng.uniform(0, dur - 0.02, colpi)):
        add(rotola(amp=amp * (0.55 + 0.45*np.sin(np.pi*s/dur))), inizio + s, pan=rng.uniform(-0.15, 0.25))
    n = int(SR*dur); tt = np.arange(n)/SR
    z = rng.standard_normal(n)
    z = np.convolve(z, np.ones(14)/14, mode="same") - np.convolve(z, np.ones(110)/110, mode="same")
    add(swoosh * z * np.sin(np.pi*tt/dur)**2, inizio, pan=0.05)

def interruttore(amp=0.08):
    """lo scatto dell'interruttore della macchinetta: clac di plastica (rumore medio di pochi millesimi), un tonfo corto
    a 240 Hz e il rimbalzo della levetta"""
    n = int(SR*0.045); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    z = np.convolve(z, np.ones(4)/4, mode="same") - np.convolve(z, np.ones(26)/26, mode="same")
    y = 0.75*z*np.exp(-t/0.0022) + 0.40*np.sin(2*np.pi*240*t)*np.exp(-t/0.008)
    i = int(0.011*SR); m = int(0.004*SR)
    y[i:i+m] += 0.30*z[:m]*np.exp(-np.arange(m)/SR/0.0012)
    return amp * y * np.minimum(1, t/0.0003)

def motorino(dur, amp=0.03, f=208.0, su=0.14, giu=0.16):
    """il motorino della macchinetta: ronzio con le armoniche che calano, che parte da fermo (in su secondi arriva a
    f Hz), gira con un filo di ruvidita' e il fruscio delle spazzole, e si ferma (in giu secondi); piu' forte quando gira
    piu' veloce"""
    n = int(SR*dur); t = np.arange(n)/SR
    v = np.ones(n)
    a = t < su; v[a] = 0.2 + 0.8*np.sin(np.pi/2*t[a]/su)
    b = t > dur - giu; v[b] = 0.2 + 0.8*np.sin(np.pi/2*(dur - t[b])/giu)
    ph = 2*np.pi*np.cumsum(f*v)/SR
    y = sum(c*np.sin(k*ph + 0.4*k) for k, c in ((1, 1.0), (2, .62), (3, .40), (4, .26), (5, .16), (6, .10), (8, .05)))
    r = rng.standard_normal(n)
    r = np.convolve(r, np.ones(240)/240, mode="same"); r /= np.max(np.abs(r)) + 1e-9
    sp = rng.standard_normal(n)
    sp = np.convolve(sp, np.ones(6)/6, mode="same") - np.convolve(sp, np.ones(60)/60, mode="same")
    env = v**1.6 * np.minimum(1, t/0.01) * np.minimum(1, (dur - t)/0.02)
    return amp * (y*(1 + 0.18*r) + 0.35*sp) * env

def fresa(dur, profilo, amp=0.03, f=3100.0):
    """la fresa che taglia la chiave: il fischio dei denti della fresa (f Hz, con l'armonica e un anello metallico
    inarmonico, un filo tremolante) sopra un rumore chiaro di limatura; l'intensita' segue il profilo dei denti della
    chiave: a ogni dente la fresa morde (piu' forte e un poco piu' grave) e poi scorre"""
    n = int(SR*dur); t = np.arange(n)/SR
    k = len(profilo); h = np.array(profilo, float) / max(profilo)
    hv = np.interp(t/dur*k, np.arange(k) + 0.5, h)
    j = rng.standard_normal(n); j = np.convolve(j, np.ones(480)/480, mode="same"); j /= np.max(np.abs(j)) + 1e-9
    fi = f*(1 - 0.045*hv + 0.012*j)
    ph = 2*np.pi*np.cumsum(fi)/SR
    fischio = np.sin(ph) + 0.35*np.sin(2*ph + 0.5) + 0.30*np.sin(1.47*ph + 1.3)
    z = rng.standard_normal(n)
    lima = np.convolve(z, np.ones(3)/3, mode="same") - np.convolve(z, np.ones(14)/14, mode="same")
    env = (0.18 + 0.82*hv**1.3) * np.minimum(1, t/0.015) * np.minimum(1, (dur - t)/0.03)
    return amp * (0.45*fischio*(0.4 + 0.6*hv) + 1.0*lima) * env

def spazzola(dur, amp=0.02):
    """la spazzola che toglie le bave ai denti: fruscio fitto e morbido (banda media e alta) con il tremolio delle
    setole a 38 Hz"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 400)
    z = (np.convolve(z, np.ones(3)/3, mode="same") - np.convolve(z, np.ones(30)/30, mode="same"))[200:200+n]
    env = np.sin(np.pi*t/dur)**1.2 * (0.72 + 0.28*np.sin(2*np.pi*38*t))
    return amp * z * env

def colpo(amp=0.06, k=1.0):
    """un colpo del cucchiaio sul bordo del coperchio di latta: schiocco metallico brevissimo, quattro risonanze del
    coperchio smorzate dalla guarnizione (k sposta un poco l'altezza: il colpo cade ogni volta in un punto diverso del
    bordo), il tonfo sordo del vetro pieno di sugo e un filo di squillo del cucchiaio"""
    n = int(SR*0.16); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    z = np.convolve(z, np.ones(2)/2, mode="same") - np.convolve(z, np.ones(9)/9, mode="same")
    lat = sum(a*np.sin(2*np.pi*f*k*t + ph)*np.exp(-t/d) for f, a, d, ph in
              ((1460, 1.0, 0.020, 0.0), (2930, .55, 0.014, 0.9), (4610, .32, 0.009, 1.7), (6840, .18, 0.006, 2.3)))
    vetro = np.sin(2*np.pi*410*t)*np.exp(-t/0.018)
    cucchiaio = np.sin(2*np.pi*3260*t + 0.4)*np.exp(-t/0.09)
    y = 0.55*z*np.exp(-t/0.0012) + 0.60*lat + 0.45*vetro + 0.06*cucchiaio
    return amp * y * np.minimum(1, t/0.0002)

def leva(dur=0.16, amp=0.012):
    """il cucchiaio che fa leva sotto il bordo del coperchio: sfregamento di metallo su metallo a scatti (attrito che si
    attacca e si stacca, circa 150 scatti al secondo) con la risonanza chiara del coperchio, sempre piu' forte"""
    n = int(SR*dur); t = np.arange(n)/SR
    out = np.zeros(n)
    k = 0
    while k < n - 240:
        m = 200; tt = np.arange(m)/SR
        z = rng.standard_normal(m)
        z = np.convolve(z, np.ones(2)/2, mode="same") - np.convolve(z, np.ones(7)/7, mode="same")
        g = z*np.exp(-tt/0.0009) + 0.5*np.sin(2*np.pi*rng.uniform(2800, 3400)*tt)*np.exp(-tt/0.0025)
        out[k:k+m] += rng.uniform(0.5, 1.0) * g
        k += int(SR/rng.uniform(120, 180))
    env = (0.35 + 0.65*t/dur) * np.minimum(1, t/0.01) * np.minimum(1, (dur - t)/0.012)
    return amp * out * env

def toc(amp=0.07):
    """il toc del coperchio che cede: lo scatto del bottone del sottovuoto (schiocco chiaro e una risonanza di latta a
    1,25 kHz che si spegne subito) e il corpo piu' basso del coperchio che si flette"""
    n = int(SR*0.09); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    z = np.convolve(z, np.ones(2)/2, mode="same") - np.convolve(z, np.ones(12)/12, mode="same")
    y = (0.70*z*np.exp(-t/0.0016) + 0.85*np.sin(2*np.pi*1250*t)*np.exp(-t/0.010)
         + 0.30*np.sin(2*np.pi*2710*t + 0.6)*np.exp(-t/0.006) + 0.55*np.sin(2*np.pi*330*t)*np.exp(-t/0.016))
    return amp * y * np.minimum(1, t/0.0002)

def soffio(dur=0.09, amp=0.016):
    """l'aria che entra nel barattolo quando cede il sottovuoto: un soffio chiaro (rumore alto) che parte di colpo e si
    spegne in pochi centesimi"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 200)
    z = (z[1:] - z[:-1])[100:100+n]
    z = np.convolve(z, np.ones(2)/2, mode="same")
    return amp * z * np.exp(-t/0.022) * np.minimum(1, t/0.002)

def giro(dur=0.20, amp=0.016):
    """il coperchio che gira sul filetto del vetro: attrito a grani irregolari (da 35 a 70 al secondo, ognuno uno
    sfregamento metallico di pochi millesimi) con un filo di risonanza del vetro, forte all'inizio e poi piu' leggero"""
    n = int(SR*dur); t = np.arange(n)/SR
    out = np.zeros(n)
    k = int(SR*0.004)
    while k < n - 400:
        m = int(SR*rng.uniform(0.003, 0.007)); tt = np.arange(m)/SR
        z = rng.standard_normal(m)
        z = np.convolve(z, np.ones(3)/3, mode="same") - np.convolve(z, np.ones(16)/16, mode="same")
        g = z*np.sin(np.pi*tt/(m/SR)) + 0.25*np.sin(2*np.pi*640*tt)*np.exp(-tt/0.004)
        out[k:k+m] += rng.uniform(0.5, 1.0) * g
        k += int(SR/rng.uniform(35, 70))
    env = (1.0 - 0.6*t/dur) * np.minimum(1, t/0.008) * np.minimum(1, (dur - t)/0.02)
    return amp * out * env

def posato(amp=0.05):
    """il barattolo posato sul tavolo di legno: tonfo basso a 120 Hz, il legno a 260 Hz e due risonanze corte del vetro"""
    n = int(SR*0.12); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    z = np.convolve(z, np.ones(5)/5, mode="same") - np.convolve(z, np.ones(40)/40, mode="same")
    y = (0.80*np.sin(2*np.pi*120*t)*np.exp(-t/0.020) + 0.45*np.sin(2*np.pi*260*t)*np.exp(-t/0.012)
         + 0.25*np.sin(2*np.pi*1050*t)*np.exp(-t/0.008) + 0.12*np.sin(2*np.pi*2340*t + 0.8)*np.exp(-t/0.005)
         + 0.35*z*np.exp(-t/0.002))
    return amp * y * np.minimum(1, t/0.0008)

def pedale(amp=0.05):
    """il pedale della macchina da cucire premuto: il tonfo morbido della scarpa sulla plastica (140 Hz, con un poco di
    310 Hz) e, nove millesimi dopo, lo scatto del reostato sotto (rumore medio di due millesimi e una risonanza di
    plastica a 1,9 kHz)"""
    n = int(SR*0.07); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    mid = np.convolve(z, np.ones(4)/4, mode="same") - np.convolve(z, np.ones(30)/30, mode="same")
    y = 0.85*np.sin(2*np.pi*140*t)*np.exp(-t/0.016) + 0.30*np.sin(2*np.pi*310*t + 0.4)*np.exp(-t/0.008)
    i = int(0.009*SR); m = n - i; tt = np.arange(m)/SR
    y[i:] += 0.45*mid[:m]*np.exp(-tt/0.002) + 0.30*np.sin(2*np.pi*1900*tt)*np.exp(-tt/0.004)
    return amp * y * np.minimum(1, t/0.002)

def motore(dur, vel, amp=0.03, f=95.0):
    """il motore della macchina da cucire: ronzio a f Hz con le armoniche e il sibilo della cinghia (7,3 volte f), che
    segue il pedale (vel: punti (secondi, velocita' da 0 a 1): da fermo prende i giri, a meta' pedale gira piu' basso e
    piu' piano), con un filo di fruscio delle spazzole"""
    n = int(SR*dur); t = np.arange(n)/SR
    ts, vs = zip(*vel); v = np.interp(t, ts, vs)
    ph = 2*np.pi*np.cumsum(f*np.maximum(v, 0.12))/SR
    y = sum(c*np.sin(k*ph + 0.3*k) for k, c in ((1, 1.0), (2, .70), (3, .48), (4, .30), (5, .18), (6, .12), (8, .06)))
    cinghia = np.sin(7.3*ph + 0.2)
    sp = rng.standard_normal(n)
    sp = np.convolve(sp, np.ones(5)/5, mode="same") - np.convolve(sp, np.ones(50)/50, mode="same")
    env = v**1.5 * np.minimum(1, t/0.008) * np.minimum(1, (dur - t)/0.015)
    return amp * (y + 0.18*cinghia + 0.30*sp) * env

def punto(amp=0.05, k=1.0):
    """un punto della macchina da cucire: il tic dell'ago che scende (due risonanze metalliche chiare di due o tre
    millesimi), il colpo della barra dell'ago a 760 Hz, il tuc sordo dell'ago nella stoffa e, 22 millesimi dopo, il tic
    piu' leggero del crochet che prende il filo (k sposta un poco l'altezza: nessun punto uguale all'altro)"""
    n = int(SR*0.06); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    hi = np.convolve(z, np.ones(2)/2, mode="same") - np.convolve(z, np.ones(10)/10, mode="same")
    mid = np.convolve(z, np.ones(6)/6, mode="same") - np.convolve(z, np.ones(48)/48, mode="same")
    tic = 0.7*np.sin(2*np.pi*3850*k*t)*np.exp(-t/0.0026) + 0.3*np.sin(2*np.pi*5470*k*t + 0.6)*np.exp(-t/0.0016)
    barra = np.sin(2*np.pi*760*k*t)*np.exp(-t/0.009) + 0.4*np.sin(2*np.pi*1310*k*t + 0.3)*np.exp(-t/0.005)
    y = 0.45*hi*np.exp(-t/0.0009) + 0.55*tic + 0.55*barra + 0.30*mid*np.exp(-t/0.004)
    i = int(0.022*SR); m = n - i; tt = np.arange(m)/SR
    y[i:] += 0.35*(np.sin(2*np.pi*2960*k*tt + 1.1)*np.exp(-tt/0.002) + 0.5*hi[:m]*np.exp(-tt/0.0008))
    return amp * y * np.minimum(1, t/0.0003)

def piedino(amp=0.05, su=True):
    """la leva del piedino premistoffa: un clac di metallo (rumore chiaro di un millesimo e mezzo, risonanze a 2,2 e
    3,6 kHz); quando la leva scende il clac e' piu' basso e piu' sordo, con il piedino che batte sulla placca (290 Hz)"""
    n = int(SR*0.05); t = np.arange(n)/SR
    k = 1.0 if su else 0.84
    z = rng.standard_normal(n)
    hi = np.convolve(z, np.ones(2)/2, mode="same") - np.convolve(z, np.ones(12)/12, mode="same")
    y = (0.60*hi*np.exp(-t/0.0015) + 0.50*np.sin(2*np.pi*2200*k*t)*np.exp(-t/0.006)
         + 0.30*np.sin(2*np.pi*3600*k*t + 0.7)*np.exp(-t/0.004)
         + (0.15 if su else 0.45)*np.sin(2*np.pi*290*t)*np.exp(-t/0.012))
    return amp * y * np.minimum(1, t/0.0003)

def stoffa(dur=0.06, amp=0.02):
    """la stoffa girata sotto l'ago: fruscio morbido di tessuto (rumore di banda media e bassa) che sale e scende, con
    la trama che gratta un poco (tremolio a 47 Hz)"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 200)
    z = (np.convolve(z, np.ones(7)/7, mode="same") - np.convolve(z, np.ones(70)/70, mode="same"))[100:100+n]
    env = np.sin(np.pi*t/dur)**2 * (0.75 + 0.25*np.sin(2*np.pi*47*t))
    return amp * z * env

def strappo(amp=0.05):
    """il filo strappato a mano, niente forbici: il filo che si tende (un sibilo chiarissimo che cresce in 18 millesimi)
    e lo schiocco secco quando si rompe, con un filo di risonanza a 5,2 kHz"""
    n = int(SR*0.045); t = np.arange(n)/SR
    z = rng.standard_normal(n + 201)
    hi = (z[1:] - z[:-1])[100:100+n]
    i = int(0.018*SR)
    tende = np.zeros(n); tende[:i] = 0.18*hi[:i]*(t[:i]/0.018)**2
    tt = np.maximum(t - 0.018, 0)
    rompe = (t >= 0.018)*(0.80*hi*np.exp(-tt/0.0008) + 0.35*np.sin(2*np.pi*5200*tt)*np.exp(-tt/0.0014))
    return amp * (tende + rompe)

def legnetto(amp=0.05, k=1.0):
    """un numero della tombola (un cilindretto di legno) che batte contro gli altri nel sacchetto: un clic secco di legno
    (due risonanze chiare a 2,35 e 3,8 kHz di quattro e due millesimi e mezzo, il corpo a 1,15 kHz di sei millesimi) e un
    granello di rumore all'attacco; k sposta l'altezza: nessun numero suona uguale all'altro"""
    n = int(SR*0.03); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    hi = np.convolve(z, np.ones(3)/3, mode="same") - np.convolve(z, np.ones(24)/24, mode="same")
    y = (0.75*np.sin(2*np.pi*2350*k*t)*np.exp(-t/0.004) + 0.45*np.sin(2*np.pi*3800*k*t + 0.6)*np.exp(-t/0.0025)
         + 0.55*np.sin(2*np.pi*1150*k*t + 0.3)*np.exp(-t/0.006) + 0.6*hi*np.exp(-t/0.0006))
    return amp * y * np.minimum(1, t/0.0003)

def sacco(dur=0.2, amp=0.012):
    """il sacchetto di stoffa della tombola mosso in mano: un fruscio di tela (rumore fra 0,8 e 6 kHz circa) con piccole
    onde lente, come le pieghe che si spostano"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 200)
    band = (np.convolve(z, np.ones(4)/4, mode="same") - np.convolve(z, np.ones(30)/30, mode="same"))[100:100+n]
    ond = 0.55 + 0.45*np.abs(np.sin(2*np.pi*rng.uniform(7, 11)*t + rng.uniform(0, 3)))
    env = np.minimum(1, t/0.02) * np.minimum(1, (dur - t)/0.04)
    return amp * band * ond * env

def numero_posato(amp=0.06, k=1.0):
    """un numero pescato e posato sul tavolo: il toc del cilindretto di legno sul legno del tavolo (1,05 e 2,6 kHz, di
    diciotto e otto millesimi), il tonfo sordo del tavolo a 190 Hz e un clic d'attacco"""
    n = int(SR*0.12); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    hi = np.convolve(z, np.ones(3)/3, mode="same") - np.convolve(z, np.ones(20)/20, mode="same")
    y = (0.80*np.sin(2*np.pi*1050*k*t)*np.exp(-t/0.018) + 0.45*np.sin(2*np.pi*2600*k*t + 0.5)*np.exp(-t/0.008)
         + 0.50*np.sin(2*np.pi*190*t)*np.exp(-t/0.015) + 0.5*hi*np.exp(-t/0.0008))
    return amp * y * np.minimum(1, t/0.0004)

def grappolo(inizio, g, n=6, amp=0.05):
    """una scossa del sacchetto: i numeri che battono fra loro, un grappolo di n clic in 45 millesimi, piu' forti al centro"""
    for c in range(n):
        dt = rng.uniform(0, 0.045)
        a = amp * g * rng.uniform(0.45, 1.0) * (1 - 0.5*abs(dt - 0.0225)/0.0225)
        add(legnetto(amp=a, k=rng.uniform(0.85, 1.2)), inizio + dt, pan=rng.uniform(-0.15, 0.25))

def lenzuolo_schiocco(amp=0.06, k=1.0):
    """lo schiocco del lenzuolo sbattuto: la tela che si tende di colpo; un colpo d'aria sordo (150 Hz e rumore sotto i
    300 Hz, una trentina di millesimi), il crack della stoffa a banda larga (rumore fra 0,5 e 6 kHz che si spegne in 25
    millesimi) e una coda di fruscio che si apre (120 millesimi); k sposta l'altezza del colpo"""
    n = int(SR*0.22); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    band = np.convolve(z, np.ones(3)/3, mode="same") - np.convolve(z, np.ones(40)/40, mode="same")
    low = np.convolve(rng.standard_normal(n), np.ones(60)/60, mode="same")
    y = (band*np.exp(-t/0.025) + 0.9*np.sin(2*np.pi*150*k*t)*np.exp(-t/0.03) + 2.5*low*np.exp(-t/0.04)
         + 0.35*band*np.exp(-t/0.12)*np.minimum(1, t/0.01))
    return amp * y * np.minimum(1, t/0.0015)

def flanella_fruscio(dur=0.2, amp=0.012):
    """il fruscio morbido della flanella che scorre fra le mani: rumore piu' basso e piu' tondo della tela del sacchetto
    (fra 0,3 e 3 kHz circa) con un respiro lento"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 400)
    band = (np.convolve(z, np.ones(8)/8, mode="same") - np.convolve(z, np.ones(80)/80, mode="same"))[200:200+n]
    ond = 0.6 + 0.4*np.sin(2*np.pi*rng.uniform(3, 5)*t + rng.uniform(0, 3))
    env = np.minimum(1, t/0.03) * np.minimum(1, (dur - t)/0.05)
    return amp * band * ond * env

def mani_angoli(amp=0.03):
    """le mani che trovano gli angoli: un piccolo tocco di stoffa (rumore breve fra 1 e 4 kHz, una dozzina di millesimi)"""
    n = int(SR*0.05); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    band = np.convolve(z, np.ones(4)/4, mode="same") - np.convolve(z, np.ones(16)/16, mode="same")
    return amp * band * np.exp(-t/0.012) * np.minimum(1, t/0.001)

def lisciata_mano(dur=0.25, amp=0.01):
    """la mano che liscia il lenzuolo piegato: un fruscio lungo e piano che sale e scende"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 200)
    band = (np.convolve(z, np.ones(5)/5, mode="same") - np.convolve(z, np.ones(50)/50, mode="same"))[100:100+n]
    return amp * band * np.sin(np.pi*t/dur)**2

def pila_posata(amp=0.05):
    """il lenzuolo piegato posato sulla pila: un tonfo morbido (110 Hz e rumore basso, una cinquantina di millesimi) e un
    soffio di stoffa"""
    n = int(SR*0.16); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    low = np.convolve(z, np.ones(40)/40, mode="same")
    band = np.convolve(z, np.ones(4)/4, mode="same") - np.convolve(z, np.ones(30)/30, mode="same")
    y = 0.9*np.sin(2*np.pi*110*t)*np.exp(-t/0.05) + 3.0*low*np.exp(-t/0.06) + 0.4*band*np.exp(-t/0.03)
    return amp * y * np.minimum(1, t/0.003)

def carta_sacchetto(dur=0.2, amp=0.02, densita=260):
    """la carta del sacchetto che si apre, si fruga o si piega: tanti piccoli scricchiolii secchi (scatti di 1-3 millesimi,
    solo la parte alta, sopra i 3 kHz circa), a caso, circa `densita` al secondo, sopra un soffio sottile e chiaro: e' il
    suono della carta, non quello della stoffa"""
    n = int(SR*dur); t = np.arange(n)/SR
    y = np.zeros(n)
    for s in rng.integers(0, max(1, n - int(SR*0.004)), size=max(1, int(densita*dur))):
        m = int(SR*rng.uniform(0.001, 0.003)); z = rng.standard_normal(m)
        hp = z - np.convolve(z, np.ones(6)/6, mode="same")
        y[s:s+m] += rng.uniform(0.3, 1.0) * hp * np.exp(-np.arange(m)/(SR*0.0008))
    z = rng.standard_normal(n + 200)
    soffio = (z - np.convolve(z, np.ones(10)/10, mode="same"))[100:100+n]
    env = np.minimum(1, t/0.01) * np.minimum(1, (dur - t)/0.02)
    return amp * (y + 0.15*soffio) * env

def arancia_giu(amp=0.05, k=1.0):
    """un'arancia posata sul tavolo di legno: un tonfo tondo e corto (210 Hz che scende un poco, una trentina di
    millesimi), la buccia che tocca il legno (un colpetto smorzato fra 0,4 e 2 kHz circa) e un secondo tocco piu' piano,
    dopo 50-70 millesimi, quando si assesta; k sposta l'altezza del tonfo"""
    n = int(SR*0.22); t = np.arange(n)/SR
    f = 210*k*(1 - 0.12*np.minimum(1, t/0.05))
    fase = 2*np.pi*np.cumsum(f)/SR
    z = rng.standard_normal(n)
    mid = np.convolve(z, np.ones(12)/12, mode="same") - np.convolve(z, np.ones(60)/60, mode="same")
    y = np.sin(fase)*np.exp(-t/0.028) + 1.4*mid*np.exp(-t/0.007)
    d = int(SR*rng.uniform(0.05, 0.07))
    y[d:] += 0.25*(np.sin(fase[:n-d])*np.exp(-t[:n-d]/0.02) + mid[:n-d]*np.exp(-t[:n-d]/0.005))
    return amp * y * np.minimum(1, t/0.0015)

def mano_buccia(dur=0.18, amp=0.01):
    """l'arancia pesata in mano: la buccia che gira fra le dita, un fruscio piccolo e opaco (fra 0,8 e 3 kHz circa) che va
    e viene due volte"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 200)
    band = (np.convolve(z, np.ones(6)/6, mode="same") - np.convolve(z, np.ones(30)/30, mode="same"))[100:100+n]
    return amp * band * np.sin(np.pi*t/dur)**2 * (0.6 + 0.4*np.sin(2*np.pi*2*t/dur))

def sacchetto_giu(amp=0.04):
    """il sacchetto piegato posato sul tavolo: un colpo di carta piatto e corto (rumore basso e medio, 25 millesimi) con
    due scricchiolii che seguono"""
    n = int(SR*0.12); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    low = np.convolve(z, np.ones(20)/20, mode="same")
    y = 2.0*low*np.exp(-t/0.025)
    for s in (0.02, 0.045):
        i = int(SR*s); m = int(SR*0.002); zz = rng.standard_normal(m)
        y[i:i+m] += 0.5*(zz - np.convolve(zz, np.ones(6)/6, mode="same"))
    return amp * y * np.minimum(1, t/0.002)

def penna_scatto(amp=0.04, k=1.0):
    """lo scatto della penna a scatto: due clic di plastica ravvicinati (il pulsante che va giu' e la punta che si ferma,
    25-35 millesimi dopo), secchi, ognuno con una risonanza cortissima fra 3 e 4,5 kHz circa; k alza un poco la risonanza
    (la penna rossa)"""
    n = int(SR*0.09); t = np.arange(n)/SR
    y = np.zeros(n)
    for s0, a, f in ((0.0, 1.0, 3300.0*k), (rng.uniform(0.025, 0.035), 0.65, 4300.0*k)):
        i = int(SR*s0); m = n - i; tt = t[:m]
        z = rng.standard_normal(m)
        hp = z - np.convolve(z, np.ones(4)/4, mode="same")
        y[i:] += a*(np.sin(2*np.pi*f*tt)*np.exp(-tt/0.0022) + 0.7*hp*np.exp(-tt/0.0007))
    return amp * y

def penna_biro(dur=0.10, amp=0.02, tratti=6):
    """la biro sulla carta del calendario: un raschio fine (rumore fra 1,5 e 6 kHz circa) che va e viene a tratti, come le
    lettere di un nome (`tratti` colpi di penna di durata e forza a caso, con le pause brevi fra uno e l'altro), con la
    grana della carta (un tremolio veloce) e un poco di corpo del tavolo sotto (rumore basso, piano)"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 400)
    band = (np.convolve(z, np.ones(3)/3, mode="same") - np.convolve(z, np.ones(14)/14, mode="same"))[200:200+n]
    zl = rng.standard_normal(n + 400)
    corpo = np.convolve(zl, np.ones(40)/40, mode="same")[200:200+n]
    env = np.zeros(n)
    passo = dur/tratti
    for j in range(tratti):
        c = (j + 0.5)*passo + rng.uniform(-0.15, 0.15)*passo
        w = passo*rng.uniform(0.55, 0.9)
        dentro = np.abs(t - c) < w/2
        env[dentro] += rng.uniform(0.55, 1.0) * np.cos(np.pi*(t[dentro] - c)/w)**2
    grana = 0.8 + 0.2*np.sin(2*np.pi*rng.uniform(45, 60)*t)
    return amp * (band*grana + 0.25*corpo) * env

def pagina_girata(amp=0.05):
    """una pagina del calendario girata: un soffio di carta largo (rumore fra 300 Hz e 5 kHz circa) che sale e scende in
    130 millesimi, con qualche scricchiolio dentro, poi la pagina che si posa (un colpetto morbido e basso, 150-400 Hz,
    con due scricchiolii corti)"""
    n = int(SR*0.20); t = np.arange(n)/SR
    z = rng.standard_normal(n + 400)
    largo = (np.convolve(z, np.ones(2)/2, mode="same") - np.convolve(z, np.ones(80)/80, mode="same"))[200:200+n]
    campana = np.where(t < 0.13, np.sin(np.pi*t/0.13)**2, 0.0)
    y = 0.8*largo*campana
    for s in rng.uniform(0.02, 0.11, size=5):
        i = int(SR*s); m = int(SR*0.0015); zz = rng.standard_normal(m)
        y[i:i+m] += 0.5*(zz - np.convolve(zz, np.ones(5)/5, mode="same"))
    i = int(SR*0.13); m = n - i; tt = t[:m]
    zz = rng.standard_normal(m)
    basso = np.convolve(zz, np.ones(60)/60, mode="same") - np.convolve(zz, np.ones(240)/240, mode="same")
    y[i:] += 3.0*basso*np.exp(-tt/0.018)
    for s in (0.135, 0.152):
        j = int(SR*s); m = int(SR*0.0015); zz = rng.standard_normal(m)
        y[j:j+m] += 0.35*(zz - np.convolve(zz, np.ones(5)/5, mode="same"))
    return amp * y * np.minimum(1, t/0.004)

def penna_tavolo(amp=0.03):
    """la penna posata sul tavolo: un tic di plastica sul legno (colpetto fra 1 e 3 kHz circa, pochi millesimi) e un piccolo
    rimbalzo 20 millesimi dopo"""
    n = int(SR*0.07); t = np.arange(n)/SR
    y = np.zeros(n)
    for s0, a in ((0.0, 1.0), (0.020, 0.35)):
        i = int(SR*s0); m = n - i; tt = t[:m]
        z = rng.standard_normal(m)
        mid = np.convolve(z, np.ones(4)/4, mode="same") - np.convolve(z, np.ones(20)/20, mode="same")
        y[i:] += a*(1.6*mid*np.exp(-tt/0.0018) + np.sin(2*np.pi*1900.0*tt)*np.exp(-tt/0.003))
    return amp * y

def forcina_piattino(amp=0.04, k=1.0):
    """una forcina posata nel piattino di ceramica: il tic del metallo sulla ceramica (un clic secco, pochi millesimi), il
    piattino che suona appena (due parziali chiare intorno a 2,6 e 4,1 kHz, che si spengono in 50-60 millesimi), la forcina
    che vibra (un tintinnio fine a 6,5 kHz, cortissimo) e un piccolo rimbalzo 30-40 millesimi dopo; k sposta un poco le
    parziali (un'altra forcina, un altro punto del piattino)"""
    n = int(SR*0.16); t = np.arange(n)/SR
    y = np.zeros(n)
    z = rng.standard_normal(n)
    y += 0.9*(z - np.convolve(z, np.ones(5)/5, mode="same"))*np.exp(-t/0.0008)          # il tic
    for f, a, tau in ((2600.0*k, 0.55, 0.060), (4100.0*k, 0.35, 0.045), (6500.0*k, 0.20, 0.012)):
        y += a*np.sin(2*np.pi*f*t + rng.uniform(0, 2*np.pi))*np.exp(-t/tau)
    i = int(SR*rng.uniform(0.030, 0.040)); m = n - i; tt = t[:m]
    zz = rng.standard_normal(m)
    y[i:] += 0.3*(0.8*(zz - np.convolve(zz, np.ones(5)/5, mode="same"))*np.exp(-tt/0.0006)
                  + np.sin(2*np.pi*2626.0*k*tt)*np.exp(-tt/0.025))                       # il rimbalzo
    return amp * y * np.minimum(1, t/0.0005)

def capelli_fruscio(dur=0.12, amp=0.02):
    """i capelli toccati dalle dita: un fruscio fine e morbido (rumore alto, fra 2 e 9 kHz circa) che sale e scende, con la
    grana a caso delle ciocche (piccoli guizzi di intensita')"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 400)
    alto = (z - np.convolve(z, np.ones(6)/6, mode="same"))[200:200+n]
    grana = np.clip(0.6 + 2.4*np.abs(np.convolve(rng.standard_normal(n), np.ones(240)/240, mode="same")), 0, 1.6)
    return amp * alto * grana * np.sin(np.pi*t/dur)**2

def capelli_sciolti(dur=0.22, amp=0.03):
    """i capelli che si sciolgono e cadono sulle spalle: un fruscio piu' largo e lungo (rumore fra 800 Hz e 9 kHz circa) che
    si apre e si posa, a ondate (le ciocche che scendono)"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 400)
    largo = (np.convolve(z, np.ones(2)/2, mode="same") - np.convolve(z, np.ones(30)/30, mode="same"))[200:200+n]
    onde = 0.65 + 0.35*np.sin(2*np.pi*rng.uniform(9, 13)*t + rng.uniform(0, 6.28))
    env = np.where(t < 0.04, t/0.04, np.exp(-(t - 0.04)/(dur*0.45)))
    return amp * largo * onde * env

def ciocca(amp=0.03):
    """una ciocca che passa sopra l'altra: un fruscio corto (70-90 millesimi) e fine, che parte deciso e si spegne, con lo
    sfregamento dei capelli (rumore alto, un poco ruvido)"""
    dur = rng.uniform(0.07, 0.09)
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 400)
    alto = (z - np.convolve(z, np.ones(4)/4, mode="same"))[200:200+n]
    ruvido = 0.85 + 0.15*np.sign(np.sin(2*np.pi*rng.uniform(70, 110)*t))
    return amp * alto * ruvido * np.minimum(1, t/0.008) * np.exp(-t/(dur*0.4))

def elastico_schiocco(amp=0.05):
    """l'elastico che chiude la treccia: lo schiocco della gomma (un colpo secco e largo di 2-3 millesimi), la gomma che
    vibra un attimo (un tono basso che scende da 240 a 170 Hz in 40 millesimi, smorzato) e il giro dell'elastico sui capelli
    (un fruscio corto)"""
    n = int(SR*0.12); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    colpo = (np.convolve(z, np.ones(2)/2, mode="same") - np.convolve(z, np.ones(25)/25, mode="same"))*np.exp(-t/0.0015)
    f = 240.0 - 70.0*np.minimum(1, t/0.04)
    tono = np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/0.022)
    y = 1.4*colpo + 0.8*tono
    i = int(SR*0.045); m = n - i; tt = t[:m]
    zz = rng.standard_normal(m)
    y[i:] += 0.25*(zz - np.convolve(zz, np.ones(5)/5, mode="same"))*np.sin(np.pi*np.minimum(1, tt/0.06))**2
    return amp * y

def matita_infilata(amp=0.04, k=1.0):
    """la matita infilata nel foro della bobina: lo sfregamento del legno sulla plastica (un fruscio stretto fra 1 e 5 kHz
    circa, 40 millesimi, che sale) e il piccolo tic quando la punta trova i denti (un colpo secco con una risonanza di
    plastica intorno a 1,8 kHz, che si spegne in 15 millesimi); k sposta un poco la risonanza (la matita sfilata)"""
    n = int(SR*0.09); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    stretto = np.convolve(z, np.ones(3)/3, mode="same") - np.convolve(z, np.ones(14)/14, mode="same")
    y = 0.35*stretto*np.where(t < 0.04, t/0.04, 0)                                        # lo sfregamento
    i = int(SR*0.04); m = n - i; tt = t[:m]
    zz = rng.standard_normal(m)
    y[i:] += (0.9*(zz - np.convolve(zz, np.ones(4)/4, mode="same"))*np.exp(-tt/0.0007)
              + 0.6*np.sin(2*np.pi*1800.0*k*tt)*np.exp(-tt/0.015))                       # il tic
    return amp * y

def matita_avvolge(amp=0.04, k=1.0, denti=7):
    """un giro di matita che riavvolge il nastro (90-100 millesimi): i denti della bobina che scattano uno dopo l'altro sulla
    matita (piccoli clic di plastica, irregolari, con una risonanza corta intorno a 3,2 kHz) e il nastro che striscia sotto
    (un fruscio fine e basso di livello, che sale e scende con il giro); k cambia un poco la risonanza da un giro all'altro"""
    dur = rng.uniform(0.09, 0.10)
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 400)
    nastro = (z - np.convolve(z, np.ones(5)/5, mode="same"))[200:200+n]
    y = 0.22*nastro*np.sin(np.pi*t/dur)**2                                                # il nastro che striscia
    tempi = np.sort(rng.uniform(0.004, dur - 0.012, denti))
    for j, s in enumerate(tempi):                                                         # i denti della bobina
        i = int(SR*s); m = min(n - i, int(SR*0.012)); tt = np.arange(m)/SR
        zz = rng.standard_normal(m)
        a = rng.uniform(0.55, 1.0)
        y[i:i+m] += a*(0.7*(zz - np.convolve(zz, np.ones(3)/3, mode="same"))*np.exp(-tt/0.0005)
                       + 0.5*np.sin(2*np.pi*3200.0*k*rng.uniform(0.96, 1.04)*tt)*np.exp(-tt/0.004))
    return amp * y

def cassetta_dentro(amp=0.05):
    """la cassetta che entra nel registratore: lo scivolo della plastica nelle guide (un fruscio corto, 35 millesimi) e il
    colpo quando arriva in fondo (un colpo largo con il corpo della plastica, risonanze intorno a 900 Hz e 1,9 kHz, che si
    spengono in 20 millesimi)"""
    n = int(SR*0.12); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    y = 0.25*(z - np.convolve(z, np.ones(8)/8, mode="same"))*np.where(t < 0.035, np.sin(np.pi*t/0.035), 0)   # lo scivolo
    i = int(SR*0.035); m = n - i; tt = t[:m]
    zz = rng.standard_normal(m)
    y[i:] += (1.0*(np.convolve(zz, np.ones(2)/2, mode="same") - np.convolve(zz, np.ones(20)/20, mode="same"))*np.exp(-tt/0.0012)
              + 0.7*np.sin(2*np.pi*900.0*tt)*np.exp(-tt/0.020) + 0.45*np.sin(2*np.pi*1900.0*tt)*np.exp(-tt/0.012))  # il colpo
    return amp * y

def sportellino(amp=0.05):
    """lo sportellino del registratore che si chiude: un colpo piu' cupo (risonanze intorno a 600 Hz e 1,4 kHz, 30
    millesimi) e, 12 millesimi dopo, il fermo che scatta (un tic chiaro intorno a 3 kHz)"""
    n = int(SR*0.10); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    y = (0.9*(np.convolve(z, np.ones(3)/3, mode="same") - np.convolve(z, np.ones(30)/30, mode="same"))*np.exp(-t/0.0018)
         + 0.8*np.sin(2*np.pi*600.0*t)*np.exp(-t/0.030) + 0.4*np.sin(2*np.pi*1400.0*t)*np.exp(-t/0.018))     # il colpo
    i = int(SR*0.012); m = n - i; tt = t[:m]
    zz = rng.standard_normal(m)
    y[i:] += 0.35*((zz - np.convolve(zz, np.ones(3)/3, mode="same"))*np.exp(-tt/0.0005)
                   + np.sin(2*np.pi*3000.0*tt)*np.exp(-tt/0.006))                         # il fermo
    return amp * y

def scatto_play(amp=0.055):
    """il tasto del registratore: il tasto che comincia a scendere (un clic leggero), 25 millesimi dopo lo scatto pesante del
    meccanismo (un colpo con il corpo basso a 180 Hz e un suono di metallo a 2,4 kHz) e la molla che vibra (un tono a
    1,1 kHz che trema e si spegne in 60 millesimi)"""
    n = int(SR*0.16); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    y = 0.3*(z - np.convolve(z, np.ones(3)/3, mode="same"))*np.exp(-t/0.0006)                # il tasto che scende
    i = int(SR*0.025); m = n - i; tt = t[:m]
    zz = rng.standard_normal(m)
    y[i:] += (1.2*(np.convolve(zz, np.ones(2)/2, mode="same") - np.convolve(zz, np.ones(18)/18, mode="same"))*np.exp(-tt/0.0016)
              + 0.9*np.sin(2*np.pi*180.0*tt)*np.exp(-tt/0.025)
              + 0.5*np.sin(2*np.pi*2400.0*tt + 1.0)*np.exp(-tt/0.010)                     # lo scatto
              + 0.25*np.sin(2*np.pi*1100.0*tt)*(1 + 0.5*np.sin(2*np.pi*45.0*tt))*np.exp(-tt/0.060))  # la molla
    return amp * y

def fruscio_cassetta(dur=0.40, amp=0.02):
    """il nastro che parte: il motore che prende velocita' (un tono sottile che sale da 480 a 620 Hz nei primi 60
    millesimi e poi resta, con un poco di oscillazione) e il soffio del nastro (rumore alto, sopra i 3 kHz circa) che ondeggia
    tre volte, regolare, e poi si posa (la fine)"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 400)
    soffio = (z - np.convolve(z, np.ones(4)/4, mode="same"))[200:200+n]
    onde = 0.7 + 0.3*np.sin(2*np.pi*3.0/(dur*0.75)*t - np.pi/2)                            # tre onde regolari
    f = 620.0 - 140.0*np.exp(-t/0.02) + 4.0*np.sin(2*np.pi*5.5*t)                         # il motore, con l'oscillazione
    motore = np.sin(2*np.pi*np.cumsum(f)/SR)
    env = np.minimum(1, t/0.03) * np.where(t < dur*0.75, 1, np.exp(-(t - dur*0.75)/(dur*0.09)))  # e poi si posa
    return amp * (soffio*onde + 0.35*motore) * env

def pane_battuto(amp=0.06, k=1.0):
    """il pane duro battuto sul tagliere: il colpo sordo del legno (una risonanza bassa intorno a 210 Hz che si spegne in 25
    millesimi e una seconda intorno a 540 Hz, piu' corta) e la crosta che scricchiola nel colpo (una manciata di clic fitti e
    chiari, fra 2 e 6 kHz circa, nei primi 20 millesimi); k sposta un poco il legno (il secondo colpo, in un altro punto)"""
    n = int(SR*0.10); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    y = (0.9*(np.convolve(z, np.ones(3)/3, mode="same") - np.convolve(z, np.ones(40)/40, mode="same"))*np.exp(-t/0.0015)
         + 1.0*np.sin(2*np.pi*210.0*k*t)*np.exp(-t/0.025)
         + 0.45*np.sin(2*np.pi*540.0*k*t + 0.7)*np.exp(-t/0.012))                         # il colpo del legno
    for s in np.sort(rng.uniform(0.0, 0.02, 9)):                                          # la crosta che scricchiola
        i = int(SR*s); m = min(n - i, int(SR*0.004)); tt = np.arange(m)/SR
        zz = rng.standard_normal(m)
        y[i:i+m] += rng.uniform(0.25, 0.6)*(zz - np.convolve(zz, np.ones(3)/3, mode="same"))*np.exp(-tt/0.0006)
    return amp * y

def grattugia_presa(amp=0.02):
    """la mano che prende la grattugia: un appoggio leggero (un fruscio corto) e la lamiera sottile che vibra appena
    (parziali non armoniche intorno a 2,3, 3,7 e 5,1 kHz che si spengono in 30-60 millesimi)"""
    n = int(SR*0.09); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    y = 0.3*(z - np.convolve(z, np.ones(6)/6, mode="same"))*np.where(t < 0.02, np.sin(np.pi*t/0.02), 0)   # l'appoggio
    y += (0.5*np.sin(2*np.pi*2310.0*t)*np.exp(-t/0.060) + 0.35*np.sin(2*np.pi*3720.0*t + 0.4)*np.exp(-t/0.040)
          + 0.2*np.sin(2*np.pi*5130.0*t + 1.1)*np.exp(-t/0.030))                        # la lamiera
    return amp * y

def grattugia_raspa(amp=0.045, k=1.0, dur=0.088):
    """una raspata del pane sulla grattugia (88 millesimi circa): i denti che prendono la crosta uno dopo l'altro (un treno
    fitto e irregolare di piccoli colpi chiari, da 360 a 300 al secondo man mano che la mano rallenta), il fruscio ruvido
    del pane sulla lamiera (rumore fra 1,5 e 6 kHz circa, che entra in 10 millesimi e si chiude alla fine della raspata) e
    la lamiera che canta appena (3,1 e 4,6 kHz, bassa); k cambia un poco la lamiera da una raspata all'altra"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 400)
    ruvido = (np.convolve(z, np.ones(3)/3, mode="same") - np.convolve(z, np.ones(16)/16, mode="same"))[200:200+n]
    env = np.minimum(1, t/0.010) * np.minimum(1, (dur - t)/0.018)
    y = 0.45*ruvido*env                                                                   # il fruscio ruvido
    s = 0.004
    while s < dur - 0.006:                                                                # i denti che prendono la crosta
        i = int(SR*s); m = min(n - i, int(SR*0.003)); tt = np.arange(m)/SR
        zz = rng.standard_normal(m)
        y[i:i+m] += rng.uniform(0.3, 0.9)*(zz - np.convolve(zz, np.ones(2)/2, mode="same"))*np.exp(-tt/0.0004)
        s += 1.0/(360.0 - 60.0*s/dur) * rng.uniform(0.6, 1.4)
    y += (0.10*np.sin(2*np.pi*3100.0*k*t) + 0.07*np.sin(2*np.pi*4600.0*k*t + 0.9))*env   # la lamiera che canta appena
    return amp * y

def briciole(dur=0.2, amp=0.015, densita=420):
    """le briciole che cadono nel piatto: granelli piccolissimi e chiari (ognuno un tic di mezzo millesimo), fitti all'inizio
    e poi sempre piu' radi"""
    n = int(SR*dur); y = np.zeros(n)
    tempi = np.sort(dur*rng.uniform(0, 1, int(densita*dur))**1.8)                         # fitti all'inizio, poi radi
    for s in tempi:
        i = int(SR*s); m = min(n - i, int(SR*0.002)); tt = np.arange(m)/SR
        zz = rng.standard_normal(m)
        y[i:i+m] += rng.uniform(0.2, 1.0)*(zz - np.convolve(zz, np.ones(2)/2, mode="same"))*np.exp(-tt/0.0005)
    return amp * y * np.minimum(1, (dur - np.arange(n)/SR)/0.02)

def colpetto_piatto(amp=0.05, k=1.0):
    """la grattugia battuta piano sul bordo del piatto: il tin della ceramica (parziali intorno a 1,9, 3,4 e 5,2 kHz che si
    spengono in 40-80 millesimi), la lamiera della grattugia (2,6 e 4,1 kHz, 30 millesimi) e il piccolo clic del contatto;
    k sposta un poco il tin (il secondo colpetto, piu' piano)"""
    n = int(SR*0.10); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    y = 0.5*(z - np.convolve(z, np.ones(2)/2, mode="same"))*np.exp(-t/0.0004)              # il contatto
    y += (0.6*np.sin(2*np.pi*1900.0*k*t)*np.exp(-t/0.080) + 0.4*np.sin(2*np.pi*3400.0*k*t + 0.5)*np.exp(-t/0.050)
          + 0.2*np.sin(2*np.pi*5200.0*k*t + 1.3)*np.exp(-t/0.040))                       # la ceramica
    y += 0.25*(np.sin(2*np.pi*2600.0*t + 0.2) + 0.6*np.sin(2*np.pi*4100.0*t))*np.exp(-t/0.030)   # la lamiera
    return amp * y

def tazza_capovolta(amp=0.05, k=1.0):
    """la tazza capovolta posata sul piano: il contatto (un clic corto), il tonfo sordo del piano (una risonanza intorno a 170
    Hz che si spegne in 18 millesimi) e la ceramica che risuona (parziali intorno a 1,45, 2,95 e 4,7 kHz che si spengono in
    60-120 millesimi, piu' basse e piu' lunghe del tin del piatto)"""
    n = int(SR*0.16); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    y = 0.5*(z - np.convolve(z, np.ones(2)/2, mode="same"))*np.exp(-t/0.0005)              # il contatto
    y += 0.8*np.sin(2*np.pi*170.0*t)*np.exp(-t/0.018)                                     # il piano
    y += (0.55*np.sin(2*np.pi*1450.0*k*t)*np.exp(-t/0.120) + 0.35*np.sin(2*np.pi*2950.0*k*t + 0.6)*np.exp(-t/0.080)
          + 0.18*np.sin(2*np.pi*4700.0*k*t + 1.2)*np.exp(-t/0.060))                      # la ceramica
    return amp * y

def coltello_preso(amp=0.02):
    """la mano che prende il coltello: un fruscio corto della mano e un tocco di metallo (parziali della lama intorno a 4,2 e
    6,3 kHz che si spengono in 20-30 millesimi)"""
    n = int(SR*0.08); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    y = 0.25*(z - np.convolve(z, np.ones(5)/5, mode="same"))*np.where(t < 0.025, np.sin(np.pi*t/0.025), 0)   # la mano
    y += (0.5*np.sin(2*np.pi*4200.0*t)*np.exp(-t/0.030) + 0.3*np.sin(2*np.pi*6300.0*t + 0.5)*np.exp(-t/0.020))*(t > 0.012)
    return amp * y

def affilata(amp=0.05, k=1.0, dur=0.086):
    """una passata della lama sul fondo ruvido della tazza (86 millesimi circa): la grana della ceramica che gratta (rumore
    chiaro fra 2 e 8 kHz circa, a grani fitti e irregolari), una banda piu' forte che sale da 3,2 a 4,4 kHz man mano che la
    lama scorre dal tallone alla punta, la lama che canta appena (3,6 e 5,9 kHz) e un filo di ceramica (1,45 kHz, basso);
    la passata entra in 12 millesimi e si chiude in 20; k cambia un poco la lama da una passata all'altra"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 400)
    grana = (z - np.convolve(z, np.ones(6)/6, mode="same"))[200:200+n]                    # la grana chiara
    grani = np.where(rng.uniform(0, 1, n) < 0.18, rng.uniform(0.5, 1.6, n), 0.6)          # a grani fitti e irregolari
    env = np.minimum(1, t/0.012) * np.minimum(1, (dur - t)/0.020)
    f = (3200.0 + 1200.0*t/dur)*k                                                         # la banda che sale
    fase = 2*np.pi*np.cumsum(f)/SR
    banda = grana*np.sin(fase)
    y = (0.40*grana*grani + 0.55*banda)*env
    y += (0.08*np.sin(2*np.pi*3600.0*k*t + 0.3) + 0.05*np.sin(2*np.pi*5900.0*k*t + 1.0))*env   # la lama che canta appena
    y += 0.05*np.sin(2*np.pi*1450.0*t)*env                                                # un filo di ceramica
    return amp * y

def coltello_girato(amp=0.02):
    """il coltello girato sulla tazza: un tic di metallo sulla ceramica (clic corto, lama a 4,4 kHz e ceramica a 2,95 kHz
    che si spengono in 20-40 millesimi)"""
    n = int(SR*0.07); t = np.arange(n)/SR
    z = rng.standard_normal(n)
    y = 0.4*(z - np.convolve(z, np.ones(2)/2, mode="same"))*np.exp(-t/0.0004)
    y += 0.35*np.sin(2*np.pi*4400.0*t)*np.exp(-t/0.020) + 0.25*np.sin(2*np.pi*2950.0*t + 0.4)*np.exp(-t/0.040)
    return amp * y

def foglio_preso(dur=0.09, amp=0.02):
    """il foglio preso dal piano: carta che fruscia (rumore fra 1 e 6 kHz con qualche crepitio), che entra e si chiude
    morbido"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 200)
    y = (np.convolve(z, np.ones(3)/3, mode="same") - np.convolve(z, np.ones(24)/24, mode="same"))[100:100+n]
    y = y*np.sin(np.pi*t/dur)**1.5
    for s in rng.uniform(0.01, dur - 0.01, 6):                                            # qualche crepitio della carta
        i = int(SR*s); m = min(n - i, int(SR*0.002)); tt = np.arange(m)/SR
        zz = rng.standard_normal(m)
        y[i:i+m] += rng.uniform(0.3, 0.8)*(zz - np.convolve(zz, np.ones(2)/2, mode="same"))*np.exp(-tt/0.0005)
    return amp * y

def foglio_tagliato(amp=0.05, dur=0.07):
    """il foglio tagliato netto per la prova: un fruscio rapido e chiaro (rumore fra 3 e 9 kHz circa) che cresce in 50
    millesimi e si chiude di colpo, con il piccolo strappo finale della carta che si separa"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 200)
    chiaro = (z - np.convolve(z, np.ones(4)/4, mode="same"))[100:100+n]
    env = (t/0.050)**1.5*(t < 0.050) + np.exp(-(t - 0.050)/0.004)*(t >= 0.050)
    y = 0.7*chiaro*env
    i = int(SR*0.050); m = min(n - i, int(SR*0.003)); tt = np.arange(m)/SR
    zz = rng.standard_normal(m)
    y[i:i+m] += 0.8*(zz - np.convolve(zz, np.ones(2)/2, mode="same"))*np.exp(-tt/0.0006)    # lo strappo finale
    return amp * y

def coltello_appoggiato(amp=0.035, k=1.0):
    """il coltello posato sul piano: il metallo che tocca (clic), la lama che risuona (2,8, 4,9 e 7,1 kHz, 50-90 millesimi)
    e un secondo rimbalzo piu' piano dopo 35 millesimi"""
    n = int(SR*0.13); t = np.arange(n)/SR
    y = np.zeros(n)
    for t0, a in ((0.0, 1.0), (0.035, 0.45)):                                              # il colpo e il rimbalzo
        i = int(SR*t0); m = n - i; tt = np.arange(m)/SR
        zz = rng.standard_normal(m)
        y[i:] += a*(0.4*(zz - np.convolve(zz, np.ones(2)/2, mode="same"))*np.exp(-tt/0.0005)
                    + 0.45*np.sin(2*np.pi*2800.0*k*tt)*np.exp(-tt/0.090) + 0.3*np.sin(2*np.pi*4900.0*k*tt + 0.7)*np.exp(-tt/0.060)
                    + 0.15*np.sin(2*np.pi*7100.0*k*tt + 1.4)*np.exp(-tt/0.050))
    return amp * y

def foglio_giu(dur=0.06, amp=0.01):
    """le due meta' del foglio che si posano: un fruscio leggerissimo di carta che si spegne"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 200)
    y = (np.convolve(z, np.ones(4)/4, mode="same") - np.convolve(z, np.ones(30)/30, mode="same"))[100:100+n]
    return amp * y * np.exp(-t/0.02)

def cassetto_apre(amp=0.05, dur=0.13):
    """il cassetto di legno che si apre: il legno che scorre sulle guide (rumore fra 150 Hz e 1,8 kHz circa, a scatti
    irregolari intorno a 30 al secondo), la cassa del cassetto che risuona appena (240 e 520 Hz) e un tonfo sordo quando la
    mano lo ferma (180 Hz, 25 millesimi)"""
    coda = 0.06
    n = int(SR*(dur + coda)); t = np.arange(n)/SR
    z = rng.standard_normal(n + 400)
    legno = (np.convolve(z, np.ones(14)/14, mode="same") - np.convolve(z, np.ones(160)/160, mode="same"))[200:200+n]
    fase = 2*np.pi*np.cumsum(30.0*(1 + 0.2*np.sin(2*np.pi*4.0*t)))/SR
    scatti = 0.45 + 0.55*np.abs(np.sin(fase/2))**1.5                                     # il legno che si impunta appena
    env = np.clip(t/0.025, 0, 1)*np.clip((dur - t)/0.03, 0, 1)
    y = 0.8*legno*scatti*env
    y += 0.10*(np.sin(2*np.pi*240.0*t) + 0.6*np.sin(2*np.pi*520.0*t + 0.4))*scatti*env       # la cassa che risuona appena
    i = int(SR*dur); tt = np.arange(n - i)/SR
    y[i:] += 0.45*np.sin(2*np.pi*180.0*tt)*np.exp(-tt/0.025)                              # il tonfo quando si ferma
    return amp * y

def sacchetto_preso(amp=0.02, dur=0.07):
    """la mano che prende il sacchetto di lavanda: un fruscio corto di stoffa (rumore fra 1 e 5 kHz che entra e si chiude
    morbido) e quattro crepitii minimi della lavanda secca dentro"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 200)
    stoffa = (np.convolve(z, np.ones(4)/4, mode="same") - np.convolve(z, np.ones(40)/40, mode="same"))[100:100+n]
    y = 0.5*stoffa*np.sin(np.pi*t/dur)**2
    for s in rng.uniform(0.01, dur - 0.01, 4):                                            # la lavanda secca che si muove
        i = int(SR*s); m = min(n - i, int(SR*0.0015)); tt = np.arange(m)/SR
        zz = rng.standard_normal(m)
        y[i:i+m] += rng.uniform(0.3, 0.7)*(zz - np.convolve(zz, np.ones(2)/2, mode="same"))*np.exp(-tt/0.0004)
    return amp * y

def lavanda_schiacciata(amp=0.05, dur=0.095, k=1.0):
    """il sacchetto di lavanda stretto fra le dita (95 millesimi circa): il cotone che si stringe (rumore morbido fra 700
    Hz e 5 kHz che cresce e cala) e la lavanda secca che scricchiola dentro (una pioggia di crepitii minimi, circa 280 al
    secondo, fra 3 e 10 kHz, ognuno di uno o due millesimi, piu' fitti al centro della stretta); k cambia un poco la grana
    da una stretta all'altra"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 200)
    stoffa = (np.convolve(z, np.ones(5)/5, mode="same") - np.convolve(z, np.ones(60)/60, mode="same"))[100:100+n]
    y = 0.35*stoffa*np.sin(np.pi*t/dur)**1.5
    for s in rng.uniform(0.0, dur, int(280*dur*k)):
        if rng.uniform() > np.sin(np.pi*s/dur)**0.8:                                      # piu' fitti al centro
            continue
        i = int(SR*s); m = min(n - i, int(SR*rng.uniform(0.0008, 0.002))); tt = np.arange(m)/SR
        if m <= 2:
            continue
        zz = rng.standard_normal(m)
        y[i:i+m] += rng.uniform(0.25, 1.0)*(zz - np.convolve(zz, np.ones(2)/2, mode="same"))*np.exp(-tt/0.0005)
    return amp * y

def sacchetto_posato(amp=0.03):
    """il sacchetto posato sulle maglie piegate: un tonfo sordo e morbido (rumore sotto i 600 Hz che si spegne in 30
    millesimi), un fruscio leggero di lana e due crepitii di lavanda"""
    n = int(SR*0.09); t = np.arange(n)/SR
    z = rng.standard_normal(n + 400)
    sordo = np.convolve(z, np.ones(60)/60, mode="same")[200:200+n]
    y = 1.6*sordo*np.exp(-t/0.030)*np.minimum(1, t/0.003)
    lana = (np.convolve(z, np.ones(6)/6, mode="same") - np.convolve(z, np.ones(50)/50, mode="same"))[200:200+n]
    y += 0.15*lana*np.exp(-t/0.025)
    for s in rng.uniform(0.004, 0.03, 2):
        i = int(SR*s); m = min(n - i, int(SR*0.0012)); tt = np.arange(m)/SR
        zz = rng.standard_normal(m)
        y[i:i+m] += 0.4*(zz - np.convolve(zz, np.ones(2)/2, mode="same"))*np.exp(-tt/0.0004)
    return amp * y

def maglia_lisciata(amp=0.02, dur=0.11):
    """la mano che liscia la maglia di lana sopra il sacchetto: un fruscio morbido e scuro (rumore fra 300 Hz e 3 kHz) che
    sale e scende piano"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 400)
    lana = (np.convolve(z, np.ones(10)/10, mode="same") - np.convolve(z, np.ones(120)/120, mode="same"))[200:200+n]
    return amp * 0.9*lana*np.sin(np.pi*t/dur)**2

def cassetto_spinto(amp=0.04, dur=0.09):
    """il cassetto spinto dentro: il legno che scorre, piu' svelto e un poco piu' chiaro dell'apertura (rumore fra 200 Hz e
    2,4 kHz, scatti intorno a 45 al secondo)"""
    n = int(SR*dur); t = np.arange(n)/SR
    z = rng.standard_normal(n + 400)
    legno = (np.convolve(z, np.ones(10)/10, mode="same") - np.convolve(z, np.ones(120)/120, mode="same"))[200:200+n]
    fase = 2*np.pi*np.cumsum(45.0*(1 + 0.2*np.sin(2*np.pi*5.0*t)))/SR
    scatti = 0.45 + 0.55*np.abs(np.sin(fase/2))**1.5
    env = np.clip(t/0.015, 0, 1)*np.clip((dur - t)/0.01, 0, 1)
    return amp * (0.8*legno*scatti*env + 0.08*np.sin(2*np.pi*260.0*t)*scatti*env)

def cassetto_chiuso(amp=0.06, k=1.0):
    """il cassetto che si chiude: il colpo di legno contro il mobile (un clic secco, la risonanza sorda del mobile a 160 Hz
    e quella della cassa a 650 e 1380 Hz, 25-60 millesimi) e un piccolo rimbalzo dopo 22 millesimi"""
    n = int(SR*0.16); t = np.arange(n)/SR
    y = np.zeros(n)
    for t0, a in ((0.0, 1.0), (0.022, 0.30)):                                              # il colpo e il rimbalzo
        i = int(SR*t0); m = n - i; tt = np.arange(m)/SR
        zz = rng.standard_normal(m)
        y[i:] += a*(0.35*(zz - np.convolve(zz, np.ones(3)/3, mode="same"))*np.exp(-tt/0.0008)
                    + 0.9*np.sin(2*np.pi*160.0*k*tt)*np.exp(-tt/0.060)
                    + 0.35*np.sin(2*np.pi*650.0*k*tt + 0.5)*np.exp(-tt/0.040)
                    + 0.12*np.sin(2*np.pi*1380.0*k*tt + 1.1)*np.exp(-tt/0.025))
    return amp * y

def maniglia(amp=0.015):
    """la maniglia di ottone del cassetto che ricade: un tic di metallo (clic corto, parziali a 3,1 e 4,6 kHz che si spengono
    in 30-50 millesimi) e un secondo tic piu' piano dopo 40 millesimi"""
    n = int(SR*0.12); t = np.arange(n)/SR
    y = np.zeros(n)
    for t0, a in ((0.0, 1.0), (0.040, 0.4)):
        i = int(SR*t0); m = n - i; tt = np.arange(m)/SR
        zz = rng.standard_normal(m)
        y[i:] += a*(0.3*(zz - np.convolve(zz, np.ones(2)/2, mode="same"))*np.exp(-tt/0.0004)
                    + 0.4*np.sin(2*np.pi*3100.0*tt)*np.exp(-tt/0.050) + 0.25*np.sin(2*np.pi*4600.0*tt + 0.6)*np.exp(-tt/0.030))
    return amp * y

pad = np.zeros(N)
for f, a in ((146.83, .020), (220.00, .015), (369.99, .011)):
    for d in (-0.5, 0.5):
        pad += a*np.sin(2*np.pi*(f+d)*t_all)
env = np.minimum(1, t_all/0.6) * np.clip((DUR - t_all)/0.8, 0, 1)
giu = np.ones(N)                                   # il pad si abbassa mentre si mette la lavanda nel cassetto (2.7 - 4.2 s)
a, b = (t_all >= 2.7) & (t_all < 2.9), (t_all >= 4.05) & (t_all < 4.25)
giu[a] = 1 - (t_all[a]-2.7)/0.2*0.65
giu[(t_all >= 2.9) & (t_all < 4.05)] = 0.35
giu[b] = 0.35 + (t_all[b]-4.05)/0.2*0.65
pad *= env * giu * (0.85 + 0.15*np.sin(2*np.pi*0.25*t_all))
L += pad; R += pad

add(click(), 0.02, pan=-0.2)
for k, s in enumerate((0.0, 1.30, 4.20, 5.70, 7.10)):              # righe parlate
    p = 0.18 if k % 2 == 0 else -0.18
    add(pluck(587.33), s + 0.05, pan=p); add(pluck(880.00), s + 0.125, pan=p)
# [il cassetto che si apre, il sacchetto fra le maglie], come le barre della forma d'onda «cassetto e lavanda» (reel_0104.py:
# le barre del cassetto si riempiono fra 2,70 e 4,20 s, una ogni 0,1079 s, la prima al centro a 2,783): il cassetto che si apre
# (medio-alta, 2,783), la mano che prende il sacchetto (bassa, 2,891), due strette (medie, 2,999 e 3,107), posato in fondo (bassa,
# 3,214), la mano che prende il secondo (bassa, 3,322), due strette (medie, 3,430 e 3,538), posato sopra (bassa, 3,646), la maglia
# lisciata (medio-basse, 3,754 e 3,862), il cassetto spinto (media, 3,970), il cassetto chiuso (alta, 4,078) e la maniglia che
# ricade (bassa, 4,186)
add(cassetto_apre(amp=AMP["cassetto"]), 2.700, pan=-0.06)                             #  il cassetto che si apre
add(sacchetto_preso(amp=AMP["posato"]*0.6), 2.861, pan=0.04)                          #  la mano prende il sacchetto
add(lavanda_schiacciata(amp=AMP["lavanda"]*0.95, k=1.00), 2.952, pan=0.05)            #  la prima stretta
add(lavanda_schiacciata(amp=AMP["lavanda"]*0.85, k=0.95), 3.060, pan=0.05)            #  la seconda
add(sacchetto_posato(amp=AMP["posato"]), 3.190, pan=0.02)                             #  posato in fondo
add(sacchetto_preso(amp=AMP["posato"]*0.5), 3.292, pan=-0.02)                         #  la mano prende il secondo
add(lavanda_schiacciata(amp=AMP["lavanda"]*1.00, k=1.05), 3.383, pan=-0.03)           #  la prima stretta del secondo
add(lavanda_schiacciata(amp=AMP["lavanda"]*0.80, k=0.92), 3.491, pan=-0.03)           #  la seconda
add(sacchetto_posato(amp=AMP["posato"]*0.95), 3.622, pan=0.0)                         #  posato sopra
add(maglia_lisciata(amp=AMP["maglia"]), 3.700, pan=0.03)                              #  la maglia lisciata
add(maglia_lisciata(amp=AMP["maglia"]*0.9), 3.808, pan=0.03)                          #  ancora
add(cassetto_spinto(amp=AMP["cassetto"]*0.8), 3.925, pan=-0.04)                       #  il cassetto spinto dentro
add(cassetto_chiuso(amp=AMP["colpo"]), 4.055, pan=-0.02)                              #  il cassetto che si chiude
add(maniglia(amp=AMP["maniglia"]), 4.170, pan=-0.05)                                  #  la maniglia che ricade, la fine
for j, f in enumerate((146.83, 220.00, 293.66, 369.99, 440.00)):    # cartello
    add(pluck(f, amp=0.11, tau=1.1, dur=2.4), 9.35 + j*0.045, pan=(-0.3 + j*0.15))

st = np.stack([L, R], axis=1); st /= np.max(np.abs(st)) / 0.70
wavfile.write("/home/claude/nxty/demo/audio_0104.wav", SR, (st*32767).astype(np.int16))
print("audio ok", DUR, "s")
