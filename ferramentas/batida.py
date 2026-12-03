# Batida moderna (funk/phonk brasileiro) montada com samples reais CC0 de sons/kit-cc0 (Sonic Pi / freesound).
# O roteiro do vídeo é escrito em BATIDAS: os cortes caem no tempo da música.
#   from batida import Batida
#   b = Batida(bpm=130, batidas=68)
#   b.secao(0, 8, 'intro')      # sinos + bumbo abafado + subida
#   b.secao(8, 38, 'drop')      # beat completo com melodia no cowbell
#   b.secao(38, 46, 'pausa')    # suspense: só relógio/ronco (o vídeo coloca os efeitos)
#   b.secao(46, 52, 'meio')     # só bumbo e 808
#   b.secao(52, 68, 'drop', fim=True)
#   b.salvar('trilha.wav')
import os, numpy as np, subprocess
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
SR = 44100
KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sons', 'kit-cc0')
_c = {}
def S(nome):
    if nome not in _c:
        sr, x = wavfile.read(os.path.join(KIT, nome + '.wav'))
        x = x.astype(np.float32) / (32768 if x.dtype == np.int16 else 1)
        if x.ndim == 1: x = np.stack([x, x], 1)
        _c[nome] = x
    return _c[nome]

def tom(x, semitons):  # muda a altura reamostrando
    r = 2 ** (semitons / 12); n = int(len(x) / r)
    i = np.arange(n) * r
    return np.stack([np.interp(i, np.arange(len(x)), x[:, k]) for k in range(2)], 1).astype(np.float32)

def passa_baixa(x, hz):
    sos = butter(2, hz, 'low', fs=SR, output='sos'); return sosfilt(sos, x, axis=0).astype(np.float32)

def sub808(nota_hz, dur=0.55, drive=2.6):
    n = int(dur * SR); t = np.arange(n) / SR
    f = nota_hz * (1 + 1.2 * np.exp(-t / 0.018))          # ataque com "glide"
    fase = 2 * np.pi * np.cumsum(f) / SR
    env = np.exp(-t / (dur * 0.55)); env[:200] *= np.linspace(0, 1, 200)
    y = np.tanh(drive * np.sin(fase) * env) * 0.8
    return np.stack([y, y], 1).astype(np.float32)

# Jingle Bells (domínio público, 1857) em semicolcheias: (passo, semitons a partir de Mi)
JINGLE = [(0,0),(4,0),(8,0),(16,0),(20,0),(24,0),(32,0),(36,3),(40,-4),(46,-2),(48,0)]
# melodia original curtinha (sem Natal)
GANCHO = [(0,0),(3,0),(6,3),(8,5),(11,3),(14,0),(16,-2),(19,-2),(22,0),(24,3),(28,-2),(32,0),(35,0),(38,3),(40,7),(43,5),(46,3),(48,0)]
BAIXO = [(0, 41.2), (32, 32.7), (48, 36.7)]   # Mi1, Dó1, Ré1 (Hz) por compasso

class Batida:
    def __init__(s, bpm=130, batidas=64, melodia='jingle'):
        s.b = 60 / bpm; s.st = s.b / 4; s.n = int((batidas * s.b + 2) * SR)
        s.mix = np.zeros((s.n, 2), np.float32); s.mel = np.zeros((s.n, 2), np.float32)
        s.kicks = []; s.melodia = JINGLE if melodia == 'jingle' else GANCHO
    def _p(s, buf, x, t, g=1.0):
        i = int(t * SR)
        if i >= s.n: return
        m = min(len(x), s.n - i); buf[i:i + m] += x[:m] * g
    def t(s, batida): return batida * s.b
    def secao(s, b0, b1, tipo, fim=False):
        for k in range(int(round((b1 - b0) * 4))):       # semicolcheias
            T = s.t(b0) + k * s.st; p = k % 16; p64 = k % 64
            if tipo == 'intro':
                if p in (0, 8): s._p(s.mix, passa_baixa(S('bd_808'), 300), T, 0.5)
                if p % 4 == 2: s._p(s.mix, S('hat_tap'), T, 0.12)
                for q, st in s.melodia:
                    if q == p64: s._p(s.mel, tom(S('elec_bell'), st - 2), T, 0.5)
            if tipo in ('drop', 'meio'):
                if p in (0, 3, 6, 10, 12):                     # bumbo no balanço do funk
                    s._p(s.mix, S('bd_808'), T, 0.9); s.kicks.append(T)
                    nota = [h for q, h in BAIXO if q <= p64][-1]
                    s._p(s.mix, sub808(nota, 0.42 if p in (3, 10) else 0.6), T, 0.75)
            if tipo == 'drop':
                if p in (4, 12): s._p(s.mix, S('perc_snap'), T, 0.75); s._p(s.mix, S('elec_hi_snare'), T, 0.35)
                if p % 2 == 0: s._p(s.mix, S('hat_snap'), T, 0.22 if p % 4 == 0 else 0.14)
                if p in (14, 15) and (k // 16) % 2 == 1:       # rufada de chimbal
                    for r in range(2): s._p(s.mix, S('hat_tap'), T + r * s.st / 2, 0.12)
                for q, st in s.melodia:
                    if q == p64: s._p(s.mel, np.tanh(2.2 * tom(S('drum_cowbell'), st + 5)), T, 0.32)
        if fim:
            s._p(s.mix, S('misc_cineboom'), s.t(b1) - 0.02, 0.55)
    def salvar(s, saida):
        # sidechain: melodia abaixa um pouco a cada bumbo
        env = np.ones(s.n, np.float32)
        for T in s.kicks:
            i = int(T * SR); m = int(0.18 * SR); seg = env[i:i + m]
            env[i:i + m] = np.minimum(seg, 1 - 0.45 * np.exp(-np.linspace(0, 5, len(seg))))
        y = s.mix + s.mel * env[:, None]
        y = np.tanh(y * 1.2) / 1.2
        wavfile.write(saida, SR, (np.clip(y, -1, 1) * 32767).astype(np.int16))
        return saida
