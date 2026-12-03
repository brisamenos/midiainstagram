# Cria um Reels de meme a partir de um roteiro JSON.
# Uso:  python3 video.py roteiro.json   ->  gera <nome>.html, <nome>.wav e <nome>-final.mp4 (1080x1920, 30 fps, com som)
# Formato do roteiro: veja exemplos/ (cenas: gancho, lista, numero, punch, cta; som: normal | natal | reveillon)
import json,sys,os,subprocess
from som import *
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
    est=v.get('som','normal'); D=sum(c['dur'] for c in v['cenas']); mx=Mix(D); t0=0
    bpm={'natal':112,'reveillon':124,'normal':118}[est]
    for c in v['cenas']:
        d=c['dur']; tp=c['tipo']
        if tp=='punch' and c.get('fundo','creme')!='creme':   # suspense até a batida
            b=c.get('bate',1.4); mx.add(drone(b+0.3,0.12,36),t0)
            for k in range(int(b/0.25)): mx.add(tique(0.12),t0+k*0.25)
            mx.add(whoosh(0.35,0.22),t0+b-0.3); mx.add(hit(0.85),t0+b)
            groove(mx,t0+b,t0+d,bpm=bpm)
        elif tp=='punch':
            b=c.get('bate',1.4); mx.add(pad((60,64,67),b,0.05),t0); mx.add(whoosh(0.35,0.2),t0+b-0.3); mx.add(pop(0.6,1100),t0+b)
            groove(mx,t0+b,t0+d,bpm=bpm)
        else:
            groove(mx,t0,t0+d,bpm=bpm)
            if tp=='lista':
                for x in batidas(c): mx.add(whoosh(0.25,0.15),t0+x-0.22); mx.add(pop(0.55,800+60*int(x)),t0+x)
            if tp=='numero': mx.add(whoosh(0.5,0.25),t0); mx.add(hit(0.6),t0+0.15)
            if tp=='gancho': mx.add(pop(0.5,900),t0+0.1)
            if tp=='cta': mx.add(tada(0.28),t0)
        if est=='natal':
            B=60/bpm; k=0
            while t0+k*B/2<t0+d: mx.add(guizo(0.09 if k%2 else 0.13),t0+k*B/2); k+=1
            if tp in ('gancho','cta'): jingle(mx,t0+0.2,bpm,0.15,ate=t0+d)
        if est=='reveillon' and c.get('enfeite')=='fogos':
            for k,x in enumerate((0.3,1.1,1.9)): mx.add(boom(0.45),t0+x,1,(-0.5,0.5,0)[k])
        t0+=d
    mx.save(nome+'.wav')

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
