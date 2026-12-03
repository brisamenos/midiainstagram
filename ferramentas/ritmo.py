# Ritmo de leitura: garante que cada frase fique tempo suficiente na tela.
import re,copy
def palavras(*xs):
    n=0
    for x in xs:
        if isinstance(x,list): n+=palavras(*x)
        elif isinstance(x,str): n+=len(re.sub(r'<[^>]+>|&#\d+;',' ',x).split())
    return n
def ritmo(v):
    v=copy.deepcopy(v)
    for c in v['cenas']:
        tp=c['tipo']
        if tp=='gancho': c['dur']=max(c['dur'],min(4.0,round(2.0+0.22*palavras(c.get('pre',''),c['linhas']),1)),3.2)
        elif tp=='lista':
            media=palavras(*[i[1:] for i in c['itens']])/len(c['itens'])
            c['inicio']=max(c.get('inicio',0.7),1.0); c['passo']=max(c.get('passo',1.0),min(2.4,round(0.9+0.2*media,1)),1.6)
            c['dur']=round(c['inicio']+len(c['itens'])*c['passo']+2.0,1)
        elif tp=='numero': c['dur']=max(c['dur'],3.6)
        elif tp=='punch':
            c['bate']=max(c.get('bate',1.4),min(5.0,round(0.8+0.28*palavras(c['setup']),1)))
            c['dur']=max(c['dur'],round(c['bate']+3.0,1))
        elif tp=='cta': c['dur']=max(c['dur'],5.2)
    return v
