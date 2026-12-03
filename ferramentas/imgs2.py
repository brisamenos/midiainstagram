from imgs import HEAD,CAB
import os
os.makedirs('l2',exist_ok=True)
def w(nome,classe,corpo,fundo=''): open('l2/'+nome+'.html','w').write(HEAD.replace('href="kit.css"','href="../kit.css"').replace('</style>','.pg img.logo,.av img{}\n</style>')+f'<div class="pg {classe}" style="{fundo}">'+corpo.replace('src="logo-600.png"','src="../logo-600.png"')+'</div></body></html>')
NATAL='background:radial-gradient(70% 45% at 50% 25%,#8E1B2E,transparent 72%),#3D0A14;color:#fff'
VERDE='background:radial-gradient(70% 45% at 50% 25%,#1F6B45,transparent 72%),#0C2B1C;color:#fff'
NOITE='background:radial-gradient(70% 45% at 50% 25%,#1E3A8A,transparent 72%),#070B22;color:#fff'
def neve(n=60,h=1350):
    return ''.join(f'<div style="position:absolute;left:{(i*149)%1080}px;top:{(i*263)%h}px;width:{4+(i*7)%9}px;height:{4+(i*7)%9}px;border-radius:50%;background:rgba(255,255,255,.75)"></div>' for i in range(n))
def tit(linhas,top,tam,grad_de=1,branco=False):
    return f'<div class="tt" style="position:absolute;top:{top}px;left:0;right:0;text-align:center;font-size:{tam}px">'+''.join(f'<span class="{"g" if i>=grad_de else ""}" style="{"color:#fff" if branco and i<grad_de else ""}">{x}</span>' for i,x in enumerate(linhas))+'</div>'
