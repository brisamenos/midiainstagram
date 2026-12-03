# Reels com fotos reais licenciadas (Adobe Stock) + música de fundo + poucos efeitos.
# Uso: python3 video_foto.py roteiro.json [pasta_de_trabalho]
#   A pasta de trabalho precisa ter: fotos/ (com recortes/ gerados por prep_fotos.py), telas/, kit.css, logo-600.png, gravar.js
#   Gera <nome>-final.mp4 e prévias previa-<nome>-<cena>.jpg
# Roteiro: {"musica": "jingle" | nome de sons/musicas, "cenas": [...]}  (ver motor-foto.js)
import json, sys, os, subprocess, re, numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
CSS = open(os.path.join(AQUI, 'motor-foto.css')).read()

def tempos_chat(ch):
    a = ch.get('inicio', 0.3); out = []
    for m in ch['msgs']:
        txt = re.sub(r'<[^>]+>', '', m); dur = max(0.7, len(txt) * 0.055); b = a + dur
        out.append((a, b)); a = b + 0.35
    return out

def sincronizar(v):
    """Gera a narração de cada cena (campo falas: [[voz, texto, direção], ...]) e ajusta a duração e o tempo dos textos à fala."""
    from narracao import gerar, duracao, _norm
    from concurrent.futures import ThreadPoolExecutor
    jobs = [(i, k, f) for i, c in enumerate(v['cenas']) for k, f in enumerate(c.get('falas', []))]
    with ThreadPoolExecutor(6) as ex: arqs = list(ex.map(lambda j: gerar(j[2][1], j[2][0], j[2][2] if len(j[2]) > 2 else ''), jobs))
    por_cena = {}
    for (i, k, f), a in zip(jobs, arqs): por_cena.setdefault(i, []).append((f, a, duracao(a)))
    for i, c in enumerate(v['cenas']):
        if i not in por_cena: continue
        t = c.get('falaEm', 0.35); palavras = []; narr = []
        for f, a, d in por_cena[i]:
            narr.append([a, round(t, 3)]); ws = _norm(f[1]); tot = sum(len(w) + 1 for w in ws) or 1; acc = 0
            for w in ws: palavras.append((w, t + d * acc / tot)); acc += len(w) + 1
            t += d + 0.25
        fim_fala = t - 0.25; c['narracao'] = narr
        def pos(frag, depois=0.0):
            ws = _norm(frag)
            if not ws: return None
            for j, (w, tw) in enumerate(palavras):
                if w == ws[0] and tw >= depois - 0.01 and (len(ws) < 2 or j + 1 >= len(palavras) or palavras[j + 1][0] == ws[1] or len(ws[0]) > 4): return tw
            return None
        tt = c.setdefault('tempos', {}); ini = c.get('falaEm', 0.35)
        if c.get('sobre'): tt['sobre'] = max(0.1, (pos(c['sobre']) or ini) - 0.15)
        if c.get('lead'): tt['lead'] = max(0.15, (pos(c['lead']) or ini) - 0.15)
        if c.get('tag'): tt['tag'] = max(0.1, tt.get('lead', ini) - 0.35)
        if c.get('big'):
            ws = ' '.join(c['big']).split(); t1 = pos(ws[0], tt.get('lead', 0)) or (ini + 0.45 * (fim_fala - ini))
            tl = pos(ws[-1], t1) if len(ws) > 1 else t1
            tt['big'] = max(0.3, t1 - 0.1); tt['passo'] = min(0.45, max(0.12, ((tl or t1 + 0.25 * (len(ws) - 1)) - t1) / max(1, len(ws) - 1)))
        if c.get('big2'): tt['big2'] = pos(' '.join(c['big2'])) or (fim_fala - 0.4)
        if c.get('lista'): c['lista']['tempos'] = [max(0.3, (pos(it[1]) or (ini + (k + 1) * (fim_fala - ini) / (len(c['lista']['itens']) + 1))) - 0.15) for k, it in enumerate(c['lista']['itens'])]
        if c.get('chips'): c['chipsInicio'] = ini + 0.2 * (fim_fala - ini); c['chipsPasso'] = min(1.2, max(0.5, 0.2 * (fim_fala - ini)))
        if c.get('cta'): c['ctaEm'] = max(c.get('chipsInicio', 0) + 3 * c.get('chipsPasso', 0), (pos('comenta') or fim_fala) - 0.1)
        sy = c.get('sync', {})
        if 'carimbo' in sy and c.get('comanda'): c['comanda']['carimboEm'] = pos(sy['carimbo']) or c['comanda'].get('carimboEm', 2.3)
        if 'versus' in sy and c.get('versus'): c['versus']['em'] = (pos(sy['versus']) or c['versus'].get('em', 2.0)) - 0.2
        minimo = fim_fala + c.get('folga', 1.0)
        if c.get('cta'): minimo = max(minimo, c['ctaEm'] + 2.4)
        if c.get('chat'): minimo = max(minimo, tempos_chat(c['chat'])[-1][1] + 0.8)
        c['dur'] = round(max(c.get('durMin', 2.5), minimo), 2)
    return v

