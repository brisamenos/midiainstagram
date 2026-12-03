# Mixagem com efeitos e músicas reais (CC0) da pasta sons/.
# Uso típico:
#   mx = Mixer(duracao)
#   mx.musica('now-thats-automation', 0, 10, inicio=20, ganho=0.45)
#   mx.efeito('whoosh', 1.2)
#   mx.salvar('saida.wav')        # já sai normalizado para Instagram (-14 LUFS)
import os, subprocess, numpy as np
from scipy.io import wavfile
SR = 44100
AQUI = os.path.dirname(os.path.abspath(__file__))
SONS = os.path.join(AQUI, 'sons')
_cache = {}

def carregar(caminho):
    if caminho not in _cache:
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', caminho, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'],
                             capture_output=True, check=True).stdout
        _cache[caminho] = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    return _cache[caminho]

def efeito_arq(nome): return os.path.join(SONS, 'efeitos', nome + '.wav')
def musica_arq(nome): return os.path.join(SONS, 'musicas', nome + '.mp3')

MUSICA_DO_ESTILO = {'normal': 'now-thats-automation', 'comedia': 'happy-adventure', 'natal': 'magic-town',
                    'reveillon': 'power-of-the-beat', 'calma': 'casual-afternoon'}

class Mixer:
    def __init__(s, dur):
        s.N = int(SR * dur); s.dur = dur
        s.efx = np.zeros((s.N, 2), np.float32); s.mus = np.zeros((s.N, 2), np.float32)
        s.duck = []  # (t, intensidade) — abaixa a música nos impactos

    def _por(s, buf, sig, t, g):
        i = int(t * SR)
        if i >= s.N or i + len(sig) <= 0: return
        if i < 0: sig = sig[-i:]; i = 0
        n = min(len(sig), s.N - i); buf[i:i + n] += sig[:n] * g

    def efeito(s, nome, t, ganho=0.8, duck=0.0, pan=0.0, corte=None):
        sig = carregar(efeito_arq(nome))
        if corte: sig = sig[:int(corte * SR)]
        if pan: sig = sig * np.array([1 - max(pan, 0), 1 + min(pan, 0)], np.float32)
        s._por(s.efx, sig, t, ganho)
        if duck: s.duck.append((t, duck))

    def musica(s, nome, t0, t1, inicio=0.0, ganho=0.45, fade_in=0.25, fade_out=0.6):
        sig = carregar(musica_arq(nome)); n = int((t1 - t0) * SR); a = int(inicio * SR)
        trecho = np.concatenate([sig[a:], sig] * 3)[:n].copy()  # repete se a música acabar
        fi, fo = int(fade_in * SR), int(fade_out * SR)
        if fi: trecho[:fi] *= np.linspace(0, 1, fi)[:, None]
        if fo: trecho[-fo:] *= np.linspace(1, 0, fo)[:, None]
        s._por(s.mus, trecho, t0, ganho)

    def salvar(s, saida, lufs=-14):
        env = np.ones(s.N, np.float32)
        for t, k in s.duck:  # abaixa a música por ~0,6 s em cada impacto
            i = int(t * SR); m = int(0.6 * SR)
            if i >= s.N: continue
            seg = env[i:i + m]; curva = 1 - k * np.exp(-np.linspace(0, 4, len(seg)))
            env[i:i + m] = np.minimum(seg, curva)
        mix = s.mus * env[:, None] + s.efx
        mix = np.tanh(mix * 1.1) / 1.1
        tmp = saida + '.cru.wav'
        wavfile.write(tmp, SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', f'loudnorm=I={lufs}:TP=-1.2:LRA=11', '-ar', str(SR), saida], check=True)
        os.remove(tmp)