LOGO=lambda top,wd=180:f'<img class="logo" src="logo-600.png" style="top:{top}px;width:{wd}px">'
CONT=lambda a,b,cor='var(--suave)':f'<div class="cont" style="color:{cor}"><b>{a}</b> / {b}</div>'
ARR='<div class="arr">arrasta →</div>'
# ── C1 carrossel: 5 ideias de Natal (3 lâminas)
w('c1-1','feed',neve()+LOGO(70,170)+tit(['Natal chegando:','5 ideias pra','vender mais','no delivery'],300,138,1,True)+'<div class="emo" style="position:absolute;left:0;right:0;top:1000px;text-align:center;font-size:170px">🎄🛵</div>'+CONT(1,3,'#FFD1DC')+'<div class="arr" style="color:#FFD1DC">arrasta →</div>',NATAL)
ide=[('🍔','Combo de Natal','Lanche + sobremesa + refri num preço só.'),('📅','Encomenda da ceia','Abra pedidos agendados para o dia 24 e 31.'),('📸','Cardápio com foto','Banner de promoção e fotos de Natal no topo.'),('🕘','Horário especial','Avise no Instagram e no WhatsApp quando vai abrir.'),('🎁','Cupom de confraternização','Desconto para pedidos grandes de empresas.')]
it=''.join(f'<div class="card" style="padding:24px 30px;display:flex;gap:24px;align-items:center"><span class="emo" style="font-size:66px">{e}</span><div><div style="font-weight:800;font-size:40px;line-height:1.1">{a}</div><div class="txt" style="font-size:31px;margin-top:4px">{b}</div></div></div>' for e,a,b in ide)
w('c1-2','feed',tit(['5 ideias pro Natal'],80,104,0)+f'<div style="position:absolute;left:70px;right:70px;top:230px;display:flex;flex-direction:column;gap:20px">{it}</div>'+CONT(2,3))
w('c1-3','feed',neve()+LOGO(110,200)+tit(['Tudo isso','no seu cardápio','digital'],420,140,1,True)+'<div class="txt" style="position:absolute;left:120px;right:120px;top:880px;text-align:center;font-size:42px;color:#FFE4EA">Combos, pedidos agendados, banner de promoção e cupom. <b style="color:#fff">Tudo no EstimaFood.</b></div><div style="position:absolute;left:0;right:0;top:1110px;text-align:center"><span class="pill" style="font-size:84px;padding:16px 48px 22px">Comenta eu quero</span></div>'+CONT(3,3,'#FFD1DC'),NATAL)
# ── C2 carrossel: checklist Natal e Réveillon
w('c2-1','feed',LOGO(70,170)+tit(['Checklist do','delivery pro','Natal e','Réveillon'],300,150,2,True)+'<div class="emo" style="position:absolute;left:0;right:0;top:1000px;text-align:center;font-size:170px">✅🎆</div>'+CONT(1,3,'#C7D2FE')+'<div class="arr" style="color:#C7D2FE">arrasta →</div>',NOITE)
chk=[('Estoque reforçado','carne, pão, embalagem e bebida'),('Horário especial avisado','no Instagram, WhatsApp e cardápio'),('Combo de fim de ano','pronto e com foto'),('Motoboy extra confirmado','para o dia 24 e o dia 31'),('Cardápio atualizado','sem item esgotado aparecendo'),('Comanda automática','pra não errar pedido no pico')]
ck=''.join(f'<div class="card" style="padding:22px 28px;display:flex;gap:22px;align-items:center"><span style="flex:none;width:54px;height:54px;border-radius:14px;border:4px solid #E91E63"></span><div><div style="font-weight:800;font-size:38px;line-height:1.1">{a}</div><div class="txt" style="font-size:29px">{b}</div></div></div>' for a,b in chk)
w('c2-2','feed',tit(['Salva pra conferir:'],70,100,0)+f'<div style="position:absolute;left:70px;right:70px;top:210px;display:flex;flex-direction:column;gap:16px">{ck}</div>'+CONT(2,3))
w('c2-3','feed',LOGO(110,200)+tit(['Falta a','comanda','automática?'],420,150,1,True)+'<div class="txt" style="position:absolute;left:120px;right:120px;top:900px;text-align:center;font-size:42px;color:#E0E7FF">O pedido chega no painel e <b style="color:#fff">a comanda sai sozinha na impressora.</b></div><div style="position:absolute;left:0;right:0;top:1110px;text-align:center"><span class="pill" style="font-size:84px;padding:16px 48px 22px">Comenta eu quero</span></div>'+CONT(3,3,'#C7D2FE'),NOITE)
# ── Memes de feed
w('m3-pave','feed',f'''<div class="tw" style="left:70px;right:70px;top:170px">{CAB}
 <div class="ln">Tio no Natal:</div><div class="bolha c" style="margin-top:16px;font-size:50px">"É pavê ou é pra comer?" 🍮</div>
 <div class="ln" style="margin-top:40px">Dono de delivery, lendo a 15ª mensagem "quanto custa?" sem nenhum pedido:</div>
 <div class="bolha l" style="margin-top:16px;font-size:50px">"É pedido ou é só pergunta?" 🙂</div></div>
<div class="rod" style="top:1240px">Marca o amigo que vive isso 👇</div>''')
w('m4-papai-noel','feed',f'''{tit(['Papai Noel','vs dono de delivery'],90,110,1)}
<div class="card" style="position:absolute;left:70px;right:70px;top:340px;padding:36px 40px;display:flex;gap:30px;align-items:center"><div class="emo" style="font-size:150px">🎅</div>
 <div><div style="font-weight:800;font-size:50px;line-height:1.15">Trabalha <b>uma noite</b> por ano</div><div class="txt" style="font-size:34px;margin-top:6px">e tem duende ajudando</div></div></div>
<div class="card" style="position:absolute;left:70px;right:70px;top:700px;padding:36px 40px;display:flex;gap:30px;align-items:center"><div class="emo" style="font-size:150px">🥵</div>
 <div><div style="font-weight:800;font-size:50px;line-height:1.15">Trabalha <b>todas as noites</b> de dezembro</div><div class="txt" style="font-size:34px;margin-top:6px">e ainda anota pedido no papel</div></div></div>
<div style="position:absolute;left:0;right:0;top:1090px;text-align:center"><span class="pill" style="font-size:60px;padding:14px 40px 18px">Pelo menos um duende digital?</span></div>
<div class="rod" style="top:1230px">Comenta EU QUERO 👇</div>''')
w('m5-tia','feed',f'''<div class="tw" style="left:70px;right:70px;top:170px">{CAB}
 <div class="ln">A tia na ceia de Natal:</div><div class="bolha c" style="margin-top:16px;font-size:50px">"E o delivery, tá dando muito dinheiro?"</div>
 <div class="ln" style="margin-top:40px">Eu, que paguei taxa de aplicativo em quase todo pedido do ano:</div></div>
<div class="emo" style="position:absolute;left:0;right:0;top:1000px;text-align:center;font-size:190px">🙂🫠</div>
<div class="rod" style="top:1250px">Em 2027 a resposta pode ser outra 👀</div>''')
w('m7-13-salario','feed',tit(['13º caiu.','Cliente com fome.','Seu cardápio','tá pronto?'],150,138,2)+'<div class="emo" style="position:absolute;left:0;right:0;top:770px;text-align:center;font-size:190px">💰🍔</div><div class="txt" style="position:absolute;left:120px;right:120px;top:1010px;text-align:center;font-size:42px">Dezembro é o mês em que o cliente <b>mais pede.</b> Não deixa pedido escapar.</div><div class="rod" style="top:1230px">Comenta EU QUERO 👇</div>')
# ── Stories 18h
SETA='<div style="position:absolute;left:0;right:0;top:1700px;text-align:center;font-weight:600;font-size:32px;COR">responde aqui embaixo<br><span class="emo" style="font-size:52px">👇</span></div>'
def opc(lista,top,branco=False):
    return f'<div style="position:absolute;left:120px;right:120px;top:{top}px;display:flex;flex-direction:column;gap:26px">'+''.join(f'<div class="card" style="color:var(--tinta);padding:30px 40px;font-weight:800;font-size:50px;display:flex;align-items:center;gap:26px"><span class="emo" style="font-size:66px">{e}</span>{t}</div>' for e,t in lista)+'</div>'
