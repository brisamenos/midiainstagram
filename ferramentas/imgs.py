HEAD='''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>m</title><link rel="stylesheet" href="kit.css"><style>
body{margin:0}.emo{font-family:'Noto Color Emoji';line-height:1}
.tw{position:absolute;background:#fff;border:1px solid var(--borda);border-radius:40px;box-shadow:0 24px 50px rgba(60,20,80,.12);padding:46px 52px}
.tw .cab{display:flex;align-items:center;gap:20px;margin-bottom:30px}
.tw .av{width:92px;height:92px;border-radius:50%;background:#fff;border:2px solid var(--borda);display:grid;place-items:center;overflow:hidden}
.tw .av img{width:84px}
.tw .nm{font-weight:800;font-size:36px}.tw .us{font-size:28px;color:var(--suave)}
.ln{font-size:52px;line-height:1.3;font-weight:600;color:var(--tinta)}
.ln b{font-weight:800}
.mut{color:var(--suave)}
.rod{position:absolute;left:0;right:0;text-align:center;font-weight:800;font-size:30px;color:var(--suave)}
</style></head><body>'''
CAB='<div class="cab"><div class="av"><img src="logo-600.png"></div><div><div class="nm">EstimaFood</div><div class="us">@igorestimafood</div></div></div>'
def w(nome,classe,corpo): open(nome,'w').write(HEAD+f'<div class="pg {classe}">'+corpo+'</div></body></html>')
# I1: Ninguém / Absolutamente ninguém / cliente 23h58
w('i1.html','feed',f'''
<div class="tw" style="left:70px;right:70px;top:150px">{CAB}
 <div class="ln mut">Ninguém:</div>
 <div class="ln mut" style="margin-top:14px">Absolutamente ninguém:</div>
 <div class="ln" style="margin-top:34px"><b>O cliente às 23h58, com a cozinha já limpa:</b></div>
 <div class="bolha c" style="margin-top:26px;font-size:50px;max-width:820px">"Ainda tá aberto? Quero só um x&#8209;tudo 🙏"</div>
</div>
<div class="emo" style="position:absolute;right:120px;top:930px;font-size:220px;transform:rotate(8deg)">🫠</div>
<div style="position:absolute;left:90px;top:1000px;font-family:Caveat;font-size:66px;color:#E91E63;transform:rotate(-4deg);line-height:1.05">o dono do delivery<br>tentando sorrir</div>
<div class="rod" style="top:1250px">Marca aquele amigo que tem delivery 👇</div>''')
# I2: Expectativa x Realidade
w('i2.html','feed',f'''
<div class="tt" style="position:absolute;top:110px;left:0;right:0;text-align:center;font-size:110px"><span>Abrir um delivery</span></div>
<div class="card" style="position:absolute;left:70px;right:70px;top:270px;padding:40px 46px;display:flex;gap:34px;align-items:center">
 <div class="emo" style="font-size:170px">😎</div>
 <div><div style="font-family:Shoulders;font-weight:900;font-size:64px;text-transform:uppercase;color:#10B981">Expectativa</div>
 <div class="ln" style="font-size:46px">Ser meu próprio chefe, ter tempo livre e ficar rico.</div></div></div>
<div class="card" style="position:absolute;left:70px;right:70px;top:640px;padding:40px 46px;display:flex;gap:34px;align-items:center">
 <div class="emo" style="font-size:170px">🥵</div>
 <div><div style="font-family:Shoulders;font-weight:900;font-size:64px;text-transform:uppercase;color:#E91E63">Realidade</div>
 <div class="ln" style="font-size:44px">Atender o WhatsApp, anotar pedido, imprimir comanda, calcular troco… <b>e ainda cozinhar.</b></div></div></div>
<div style="position:absolute;left:0;right:0;top:1060px;text-align:center"><span class="pill" style="font-size:64px;padding:16px 44px 20px">Deixa o sistema fazer o resto</span></div>
<div class="rod" style="top:1200px">Comenta EU QUERO e veja como funciona 👇</div>''')
# S1: story "2026 vai ser meu ano" com pergunta
w('s1.html','story',f'''
<img class="logo" src="logo-600.png" style="top:150px;width:190px">
<div style="position:absolute;top:420px;left:0;right:0;text-align:center;font-weight:800;font-size:50px;color:var(--texto)">"2026 vai ser meu ano"</div>
<div class="tt" style="position:absolute;top:500px;left:0;right:0;text-align:center;font-size:150px"><span>Eu em</span><span class="g">dezembro:</span></div>
<div class="emo" style="position:absolute;top:840px;left:0;right:0;text-align:center;font-size:300px">🫠</div>
<div class="card" style="position:absolute;left:110px;right:110px;top:1230px;padding:40px 44px;text-align:center">
 <div style="font-weight:800;font-size:50px;line-height:1.2">Qual foi o maior perrengue do seu delivery em 2026?</div>
 <div class="txt" style="margin-top:14px;font-size:36px">Responde aqui que a gente lê todas 👇</div></div>''')
print('ok')
