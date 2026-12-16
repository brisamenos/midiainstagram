# Gera o carrossel "sabor energético" (1080x1350) e o story "faltam 2 dias" (1080x1920)
# Uso: python3 artes_dia.py <pasta-saida>
import sys, os, asyncio
from playwright.async_api import async_playwright
AQUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.')
F = lambda n: f'file://{AQUI}/fotos/{n}.jpg'
T = lambda n: f'file://{AQUI}/telas/{n}.webp'
LOGO = f'file://{AQUI}/logo-600.png'

CSS = """
<link rel=stylesheet href="file://%s/kit.css">
<style>
.pg{background:#120a1c;color:#fff}
.bg{position:absolute;inset:0;background-size:cover}
.esc{position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,10,28,0) 30%%,rgba(18,10,28,.85) 62%%,#120a1c 88%%)}
.esc2{position:absolute;inset:0;background:rgba(18,10,28,.72)}
.gr{position:absolute;inset:0;opacity:.12;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence baseFrequency='.9' numOctaves='2'/></filter><rect width='200' height='200' filter='url(%%23n)'/></svg>")}
.tag{display:inline-block;font:800 30px Brico;padding:10px 26px;border-radius:40px;background:rgba(255,255,255,.14);border:2px solid rgba(255,255,255,.35)}
.lead{font:800 46px/1.15 Brico}
.sub{font:600 38px/1.25 Brico;color:#f3e9ff}
.tt.big{font-size:130px}
.bx{position:absolute;left:70px;right:70px}
.row{display:flex;align-items:center;gap:22px;background:rgba(255,255,255,.95);color:#1B0F2E;border-radius:26px;padding:24px 30px;margin-bottom:22px}
.row b{font:800 38px Brico}.row i{font:600 30px Brico;color:#7A6A8C;font-style:normal;display:block;margin-top:4px}
.dot{width:20px;height:20px;border-radius:50%%;background:linear-gradient(90deg,#FF9A00,#E91E63);flex:none}
.cel{position:absolute;border-radius:34px;overflow:hidden;border:10px solid #1B0F2E;background:#fff;box-shadow:0 30px 60px rgba(0,0,0,.5)}
.cel img{width:100%%;display:block}
.cap{position:absolute;font:800 30px Brico;text-align:center;color:#fff}
.btn{display:inline-block;font:900 92px Shoulders;text-transform:uppercase;padding:18px 54px 10px;border-radius:70px;background:linear-gradient(90deg,#FF9A00,#FF5A1F 33%%,#E91E63 66%%,#A21CAF);color:#fff;transform:rotate(-3deg)}
</style>""" % AQUI

def pagina(cls, corpo):
    return f'<!doctype html><html><head><meta charset=utf-8>{CSS}</head><body style="margin:0"><div class="pg {cls}">{corpo}</div></body></html>'

slides = []
# 1 capa
slides.append(pagina('feed', f"""
<div class=bg style="background-image:url({F('homem-preocupado-celular')});background-position:42% 20%;background-size:auto 115%"></div><div class=esc></div><div class=gr></div>
<div class=bx style="top:720px;text-align:center"><span class=tag>Meme do ano</span>
<div class=lead style="margin-top:26px">Todo delivery tem algo com</div>
<div class="tt g big" style="margin-top:10px"><span>sabor energético</span></div>
<div class=sub style="margin-top:22px">Parece sistema… mas não é.<br>Arrasta e confere o seu →</div></div>"""))
# 2 lista
itens = [('Caderninho de pedido', 'sabor energético de comanda'),
         ('Cardápio em PDF no zap', 'sabor energético de cardápio'),
         ('Áudio de 4 minutos', 'sabor energético de pedido'),
         ('"Já já sai" pela 14ª vez', 'sabor energético de previsão'),
         ('Caixa na calculadora às 3h', 'sabor energético de relatório')]
rows = ''.join(f'<div class=row><div class=dot></div><div><b>{a}</b><i>{b}</i></div></div>' for a, b in itens)
slides.append(pagina('feed', f"""
<div class=bg style="background-image:url({F('bloquinho-caneta')});background-position:30% 50%"></div><div class=esc2></div><div class=gr></div>
<div class=bx style="top:80px;text-align:center"><div class="tt g" style="font-size:96px"><span>Sabor energético</span></div>
<div class=sub style="margin-top:10px">o cardápio oficial do delivery em dezembro</div></div>
<div class=bx style="top:360px">{rows}</div>"""))
# 3 o original (telas reais)
slides.append(pagina('feed', f"""
<div class=bg style="background-image:url({F('mulher-celular-pizza')});background-position:80% 50%;filter:blur(10px) brightness(.45);transform:scale(1.1)"></div><div class=gr></div>
<div class=bx style="top:70px;text-align:center"><div class=lead>Agora o original:</div>
<div class="tt g" style="font-size:104px;margin-top:8px"><span>EstimaFood</span></div></div>
<div class=cel style="left:60px;top:330px;width:300px;height:620px"><img src="{T('tela-cardapio')}"></div>
<div class=cel style="left:390px;top:300px;width:300px;height:620px"><img src="{T('tela-confirmado')}"></div>
<div class=cel style="left:720px;top:330px;width:300px;height:620px;background:#fff"><img src="{T('comanda')}"></div>
<div class=cap style="left:60px;width:300px;top:975px">Cliente pede<br>pelo link da loja</div>
<div class=cap style="left:390px;width:300px;top:945px">Pedido confirmado,<br>cai no painel</div>
<div class=cap style="left:720px;width:300px;top:975px">Comanda sai<br>sozinha</div>
<div class=bx style="top:1150px;text-align:center"><div class=sub>+ robô no WhatsApp, Pix, cupom e relatórios</div></div>"""))
# 4 CTA
slides.append(pagina('feed', f"""
<div class=bg style="background-image:url({F('motoboy-amarelo')});background-position:45% 50%"></div><div class=esc></div><div class=gr></div>
<img class=logo src="{LOGO}" style="top:40px;width:200px;left:150px">
<div class=bx style="top:800px;text-align:center"><div class=lead>Chega de sabor energético.</div>
<div class="tt g" style="font-size:96px;margin-top:10px"><span>Delivery original</span></div>
<div style="margin-top:44px"><span class=btn>Comenta eu quero</span></div></div>"""))
# story
story = pagina('story', f"""
<div class=bg style="background-image:url({F('noel-relogio')});background-position:55% 30%"></div><div class=esc></div><div class=gr></div>
<div class=bx style="top:1080px;text-align:center"><span class=tag>Antevéspera de Natal</span>
<div class="tt g" style="font-size:150px;margin-top:26px"><span>Faltam 2 dias</span></div>
<div class=lead style="margin-top:20px">Seu cliente já tem o<br>link da sua loja?</div>
<div class=sub style="margin-top:26px">Pedido pelo link, comanda saindo sozinha<br>e robô respondendo no WhatsApp.</div>
<div style="margin-top:50px"><span class=btn style="font-size:76px">Fala com a gente</span></div></div>""")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for i, h in enumerate(slides + [story]):
            st = i == len(slides)
            pg = await b.new_page(viewport={'width': 1080, 'height': 1920 if st else 1350})
            hp=os.path.join(OUT,'_tmp.html');open(hp,'w').write(h);await pg.goto('file://'+hp); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(600)
            nome = 'story-faltam-2-dias.jpg' if st else f'carrossel-sabor-energetico-{i+1}.jpg'
            await pg.screenshot(path=os.path.join(OUT, nome), type='jpeg', quality=90)
        await b.close(); os.remove(os.path.join(OUT,'_tmp.html'))
asyncio.run(main())