w('s2-abre-24','story',neve(90,1920)+LOGO(150,190)+tit(['Seu delivery','vai abrir','no dia 24?'],430,150,1,True)+opc([('🎄','Sim, vou abrir'),('😴','Não, vou descansar')],990)+SETA.replace('COR','color:#FFD1DC'),NATAL)
w('s3-simpatia','story',LOGO(150,190)+tit(['Qual sua','simpatia de','Ano Novo?'],430,150,1,True)+opc([('🍇','12 uvas'),('🌊','7 ondas'),('⚪','Roupa branca'),('🍃','Louro na carteira')],930)+SETA.replace('COR','color:#C7D2FE').replace('responde aqui embaixo','responde com o emoji'),NOITE)
w('s4-combo','story',neve(90,1920)+LOGO(150,190)+tit(['Já montou','o combo','de Natal?'],430,160,1,True)+'<div class="emo" style="position:absolute;left:0;right:0;top:1000px;text-align:center;font-size:220px">🍔🍟🥤</div><div class="txt" style="position:absolute;left:120px;right:120px;top:1300px;text-align:center;font-size:46px;color:#DCFCE7">Manda a foto aqui que <b style="color:#fff">a gente dá uma dica</b> 👀</div>'+SETA.replace('COR','color:#BBF7D0'),VERDE)
w('s5-sextou','story',LOGO(150,190)+tit(['Sextou de','dezembro!'],430,170,1)+'<div class="emo" style="position:absolute;left:0;right:0;top:780px;text-align:center;font-size:200px">🎄🛵</div><div style="position:absolute;left:100px;right:100px;top:1060px;text-align:center;font-weight:800;font-size:58px;line-height:1.2">Quantos pedidos você espera hoje?</div>'+opc([('📦','Até 30'),('🔥','Mais de 30')],1250)+SETA.replace('COR','color:#3B2A52'))
w('s6-pave','story',neve(90,1920)+LOGO(150,190)+tit(['A pergunta','mais importante','do Natal:'],430,140,1,True)+opc([('🍮','É pavê'),('😋','É pacumê')],1000)+SETA.replace('COR','color:#FFD1DC'),NATAL)
w('s7-faltam','story',neve(90,1920)+LOGO(150,190)+'<div style="position:absolute;top:430px;left:0;right:0;text-align:center;font-weight:800;font-size:56px;color:#FFE4EA">Faltam</div>'+tit(['12 dias'],500,300,0)+'<div style="position:absolute;top:840px;left:0;right:0;text-align:center;font-weight:800;font-size:64px">pro Natal 🎄</div><div style="position:absolute;left:110px;right:110px;top:1050px;text-align:center;font-weight:800;font-size:58px;line-height:1.2">Seu delivery já tá pronto pro movimento?</div><div style="position:absolute;left:0;right:0;top:1330px;text-align:center"><span class="pill" style="font-size:110px;padding:16px 56px 24px;transform:rotate(-3deg)">Eu quero</span></div>'+SETA.replace('COR','color:#FFD1DC').replace('responde aqui embaixo','responde EU QUERO aqui'),NATAL)
print('ok')
