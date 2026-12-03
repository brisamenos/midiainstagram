# Jingle Bells (domínio público, 1857) tocado com sinos reais CC0 (sons/kit-cc0): sino na melodia,
# "vidro" de fundo nos acordes, guizo nas colcheias e um baixo bem suave. SEM batida.
#   from natal import Natal
#   n = Natal(bpm=130, batidas=68)
#   n.trecho(0, 38)                  # toca o refrão a partir da batida 0 e corta na 38
#   n.trecho(52, 68, final=True)     # recomeça o refrão na batida 52 e termina com acorde
#   n.salvar('trilha.wav')
import numpy as np
from scipy.io import wavfile
from batida import S, tom, SR

# refrão em colcheias: (passo, nota MIDI, duração em colcheias)
B4, C5, D5, G4, A4 = 71, 72, 74, 67, 69
R1 = [(0,B4,2),(2,B4,2),(4,B4,4),(8,B4,2),(10,B4,2),(12,B4,4),(16,B4,2),(18,D5,2),(20,G4,3),(23,A4,1),(24,B4,8)]
REFRAO = (R1 + [(32,C5,2),(34,C5,2),(36,C5,3),(39,C5,1),(40,C5,2),(42,B4,2),(44,B4,2),(46,B4,1),(47,B4,1),
               (48,B4,2),(50,A4,2),(52,A4,2),(54,B4,2),(56,A4,4),(60,D5,4)]
          + [(p+64,n,d) for p,n,d in R1]
          + [(96,C5,2),(98,C5,2),(100,C5,3),(103,C5,1),(104,C5,2),(106,B4,2),(108,B4,2),(110,B4,1),(111,B4,1),
             (112,D5,2),(114,D5,2),(116,C5,2),(118,A4,2),(120,67,8)])
# acorde por compasso (16 compassos): notas MIDI
G, C, A7, D7 = [55,59,62], [55,60,64], [57,61,64], [57,60,62]
ACORDES = [G,G,G,G,C,G,A7,D7,G,G,G,G,C,G,D7,G]
BAIXO = [43,43,43,43,48,43,45,38,43,43,43,43,48,43,38,43]

def nota_sino(midi, dur):
    a = tom(S('perc_bell'), midi + 12 - 87.9)          # sino longo (uma oitava acima)
    b = tom(S('elec_ping'), midi + 12 - 81.1)          # ataque de "glockenspiel"
    n = int((dur + 0.6) * SR); a = a[:n].copy()
    a[:len(b)] += b[:len(a)] * 0.6
    f = int(0.5 * SR); a[-f:] *= np.linspace(1, 0, f)[:, None]
    return a

def pad(notas, dur):
    n = int(dur * SR); y = np.zeros((n, 2), np.float32)
    for m in notas:
        x = tom(S('ambi_glass_hum'), m - 57)[:n]; y[:len(x)] += x
    fi, fo = int(0.25 * SR), int(0.4 * SR)
    y[:fi] *= np.linspace(0, 1, fi)[:, None]; y[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return y / len(notas)

def baixo(midi, dur):
    n = int(dur * SR); t = np.arange(n) / SR; f = 440 * 2 ** ((midi - 69) / 12)
    y = (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t)) * np.exp(-t / 0.45)
    y[:300] *= np.linspace(0, 1, 300)
    return np.stack([y, y], 1).astype(np.float32) * 0.5

class Natal:
    def __init__(s, bpm=130, batidas=68):
        s.b = 60 / bpm; s.n = int((batidas * s.b + 4) * SR)
        s.y = np.zeros((s.n, 2), np.float32)
    def _p(s, x, t, g):
        i = int(t * SR)
        if i >= s.n: return
        m = min(len(x), s.n - i); s.y[i:i + m] += x[:m] * g
    def trecho(s, b0, b1, final=False):
        e = s.b / 2; T0 = b0 * s.b; lim = (b1 - b0) * 2          # colcheias disponíveis
        for p, m, d in REFRAO:
            if p < lim: s._p(nota_sino(m, min(d, lim - p) * e), T0 + p * e, 0.55)
        for c in range(int(np.ceil(lim / 8))):
            dur = min(8, lim - c * 8) * e
            s._p(pad(ACORDES[c % 16], dur + 0.3), T0 + c * 8 * e, 0.22)
            for k in (0, 4):
                if c * 8 + k < lim: s._p(baixo(BAIXO[c % 16], 1.0), T0 + (c * 8 + k) * e, 0.35)
        for k in range(lim):                                     # guizo nas colcheias
            s._p(S('hat_tap'), T0 + k * e, 0.07 if k % 2 == 0 else 0.11)
            if k % 8 == 0: s._p(S('elec_triangle'), T0 + k * e, 0.12)
        if final:
            T = b1 * s.b
            s._p(nota_sino(79, 2.5), T, 0.5); s._p(pad(G, 3.2), T, 0.25); s._p(baixo(43, 2.0), T, 0.35)
    def corta(s, batida, fade=0.08):              # para seco (para o disco arranhado)
        i = int(batida * s.b * SR); f = int(fade * SR)
        s.y[i:i + f] *= np.linspace(1, 0, f)[:, None]; s.y[i + f:] = 0
    def salvar(s, saida):
        y = np.tanh(s.y * 1.1) / 1.1
        wavfile.write(saida, SR, (np.clip(y, -1, 1) * 32767).astype(np.int16)); return saida
