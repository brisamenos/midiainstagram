// Motor de vídeo de memes — lê window.CFG e desenha cada quadro com render(t)
// Tipos de cena: gancho, lista, numero, punch, cta
const $=id=>document.getElementById(id);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const eo=x=>1-Math.pow(1-cl(x),3);
const back=x=>{x=cl(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const FUNDOS={
  creme:'radial-gradient(55% 35% at 92% 6%,rgba(255,138,0,.20),transparent 70%),radial-gradient(60% 40% at 4% 96%,rgba(192,38,211,.16),transparent 70%),#FFF7F1',
  escuro:'radial-gradient(70% 45% at 50% 35%,#3A1D5C,transparent 70%),#140A22',
  natal:'radial-gradient(70% 45% at 50% 30%,#8E1B2E,transparent 72%),#3D0A14',
  verde:'radial-gradient(70% 45% at 50% 30%,#1F6B45,transparent 72%),#0C2B1C',
  noite:'radial-gradient(70% 45% at 50% 25%,#1E3A8A,transparent 72%),#070B22',
  grad:'linear-gradient(160deg,#FF8A00,#FF3D6E 55%,#C026D3)'
};
const ESCUROS=['escuro','natal','verde','noite','grad'];
function el(tag,cls,html,st){const e=document.createElement(tag);if(cls)e.className=cls;if(html!=null)e.innerHTML=html;if(st)e.style.cssText=st;return e}
const cenas=[];let T0=0;
function montar(){
  const pg=$('pg');
  CFG.cenas.forEach((c,ci)=>{
    const d=el('div','cena'); d.style.background=FUNDOS[c.fundo||'creme']; pg.appendChild(d);
    const escuro=ESCUROS.includes(c.fundo); const cor=escuro?'#fff':'var(--tinta)'; const cor2=escuro?'rgba(255,255,255,.82)':'var(--texto)';
    const s={c,d,t0:T0,parts:{}};
    if(c.enfeite){const box=el('div','enf');d.appendChild(box);s.enf=[];const n=c.enfeite==='neve'?70:40;
      for(let i=0;i<n;i++){const p=el('div','pt');box.appendChild(p);s.enf.push({p,x:(i*149)%1080,y:(i*263)%1920,v:60+(i*37)%120,r:4+(i*7)%10,ph:i*.7,k:i})}}
    if(c.logo){const l=el('img','logo');l.src='logo-600.png';l.style.cssText=`top:${c.logoTop||230}px;width:${c.logoW||200}px`;d.appendChild(l);s.parts.logo=l}
    if(c.tipo==='gancho'){
      if(c.pre){const p=el('div','pre',c.pre,`top:${c.preTop||430}px;color:${cor2}`);d.appendChild(p);s.parts.pre=p}
      const t=el('div','tt big',c.linhas.map((x,i)=>`<span class="${(c.gradDe??1)<=i?'g':''}"${escuro&&(c.gradDe??1)>i?' style="color:#fff"':''}>${x}</span>`).join(''),`top:${c.top||540}px;font-size:${c.tam||170}px`);d.appendChild(t);s.parts.t=t;
      if(c.emoji){const e=el('div','emo big',c.emoji,`top:${c.emojiTop||1200}px;font-size:${c.emojiTam||210}px`);d.appendChild(e);s.parts.e=e}
      if(c.sub){const x=el('div','txt',c.sub,`position:absolute;left:100px;right:100px;top:${c.subTop||1000}px;text-align:center;font-size:46px;color:${cor2}`);d.appendChild(x);s.parts.sub=x}
    }
    if(c.tipo==='lista'){
      const h=el('div','tt big',c.titulo.map((x,i)=>`<span class="${i>=(c.gradDe??1)?'g':''}"${escuro&&i<(c.gradDe??1)?' style="color:#fff"':''}>${x}</span>`).join(''),`top:${c.top||250}px;font-size:${c.tam||110}px`);d.appendChild(h);s.parts.h=h;
      s.itens=c.itens.map((it,i)=>{const b=el('div','it',`<span class="emo">${it[0]}</span><div>${it[1]}${it[2]?`<small>${it[2]}</small>`:''}</div>`,`top:${(c.itensTop||560)+i*(c.passoY||190)}px`);d.appendChild(b);return b});
    }
    if(c.tipo==='numero'){
      const a=el('div','rot',c.rot,`top:520px;color:${cor2}`);const n=el('div','tt big',`<span class="${escuro?'':'g'}" style="${escuro?'color:#FFD166':''}">${c.num}</span>`,`top:640px;font-size:${c.tam||300}px`);
      const b=el('div','txt',c.desc,`position:absolute;left:100px;right:100px;top:${c.descTop||1000}px;text-align:center;font-size:52px;font-weight:700;color:${cor}`);
      d.append(a,n,b);s.parts={...s.parts,a,n,b};
      if(c.emoji){const e=el('div','emo big',c.emoji,`top:1220px;font-size:170px`);d.appendChild(e);s.parts.e=e}
    }
    if(c.tipo==='punch'){
      const a=el('div','setup',c.setup,`top:${c.setupTop||430}px;color:${cor}`);d.appendChild(a);
      const b=el('div','tt big',c.punch.map((x,i)=>`<span class="${i>=(c.gradDe??0)?'g':''}"${escuro&&i<(c.gradDe??0)?' style="color:#fff"':''}>${x}</span>`).join(''),`top:${c.punchTop||900}px;font-size:${c.tam||150}px`);d.appendChild(b);
      s.parts={...s.parts,a,b};
      if(c.emoji){const e=el('div','emo big',c.emoji,`top:${c.emojiTop||1300}px;font-size:${c.emojiTam||190}px`);d.appendChild(e);s.parts.e=e}
    }
    if(c.tipo==='cta'){
      const t=el('div','tt big',c.titulo.map((x,i)=>`<span class="${i>=(c.gradDe??1)?'g':''}">${x}</span>`).join(''),`top:${c.top||560}px;font-size:${c.tam||130}px`);
      const x=el('div','txt',c.texto,`position:absolute;left:110px;right:110px;top:${c.textoTop||930}px;text-align:center;font-size:46px`);
      const p=el('div','big',`<span class="pill" style="font-size:92px;padding:16px 52px 22px">${c.botao||'Comenta eu quero'}</span>`,`top:${c.botaoTop||1230}px`);
      d.append(t,x,p);s.parts={...s.parts,t,x,p};
    }
    cenas.push(s);T0+=c.dur;
  });
}
function batidas(c){ // instantes (relativos à cena) em que algo "bate" — usados no som também
  if(c.tipo==='lista') return c.itens.map((_,i)=>(c.inicio||0.7)+i*(c.passo||1.0));
  if(c.tipo==='punch') return [c.bate||1.4];
  return [0.05];
}
function render(t){
  cenas.forEach(s=>{
    const c=s.c, d=t-s.t0, vis=d>=0&&d<c.dur; s.d.style.opacity=vis?1:0; if(!vis)return; const P=s.parts;
    let sh=0; batidas(c).forEach(k=>{const q=d-k;if(q>=0&&q<0.22)sh=Math.max(sh,(0.22-q)/0.22)}); sh*=c.tremor??1;
    s.d.style.transform=`translate(${Math.sin(t*90)*12*sh}px,${Math.cos(t*80)*9*sh}px)`;
    if(s.enf) s.enf.forEach(o=>{
      if(c.enfeite==='neve'){const y=(o.y+d*o.v)%1960-40; o.p.style.cssText=`width:${o.r}px;height:${o.r}px;border-radius:50%;background:rgba(255,255,255,.85);transform:translate(${o.x+Math.sin(d*1.5+o.ph)*30}px,${y}px)`}
      else { // fogos: faíscas saindo de 3 centros em ciclos
        const cx=[270,800,540][o.k%3], cy=[420,520,300][o.k%3], ciclo=(d*0.8+o.k%3*0.33)%1, ang=o.k*2.4;
        const r=eo(ciclo)*260; const cor=['#FFD166','#FF5A8A','#7DD3FC','#C4B5FD'][o.k%4];
        o.p.style.cssText=`width:12px;height:12px;border-radius:50%;background:${cor};opacity:${1-ciclo};transform:translate(${cx+Math.cos(ang)*r}px,${cy+Math.sin(ang)*r+ciclo*80}px)`}
    });
    if(P.logo){P.logo.style.opacity=cl(d/0.25)}
    if(c.tipo==='gancho'){
      if(P.pre)P.pre.style.opacity=cl(d/0.15);
      P.t.style.opacity=cl(d/0.15); P.t.style.transform=`scale(${0.6+0.4*back((d-0.1)/0.45)})`;
      if(P.e)P.e.style.transform=`translateY(${-Math.abs(Math.sin(d*6))*16}px) scale(${back((d-0.35)/0.4)})`;
      if(P.sub){P.sub.style.opacity=cl((d-0.6)/0.25)}
    }
    if(c.tipo==='lista'){
      P.h.style.opacity=cl(d/0.15); P.h.style.transform=`scale(${0.8+0.2*back(d/0.4)})`;
      const bs=batidas(c); s.itens.forEach((b,i)=>{const q=d-bs[i]; b.style.opacity=cl(q/0.1); b.style.transform=`translateX(${(1-eo(q/0.28))*(i%2?700:-700)}px) rotate(${(i%2?1:-1)*1.1}deg)`});
    }
    if(c.tipo==='numero'){
      P.a.style.opacity=cl(d/0.15);
      const prog=eo((d-0.2)/0.8); const alvo=String(c.num); const num=parseFloat(alvo.replace(/\./g,'').replace(',','.'));
      if(!isNaN(num)&&/^[\d.,]+$/.test(alvo)){const v=Math.round(num*prog); P.n.firstChild.textContent=v.toLocaleString('pt-BR')}
      P.n.style.transform=`scale(${0.7+0.3*back((d-0.15)/0.4)})`; P.n.style.opacity=cl((d-0.1)/0.15);
      P.b.style.opacity=cl((d-0.9)/0.25); P.b.style.transform=`translateY(${(1-eo((d-0.9)/0.35))*30}px)`;
      if(P.e)P.e.style.transform=`scale(${back((d-1.1)/0.4)})`;
    }
    if(c.tipo==='punch'){
      const bt=c.bate||1.4; P.a.style.opacity=cl(d/0.15); P.a.style.transform=`translateY(${(1-eo(d/0.3))*30}px)`;
      const q=d-bt; P.b.style.opacity=q>=0?1:0; P.b.style.transform=`scale(${q>=0?1+0.8*(1-eo(q/0.18)):1}) rotate(${c.giro??-2}deg)`;
      if(P.e)P.e.style.transform=`scale(${q>=0?back((q-0.15)/0.4):0})`;
    }
    if(c.tipo==='cta'){
      P.t.style.opacity=cl(d/0.2); P.t.style.transform=`scale(${0.75+0.25*back(d/0.45)})`;
      P.x.style.opacity=cl((d-0.5)/0.3); P.x.style.transform=`translateY(${(1-eo((d-0.5)/0.4))*30}px)`;
      P.p.style.opacity=cl((d-0.9)/0.2); P.p.style.transform=`scale(${(0.6+0.4*back((d-0.9)/0.4))*(1+0.04*Math.sin(d*7))}) rotate(-3deg)`;
    }
  });
}
montar(); render(0);
