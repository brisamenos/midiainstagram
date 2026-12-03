// Motor de Reels com FOTOS REAIS (padrão aprovado pelo Igor em dez/2026)
// Lê window.CFG = {cenas:[...]} e desenha cada quadro com render(t).
// Cada cena: dur (s), foto (nome em fotos/, sem .jpg) ou cor, pos (object-position), modo ('paralaxe'|'dolly'|'zoom'),
// texto: tag, lead, big [linhas], sobre (frase no topo), textoTopo (y), tamBig
// sobreposições (uma ou mais): chat, bolhas, comanda, celular, carregando, versus, lista, chips, cta, numero, neve
const $=s=>document.querySelector(s);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const eo=x=>1-Math.pow(1-cl(x),3);
const back=x=>{x=cl(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const rnd=(i,k)=>{const x=Math.sin(i*127.1+k*311.7)*43758.5453;return x-Math.floor(x)};
const CORES={roxo:'radial-gradient(70% 45% at 50% 40%,#46207A,transparent 72%),#120822',vermelho:'radial-gradient(75% 50% at 50% 35%,#B3122E,transparent 75%),#3A0510',
  verde:'radial-gradient(70% 45% at 50% 35%,#1F6B45,transparent 72%),#0C2B1C',noite:'radial-gradient(70% 45% at 50% 30%,#1E3A8A,transparent 72%),#070B22',
  laranja:'linear-gradient(160deg,#FF8A00,#FF3D6E 60%,#C026D3)',creme:'radial-gradient(60% 40% at 90% 8%,rgba(255,138,0,.22),transparent 70%),#FFF7F1'};
function el(tag,cls,html,st,pai){const e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;if(st)e.style.cssText=st;if(pai)pai.appendChild(e);return e}
function palavras(pai,linhas,gr,st){const b=el('div','big'+(gr?' gr':''),null,st,pai);
  b.innerHTML=linhas.map(l=>`<span class="ln">${l.split(' ').map(w=>`<span class="w">${w}</span>`).join(' ')}</span>`).join('');return [...b.querySelectorAll('.w')]}
const S=[];let T=0;
function camadasFoto(c,cam){
  const nome=c.foto, pos=c.pos||'50% 50%';
  if(c.modo==='plano'){const f=el('img','camada',null,`object-position:${pos}`,cam);f.src=`fotos/${nome}.jpg`;return {f}}
  const b=el('img','camada',null,`object-position:${pos};filter:blur(${c.desfoque??7}px) brightness(${c.brilho??.82})`,cam);b.src=`fotos/recortes/${nome}-fundo.jpg`;
  const s=el('img','camada',null,`object-position:${pos}`,cam);s.src=`fotos/recortes/${nome}-full.png`;
  b.style.transformOrigin=s.style.transformOrigin=c.origem||'50% 45%';return {b,s}}
function montar(){
  const pg=$('#pg');
  CFG.cenas.forEach((c,ci)=>{
    const d=el('div','cena',null,null,pg); const cam=el('div','cam',null,null,d); const s={c,d,cam,t0:T,ci,P:{}};
    d.style.background=CORES[c.cor||'roxo']||c.cor;
    if(c.foto) s.L=camadasFoto(c,cam);
    if(c.bokeh){s.bk=[];const box=el('div','abs',null,null,cam);for(let i=0;i<14;i++){const p=el('div','bok',null,null,box);const r=60+rnd(i,1)*160;p.style.cssText+=`width:${r}px;height:${r}px;background:${c.bokeh[i%c.bokeh.length]};opacity:${.3+rnd(i,2)*.35}`;s.bk.push({p,x:rnd(i,3)*1080,y:rnd(i,4)*1920,vx:(rnd(i,5)-.5)*50,vy:(rnd(i,6)-.5)*40})}}
    if(c.recorte){const r=el('img','recorte',null,c.recorteSt||'height:1150px;left:50%;top:770px;transform:translateX(-50%)',cam);r.src=`fotos/recortes/${c.recorte}-rec.png`;s.P.rec=r}
    if(c.neve){s.nv=[];const box=el('div','abs',null,null,cam);for(let i=0;i<55;i++){const p=el('div','neve',null,null,box);const r=4+(i*7)%10;p.style.width=p.style.height=r+'px';s.nv.push({p,x:(i*149)%1080,y:(i*263)%1920,v:60+(i*37)%110,ph:i*.7})}}
    // versus: segunda foto na metade de baixo
    if(c.versus){const v=c.versus;s.vs={};
      ['a','b'].forEach((k,i)=>{const box=el('div','metade',null,`top:${i*960}px`,cam);const im=el('img','camada',null,`object-position:${(i?v.pos2:v.pos1)||'50% 50%'}`,box);im.src=`fotos/${i?v.foto2:v.foto1}.jpg`;
        const r=el('div','rotulo'+(i?' r2':''),i?v.rot2:v.rot1,i?'bottom:40px':'top:40px',box);s.vs[k]={box,im,r}});
      el('div','divisor',null,null,cam)}
    if(!c.semSombra&&(c.foto||c.versus)){el('div','somb b',null,c.sombra||null,cam);if(c.sobre)el('div','somb c',null,null,cam);el('div','vin',null,null,cam)}
    // chat do WhatsApp com "digitando…"
    if(c.chat){const ch=c.chat;const box=el('div','chat',`<div class="top"><div class="av">${ch.nome[0]}</div><div><div class="nm">${ch.nome}</div><div class="st">online</div></div></div><div class="corpo"></div><div class="campo"><span class="dig"></span><span class="cursor"></span></div>`,`top:${ch.y||720}px`,cam);
      s.P.chat=box;s.msgs=ch.msgs.map(m=>{const x=el('div','msg',`${m}<small>20:4${Math.floor(rnd(m.length,1)*9)}</small>`,null,box.querySelector('.corpo'));el('br',null,null,null,box.querySelector('.corpo'));return x})}
    if(c.bolhas){s.bol=c.bolhas.map(([q,x,l,tp])=>el('div','zap',`<b>${q}</b>${x}`,`left:${l}px;top:${tp}px`,cam));s.P.badge=el('div','badge','1',null,cam)}
    if(c.comanda){const k=c.comanda;s.P.cmd=el('div','comanda'+(k.img?' img':''),k.img?`<img src="telas/${k.img}.webp">`:k.linhas.join('<br>'),k.st||'',cam);if(k.carimbo)s.P.carimbo=el('div','carimbo',k.carimbo,null,s.P.cmd)}
    if(c.celular){const k=c.celular;const f=el('div','fone',`<div class="tela"><img src="telas/${k.tela}.webp"></div><div class="ilha"></div>`,`left:${k.x??260}px;top:${k.y??260}px;width:${k.w??560}px;height:${(k.w??560)*2.1}px`,cam);
      s.P.fone=f;s.P.foneImg=f.querySelector('img');if(k.toques){s.P.toque=el('div','toque',null,null,f)}}
    if(c.carregando){const k=c.carregando;s.P.load=el('div','load',`<div class="lt">${k.texto}</div><div class="barra"><i></i></div><div class="pc">0%</div>`,`top:${k.y||420}px`,cam)}
    if(c.lista){s.li=c.lista.itens.map((it,i)=>el('div','item',`<img src="fotos/${it[0]}.jpg" style="object-position:${it[3]||'50% 30%'}"><div><b>${it[1]}</b>${it[2]?`<small>${it[2]}</small>`:''}</div>`,`top:${(c.lista.top||560)+i*(c.lista.passoY||230)}px`,cam))}
    if(c.numero){const k=c.numero;s.P.num=el('div','numero',`<div class="nr">${k.rot}</div><div class="nv">${k.valor}</div>${k.desc?`<div class="nd">${k.desc}</div>`:''}`,`top:${k.y||560}px`,cam)}
    if(c.logo)s.P.logo=el('img','logo',null,`top:${c.logoTop||80}px;width:${c.logoW||190}px`,cam),s.P.logo.src='logo-600.png';
    // bloco de texto
    if(c.sobre)s.P.sobre=el('div','leg lead',c.sobre,`top:${c.sobreTop||170}px;font-size:${c.sobreTam||54}px`,cam);
    const tb=el('div','leg',null,`top:${c.textoTopo||1250}px`,cam);s.tb=tb;
    if(c.tag)s.P.tag=el('div','tag',c.tag,null,tb);
    if(c.lead)s.P.lead=el('div','lead',c.lead,null,tb);
    if(c.big)s.W=palavras(tb,c.big,c.gr!==false,`margin-top:12px;font-size:${c.tamBig||136}px`);
    if(c.big2)s.W2=palavras(tb,c.big2,true,`margin-top:14px;font-size:${c.tamBig2||160}px`);
    if(c.chips){s.ch=c.chips.map(x=>el('div','chip',`<i>✓</i>${x}`,null,tb));tb.style.textAlign='left';tb.style.left='110px';tb.style.right='110px'}
    if(c.cta)s.P.cta=el('div','leg',`<span class="pillx">${c.cta}</span>`,`top:${c.ctaTop||1665}px`,cam);
    S.push(s);T+=c.dur;
  });
  window.DURACAO=T;
}
const inn=(e,d,dy=40)=>{if(!e)return;e.style.opacity=cl(d/0.18);e.style.transform=`translateY(${(1-eo(d/0.4))*dy}px)`};
const pop=(e,d,s0=0.6)=>{e.style.opacity=cl(d/0.12);e.style.transform=`scale(${d<0?s0:s0+(1-s0)*back(d/0.45)})`};
function bate(ws,d,passo,forte){ws.forEach((w,i)=>{const q=d-i*passo;w.style.opacity=q>=0?1:0;w.style.transform=`scale(${q>=0?1+(forte?0.9:0.5)*(1-eo(q/0.16)):1}) translateY(${q>=0?(1-eo(q/0.16))*-18:0}px)`})}
const gc=()=>$('#grao').getContext('2d');let GI=null;
function grao(f){const g=gc();if(!GI)GI=g.createImageData(360,640);let s=f*9301+49297;const D=GI.data;for(let i=0;i<D.length;i+=4){s=(s*1103515245+12345)&0x7fffffff;const v=(s>>16)&255;D[i]=D[i+1]=D[i+2]=v;D[i+3]=255}g.putImageData(GI,0,0)}
// degradê contínuo na linha inteira (cada palavra mostra o seu pedaço), calculado depois que as fontes carregam
let GRAD=false;
function ajustarGrad(){document.querySelectorAll('.gr .ln').forEach(ln=>{const ws=[...ln.querySelectorAll('.w')];if(!ws.length)return;
  const x0=Math.min(...ws.map(w=>w.offsetLeft)),x1=Math.max(...ws.map(w=>w.offsetLeft+w.offsetWidth));
  ws.forEach(w=>{w.style.backgroundSize=`${x1-x0}px 100%`;w.style.backgroundPosition=`${x0-w.offsetLeft}px 0`})});GRAD=true}
function render(t){
  if(!GRAD&&document.fonts&&document.fonts.status==='loaded')ajustarGrad();
  grao(Math.round(t*30)); let fl=0;
  $('#luz').style.background=`radial-gradient(40% 30% at ${20+Math.sin(t*0.7)*25}% ${15+Math.cos(t*0.5)*10}%,rgba(255,150,60,.22),transparent 70%),radial-gradient(35% 28% at ${85+Math.cos(t*0.6)*15}% ${80+Math.sin(t*0.4)*12}%,rgba(255,60,140,.18),transparent 70%)`;
  S.forEach(s=>{const c=s.c,d=t-s.t0,vis=d>=0&&d<c.dur;s.d.style.opacity=vis?1:0;if(!vis)return;const P=s.P,p=d/c.dur,dout=c.dur-d;
    // transição: zoom com desfoque na entrada e na saída
    let z=1,bl=0;if(s.ci>0&&d<0.22){const k=1-eo(d/0.22);z+=0.22*k;bl=14*k}
    if(s.ci<S.length-1&&dout<0.14){const k=1-dout/0.14;z+=0.18*k*k;bl=Math.max(bl,12*k*k)}
    s.d.style.transform=`scale(${z})`;s.d.style.filter=bl>0.3?`blur(${bl}px)`:'none';if(s.ci>0&&d<0.1)fl=Math.max(fl,0.35*(1-d/0.1));
    // movimento da foto
    if(s.L){const L=s.L;if(c.modo==='plano'){L.f.style.transform=`scale(${1.12-0.08*eo(p)})`}
      else if(c.modo==='dolly'){L.b.style.transform=`scale(${1.26-0.18*eo(p)})`;L.s.style.transform=`scale(${1.0+0.14*eo(p)})`}
      else{const dx=c.dx??20;L.b.style.transform=`scale(${1.14-0.08*p}) translateX(${dx*p}px)`;L.s.style.transform=`scale(${1.03+0.07*p}) translateX(${-dx*1.3*p}px)`}}
    if(s.bk)s.bk.forEach(o=>{o.p.style.transform=`translate(${o.x+o.vx*d}px,${o.y+o.vy*d}px)`});
    if(s.nv)s.nv.forEach(o=>{const y=(o.y+d*o.v)%1960-40;o.p.style.transform=`translate(${o.x+Math.sin(d*1.4+o.ph)*28}px,${y}px)`});
    if(P.rec)P.rec.style.transform=`translateX(-50%) translateY(${(1-eo((d-0.1)/0.6))*700}px) scale(${1+0.05*p})`;
    // textos
    const tt=c.tempos||{};inn(P.sobre,d-(tt.sobre??0.2),24);inn(P.tag,d-(tt.tag??0.3));inn(P.lead,d-(tt.lead??0.55));
    if(s.W)bate(s.W,d-(tt.big??1.0),tt.passo??0.23);if(s.W2)bate(s.W2,d-(tt.big2??2.6),0.25,true);
    if(s.W2&&d-(tt.big2??2.6)>0&&d-(tt.big2??2.6)<0.25)s.cam.style.transform=`translate(${Math.sin(t*90)*16}px,${Math.cos(t*80)*12}px)`;else if(!c.comanda)s.cam.style.transform='none';
    if(s.W2&&d-(tt.big2??2.6)>=0&&d-(tt.big2??2.6)<0.08)fl=0.6;
    if(P.logo)P.logo.style.opacity=cl(d/0.3);
    // chat digitando
    if(P.chat){const ch=c.chat;P.chat.style.opacity=cl(d/0.2);P.chat.style.transform=`translateY(${(1-eo(d/0.4))*60}px)`;let txt='',st='online';
      let a=ch.inicio??0.3;s.msgs.forEach((m,i)=>{const txtm=c.chat.msgs[i].replace(/<[^>]+>/g,'');const dur=Math.max(0.7,txtm.length*0.055),b=a+dur;
        if(d>=a&&d<b){txt=ch.audio?'':[...txtm].slice(0,Math.ceil([...txtm].length*cl((d-a)/(dur-0.12)))).join('');st=ch.audio?'gravando áudio…':'digitando…'}
        const q=d-b;m.style.opacity=q>=0?1:0;m.style.transform=`scale(${q>=0?0.7+0.3*back(q/0.3):0.7})`;a=b+0.35});
      P.chat.querySelector('.dig').textContent=txt;P.chat.querySelector('.st').textContent=st;P.chat.querySelector('.cursor').style.opacity=(Math.floor(t*3)%2)?1:0}
    if(s.bol){let n=0;const a=c.bolhasInicio??0.25,g=c.bolhasPasso??0.23;s.bol.forEach((z,i)=>{const q=d-(a+i*g);if(q>=0)n++;pop(z,q,0.4);if(q>=0)z.style.transform+=` rotate(${(i%2?2:-2)}deg) translateY(${-d*10}px)`});
      const fim=a+(s.bol.length-1)*g;const cont=n<s.bol.length?n:Math.min(99,n+Math.floor((d-fim)*40));P.badge.textContent=cont>=99?'99+':String(Math.max(1,cont))}
    if(P.cmd){const k=c.comanda;P.cmd.style.opacity=cl((d-0.2)/0.15);P.cmd.style.transform=`translateY(${(1-eo((d-0.2)/0.5))*-500}px) rotate(${-6+Math.sin(d*1.5)*1.2}deg)`;
      if(P.carimbo){const q=d-(k.carimboEm??2.3);P.carimbo.style.opacity=q>=0?1:0;P.carimbo.style.transform=`rotate(-14deg) scale(${q>=0?1+1.4*(1-eo(q/0.16)):2})`;
        s.cam.style.transform=(q>0&&q<0.25)?`translate(${Math.sin(t*90)*14}px,${Math.cos(t*80)*10}px)`:'none'}}
    if(P.fone){const k=c.celular;P.fone.style.opacity=cl((d-(k.em??0.2))/0.2);P.fone.style.transform=`translateY(${(1-eo((d-(k.em??0.2))/0.6))*400}px) rotate(${k.giro??-3}deg)`;
      if(k.rolar){const q=cl((d-(k.rolarEm??1.2))/(k.rolarDur??2.5));P.foneImg.style.transform=`translateY(${-eo(q)*k.rolar}px)`}
      if(P.toque){let o=0,x=0,y=0;k.toques.forEach(([tq,tx,ty])=>{const q=d-tq;if(q>=0&&q<0.6){o=1-q/0.6;x=tx;y=ty}});P.toque.style.opacity=o;P.toque.style.left=x+'px';P.toque.style.top=y+'px';P.toque.style.transform=`translate(-50%,-50%) scale(${0.6+0.8*(1-o)})`}}
    if(P.load){const k=c.carregando;P.load.style.opacity=cl(d/0.2);const prog=k.travar?Math.min(0.99,eo(d/2.2)*0.99):eo(d/2.5);const tremer=k.travar&&d>2.3;
      P.load.querySelector('i').style.width=(prog*100)+'%';P.load.querySelector('.pc').textContent=Math.floor(prog*100)+'%'+(tremer&&Math.floor(t*2)%2?' …':'');
      P.load.style.transform=tremer?`translateX(${Math.sin(t*50)*4}px)`:'none'}
    if(s.vs){const v=c.versus,em=v.em??2.2;s.vs.a.im.style.transform=`scale(${1.1-0.06*p})`;s.vs.b.im.style.transform=`scale(${1.12-0.06*p})`;
      inn(s.vs.a.r,d-0.3,-20);s.vs.b.box.style.clipPath=`inset(0 ${100-eo((d-em)/0.35)*100}% 0 0)`;inn(s.vs.b.r,d-em-0.3,20)}
    if(s.li){const a=c.lista.inicio??1.0,g=c.lista.passo??1.3;const tl=c.lista.tempos;s.li.forEach((b,i)=>{const q=d-(tl?tl[i]:(a+i*g));b.style.opacity=cl(q/0.12);b.style.transform=`translateX(${(1-eo(q/0.3))*(i%2?700:-700)}px) rotate(${(i%2?1:-1)*1}deg)`})}
    if(P.num){const k=c.numero;inn(P.num.querySelector('.nr'),d-0.2);const nv=P.num.querySelector('.nv');const alvo=String(k.valor);const n=parseFloat(alvo.replace(/[^\d,]/g,'').replace(',','.'));
      if(k.contar&&!isNaN(n)){nv.textContent=(k.pre||'')+Math.round(n*eo((d-0.4)/1.0)).toLocaleString('pt-BR')+(k.pos||'')}
      pop(nv,d-0.4,0.7);const nd=P.num.querySelector('.nd');if(nd)inn(nd,d-1.4)}
    if(s.ch){const a=c.chipsInicio??0.9,g=c.chipsPasso??0.9;s.ch.forEach((x,i)=>{const q=d-(a+i*g);x.style.opacity=cl(q/0.12);x.style.transform=`translateX(${(1-eo(q/0.3))*(i%2?600:-600)}px)`})}
    if(P.cta){const q=d-(c.ctaEm??3.4);P.cta.style.opacity=cl(q/0.15);P.cta.style.transform=`scale(${(q<0?0.6:0.6+0.4*back(q/0.45))*(1+0.035*Math.sin(d*7))}) rotate(-3deg)`}
  });
  $('#flash').style.opacity=fl;
}
montar();render(0);