def audio(v, D, saida):
    from som2 import Mixer, carregar
    mx = Mixer(D)
    mus = v.get('musica', 'jingle')
    if mus == 'jingle':
        from natal import Natal
        B = 60 / 130; fim = int(((D - 2.4) / B) // 4 * 4)
        n = Natal(130, fim + 8); n.trecho(0, fim, final=True); tmp = saida + '.mus.wav'; n.salvar(tmp)
        mx._por(mx.mus, carregar(os.path.abspath(tmp)), 0, v.get('volumeMusica', 0.9)); os.remove(tmp)
    else:
        mx.musica(mus, 0, D, inicio=v.get('musicaInicio', 0), ganho=v.get('volumeMusica', 0.5), fade_in=0.4, fade_out=1.6)
    narrado = any('narracao' in c for c in v['cenas']); voz = np.zeros_like(mx.efx)
    if narrado:
        t0 = 0
        for c in v['cenas']:
            for a, t in c.get('narracao', []): mx._por(voz, carregar(a), t0 + t, 1.0)
            t0 += c['dur']
    def kit(nome, t, g):
        mx._por(mx.efx, carregar(os.path.join(AQUI, 'sons', 'kit-cc0', nome + '.wav')), t, g)
    so_digitando = v.get('efeitos') == 'digitando'   # padrão narrado: sem whoosh/pop, só o som de digitar
    t0 = 0
    for i, c in enumerate(v['cenas']):
        tt = c.get('tempos', {})
        if so_digitando:
            if 'chat' in c and not c['chat'].get('audio'):
                for a, b in tempos_chat(c['chat']): mx.efeito('digitando', t0 + a, 0.22, corte=b - a - 0.05)
            t0 += c['dur']; continue
        if i > 0: mx.efeito('whoosh', t0 - 0.12, 0.22)
        if 'chat' in c:
            for a, b in tempos_chat(c['chat']):
                if not c['chat'].get('audio'): mx.efeito('digitando', t0 + a, 0.28, corte=b - a - 0.05)
                kit('elec_pop', t0 + b, 0.32)
        if 'bolhas' in c:
            a = c.get('bolhasInicio', 0.25); g = c.get('bolhasPasso', 0.23)
            for k in range(len(c['bolhas'])): mx.efeito('notificacao' if k % 2 == 0 else 'notificacao-2', t0 + a + k * g, 0.12, pan=(-0.4 if k % 2 else 0.4))
        if 'comanda' in c and c['comanda'].get('carimbo'):
            q = t0 + c['comanda'].get('carimboEm', 2.3); kit('perc_impact2', q, 0.45)
            if c['comanda'].get('corneta', True): mx.efeito('fracasso-corneta', q + 0.1, 0.32)
        if 'big2' in c:
            q = t0 + tt.get('big2', 2.6); mx.efeito('impacto', q, 0.42); mx.efeito('sino', q + 0.15, 0.25)
        if 'versus' in c: mx.efeito('swipe', t0 + c['versus'].get('em', 2.2), 0.3)
        if 'lista' in c:
            a = c['lista'].get('inicio', 1.0); g = c['lista'].get('passo', 1.3); tl = c['lista'].get('tempos')
            for k in range(len(c['lista']['itens'])): mx.efeito('pop', t0 + (tl[k] if tl else a + k * g), 0.22)
        if 'celular' in c:
            for tq, _, _ in c['celular'].get('toques', []): kit('elec_tick', t0 + tq, 0.35)
        if 'numero' in c and c['numero'].get('contar'):
            mx.efeito('contador', t0 + 0.4, 0.2, corte=1.0); mx.efeito('numero-pousa', t0 + 1.4, 0.3)
        if 'chips' in c:
            a = c.get('chipsInicio', 0.9); g = c.get('chipsPasso', 0.9)
            for k in range(len(c['chips'])): mx.efeito('check', t0 + a + k * g, 0.2)
        if 'cta' in c: mx.efeito('pop-desenho', t0 + c.get('ctaEm', 3.4), 0.32)
        t0 += c['dur']
    if narrado:   # música mais baixa e abaixando mais quando a voz fala; efeitos mais discretos
        e = np.abs(voz).max(1); w = int(0.3 * 44100); env = np.convolve(e > 0.02, np.ones(w) / w, 'same')
        mx.mus *= (v.get('fundoNarrado', 0.6) * (1 - 0.5 * np.clip(env * 1.5, 0, 1)))[:, None].astype(np.float32); mx.efx = mx.efx * 0.75 + voz
    mx.salvar(saida)

if __name__ == '__main__':
    arq = os.path.abspath(sys.argv[1]); pasta = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else '.')
    v = json.load(open(arq)); nome = os.path.splitext(os.path.basename(arq))[0]; os.chdir(pasta)
    if any('falas' in c for c in v['cenas']): v = sincronizar(v); json.dump(v, open(nome + '-sinc.json', 'w'), ensure_ascii=False, indent=1)
    D = round(sum(c['dur'] for c in v['cenas']), 3)
    html = f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{nome}</title><link rel="stylesheet" href="kit.css"><style>{CSS}</style></head>
<body><div class="pg story" id="pg"><div class="luz" id="luz"></div><canvas id="grao" width="360" height="640"></canvas><div class="flash" id="flash"></div></div>
<script>window.CFG={json.dumps(v, ensure_ascii=False)}</script><script>{open(os.path.join(AQUI, 'motor-foto.js')).read()}</script></body></html>'''
    open(nome + '.html', 'w').write(html)
    t = 0; ts = []
    for c in v['cenas']: ts.append(f"{round(t + c['dur'] * 0.85, 2):g}"); t += c['dur']
    subprocess.run(['node', 'quadros-pro.js', nome + '.html', 'previa-' + nome, ','.join(ts)], check=True)
    if '--previa' in sys.argv: print('prévias', ts); sys.exit()
    audio(v, D, nome + '.wav')
    subprocess.run(['node', 'gravar.js', nome + '.html', nome + '-video.mp4', str(D)], check=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', nome + '-video.mp4', '-i', nome + '.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23',
                    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', nome + '-final.mp4'], check=True)
    os.remove(nome + '-video.mp4'); print('pronto', os.path.join(pasta, nome + '-final.mp4'), D, 's')
