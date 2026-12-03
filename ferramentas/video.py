# Cria um Reels de meme a partir de um roteiro JSON.
# Uso:  python3 video.py roteiro.json   ->  gera <nome>.html, <nome>.wav e <nome>-final.mp4 (1080x1920, 30 fps, com som)
# Formato do roteiro: veja exemplos/ (cenas: gancho, lista, numero, punch, cta; som: normal | natal | reveillon)
import json,sys,os,subprocess
from ritmo import ritmo
AQUI=os.path.dirname(os.path.abspath(__file__))
CSS='''body{margin:0}.emo{font-family:'Noto Color Emoji';line-height:1}
.cena{position:absolute;inset:0;opacity:0;overflow:hidden}
.enf{position:absolute;inset:0}.pt{position:absolute;left:0;top:0}
.big{position:absolute;left:0;right:0;text-align:center}
.pre,.rot{position:absolute;left:60px;right:60px;text-align:center;font-weight:800;font-size:52px}
.setup{position:absolute;left:100px;right:100px;text-align:center;font-weight:800;font-size:62px;line-height:1.2}
.it{position:absolute;left:80px;right:80px;display:flex;align-items:center;gap:26px;background:#fff;border-radius:30px;padding:24px 32px;font-weight:800;font-size:44px;line-height:1.12;color:var(--tinta);box-shadow:0 18px 40px rgba(0,0,0,.28)}
.it .emo{font-size:62px;flex:none}.it small{display:block;font-weight:600;font-size:34px;color:var(--texto);margin-top:4px}
.big.tt span{white-space:nowrap}'''
def batidas(c):
    if c['tipo']=='lista': return [c.get('inicio',0.7)+i*c.get('passo',1.0) for i in range(len(c['itens']))]
    if c['tipo']=='punch': return [c.get('bate',1.4)]
    return [0.05]
def audio(nome,v):
    """Trilha com efeitos e músicas reais (CC0) de sons/. Estilos: normal, comedia, natal, reveillon."""
    from som2 import Mixer, MUSICA_DO_ESTILO
    est=v.get('som','normal'); D=sum(c['dur'] for c in v['cenas']); mx=Mixer(D); t0=0
    trilha=MUSICA_DO_ESTILO.get(est,'now-thats-automation'); ini=v.get('musicaInicio',12.0); tm=None
    def fecha_musica(ate):
        nonlocal tm
        if tm is not None and ate-tm>0.3: mx.musica(trilha,tm,ate,inicio=ini+tm,ganho=0.42)
        tm=None
    for c in v['cenas']:
        d=c['dur']; tp=c['tipo']; escuro=c.get('fundo','creme')!='creme'
        mx.efeito('whoosh',t0-0.15,0.55)
        if tp=='punch' and escuro:            # suspense: corta a música, relógio + subida, impacto na piada
            fecha_musica(t0); b=c.get('bate',1.4)
            mx.efeito('relogio',t0,0.35,corte=b); mx.efeito('ronco-grave',t0,0.25,corte=b)
            mx.efeito('subida-2s',t0+b-2.0,0.6); mx.efeito('impacto',t0+b,0.95); mx.efeito('grave-808',t0+b,0.7)
            if est=='comedia' or c.get('risada'): mx.efeito('tum-dum-tss',t0+b+0.9,0.7)
            tm=t0+b
        elif tp=='punch':
            if tm is None: tm=t0
            b=c.get('bate',1.4); mx.efeito('subida-1s',t0+b-1.0,0.45); mx.efeito('pop-bolha',t0+b,0.8,duck=0.5); mx.efeito('grave-808-curto',t0+b,0.5)
        else:
            if tm is None: tm=t0
            if tp=='gancho': mx.efeito('boom',t0+0.05,0.8,duck=0.6)
            if tp=='lista':
                for i,x in enumerate(batidas(c)): mx.efeito('pop',t0+x,0.8,duck=0.3,pan=(-0.3 if i%2 else 0.3)); mx.efeito('swipe',t0+x-0.12,0.35)
            if tp=='numero': mx.efeito('contador',t0+0.2,0.5,corte=0.9); mx.efeito('numero-pousa',t0+1.0,0.8,duck=0.4)
            if tp=='cta': mx.efeito('vinheta',t0+0.1,0.6,duck=0.4); mx.efeito('pop-desenho',t0+1.9,0.7)
        if est=='natal' and tp in ('gancho','cta'): mx.efeito('brilho',t0+0.2,0.45); mx.efeito('sino',t0+0.4,0.3)
        if est=='reveillon' and c.get('enfeite')=='fogos': mx.efeito('fogos',t0+0.2,0.55); mx.efeito('estouro-festa',t0+0.1,0.5)
        t0+=d
    fecha_musica(D)
    mx.salvar(nome+'.wav')

if __name__=='__main__':
    arq=os.path.abspath(sys.argv[1]); v=ritmo(json.load(open(arq))); nome=os.path.splitext(os.path.basename(arq))[0]
    os.chdir(AQUI)
    html=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{nome}</title><link rel="stylesheet" href="kit.css"><style>{CSS}</style></head>
<body><div class="pg story" id="pg"></div><script>window.CFG={json.dumps(v,ensure_ascii=False)}</script><script src="motor.js"></script></body></html>'''
    open(nome+'.html','w').write(html)
    D=round(sum(c['dur'] for c in v['cenas']),2)
    audio(nome,v)
    t=0;ts=[]
    for c in v['cenas']: ts.append(f"{round(t+c['dur']*0.9,2):g}"); t+=c['dur']
    subprocess.run(['node','quadros.js',nome+'.html','previa-'+nome,','.join(ts)],check=True)
    subprocess.run(['node','gravar.js',nome+'.html',nome+'-video.mp4',str(D)],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',nome+'-video.mp4','-i',nome+'.wav','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',nome+'-final.mp4'],check=True)
    print('pronto',os.path.join(AQUI,nome+'-final.mp4'),D,'s; prévias:',['previa-'+nome+'-'+x+'.jpg' for x in ts])
