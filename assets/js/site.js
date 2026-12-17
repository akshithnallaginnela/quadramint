/* Add the studio's real contact details here. Buttons appear on the Start a project page when a value is set. */
const CONTACT={email:"",whatsapp:""}; // whatsapp: digits with country code, e.g. 91XXXXXXXXXX
const RM=matchMedia('(prefers-reduced-motion: reduce)');
const $=s=>document.querySelector(s);

/* header: border, progress, mobile menu */
(function(){const head=$('.site-head');if(!head)return;
 function onScroll(){const h=document.documentElement,max=h.scrollHeight-innerHeight;head.style.setProperty('--p',max>0?Math.min(1,scrollY/max):0);head.classList.toggle('scrolled',scrollY>8)}
 addEventListener('scroll',onScroll,{passive:true});onScroll();
 const mb=$('.menu-btn');
 if(mb){mb.addEventListener('click',()=>{const o=head.classList.toggle('open');mb.setAttribute('aria-expanded',o);mb.textContent=o?'Close':'Menu'});
  document.querySelectorAll('.links a').forEach(a=>a.addEventListener('click',()=>{head.classList.remove('open');mb.setAttribute('aria-expanded','false');mb.textContent='Menu'}));
  addEventListener('keydown',e=>{if(e.key==='Escape'&&head.classList.contains('open')){mb.click();mb.focus()}})}
})();

/* home: hero crosshair + mark drift */
(function(){const hero=$('#hero');if(!hero)return;const xh=$('#xh'),xv=$('#xhv'),mk=$('#heroMark');
 hero.addEventListener('pointermove',e=>{if(e.pointerType==='touch')return;const r=hero.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;
  xh.style.transform=`translate(${x}px,${y}px)`;xv.textContent=`x ${Math.round(x)}  y ${Math.round(y)}`;
  if(!RM.matches){const dx=(x/r.width-.5)*14,dy=(y/r.height-.5)*14;mk.style.transform=`translate(${dx}px,${dy}px)`}});
 hero.addEventListener('pointerleave',()=>{mk.style.transform=''});
})();

/* home: team panels */
(function(){const ps=[...document.querySelectorAll('.panel')];if(!ps.length)return;
 function open(p){ps.forEach(q=>{const on=q===p;q.dataset.open=on;q.querySelector('.tab').setAttribute('aria-expanded',on)})}
 ps.forEach(p=>{const t=p.querySelector('.tab');t.addEventListener('click',()=>open(p));
  p.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse'&&matchMedia('(min-width:861px)').matches)open(p)})});
})();

/* work: concept A chat */
(function(){const box=$('#msgs');if(!box)return;const st=[...document.querySelectorAll('#stages .st')],btn=$('#replay');
 const seq=[{s:'in',t:'Hi, saw your reel. Do you run weekend batches?',g:0},{s:'out',t:'Yes. A new weekend batch starts on the first Saturday of every month. Want the fee sheet or a call with the coach?'},{s:'in',t:'A call please.',g:1},{s:'out',t:'Two slots are open: Sat 11:00 or Sun 17:00.'},{s:'in',t:'Sat 11:00',g:2},{s:'out',t:'Booked. You get a reminder one hour before, and the coach already has your answers.'}];
 let run=0;
 const add=(s,t)=>{const d=document.createElement('div');d.className='m '+s;d.textContent=t;box.appendChild(d);return d};
 const stage=n=>st.forEach((e,i)=>e.classList.toggle('on',i<=n));
 function rest(){box.innerHTML='';seq.forEach(m=>add(m.s,m.t));stage(2)}
 const wait=ms=>new Promise(r=>setTimeout(r,ms));
 async function play(){const my=++run;box.innerHTML='';stage(-1);btn.disabled=true;
  for(const m of seq){if(my!==run)return;
   if(m.s==='out'){const ty=document.createElement('div');ty.className='m typing';ty.innerHTML='<i></i><i></i><i></i>';box.appendChild(ty);await wait(850);if(my!==run)return;ty.remove()}
   else await wait(500);
   add(m.s,m.t);if(m.g!==undefined)stage(m.g);await wait(650)}
  btn.disabled=false}
 rest();btn.addEventListener('click',play);
})();

/* work: concept B */
(function(){const b=$('#br');if(b)b.addEventListener('click',()=>b.classList.toggle('go'))})();

/* work: concept C timeline */
(function(){const V=$('#trV');if(!V)return;
 const D=15,vs=[[0,3,'Hook'],[3,9,'Steps'],[9,15,'Offer']],cs=[[.3,2.8,'Stuck on the same step?'],[3.2,8.8,'Here are the 3 fixes.'],[9.2,14.6,'Next batch opens Saturday.']];
 const C=$('#trC'),W=$('#wave'),tr=$('#tracks'),cap=$('#cap'),tt=$('#tt'),btn=$('#play');
 const seg=(el,a,cls)=>a.forEach(([s,e,t])=>{const d=document.createElement('div');d.className='clip '+cls;d.style.left=s/D*100+'%';d.style.width=(e-s)/D*100+'%';d.textContent=t;el.appendChild(d)});
 seg(V,vs,'v');seg(C,cs,'cp');
 let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
 for(let i=0;i<70;i++){const b=document.createElement('i');b.style.height=(18+rnd()*80)+'%';W.appendChild(b)}
 const fmt=s=>'0:'+String(Math.floor(s)).padStart(2,'0');
 function set(t){tr.style.setProperty('--t',t/D);tt.textContent=fmt(t)+' / 0:15';const c=cs.find(x=>t>=x[0]&&t<=x[1]);cap.style.visibility=c?'visible':'hidden';if(c)cap.textContent=c[2]}
 set(4.05);
 let raf=0,t0=0,playing=false;
 function step(n){const t=(n-t0)/1000;if(t>=D){stop();set(D);return}set(t);raf=requestAnimationFrame(step)}
 function stop(){playing=false;cancelAnimationFrame(raf);btn.textContent='Play'}
 btn.addEventListener('click',()=>{if(playing){stop();return}playing=true;btn.textContent='Pause';t0=performance.now();raf=requestAnimationFrame(step)});
})();

/* home: where to start */
(function(){const ch=$('#chain');if(!ch)return;const T=['Dev & AI','Media','Lead Ops','Closing'];
 const data={
  nosite:{p:[0,1,2],f:'A one-page site with a lead form that writes every inquiry to a sheet or CRM.',w:'Everything else needs somewhere to send people, so the site comes first.'},
  nolead:{p:[2,1,3],f:'A review of your site, search presence and ad accounts, then a 30 day lead plan.',w:'Content follows once we know which channel brings people in.'},
  cold:{p:[0,3],f:'WhatsApp and CRM follow-up that replies within a minute and books calls on its own.',w:'The leads already exist. The fix is speed and a clear next step.'},
  post:{p:[1,2],f:'A monthly batch of short videos cut from your raw footage, on a fixed publishing calendar.',w:'Consistent posting comes before paid promotion.'}};
 const f=$('#first'),w=$('#why');
 function show(k){const d=data[k];ch.innerHTML='';d.p.forEach((i,n)=>{const e=document.createElement('div');e.className='nd';e.style.setProperty('--k',n);
   e.innerHTML=(n?'<span class="ln"></span>':'')+'<span class="pill"><b>'+(n+1)+'</b>'+T[i].replace('&','&amp;')+'</span>';ch.appendChild(e)});
  f.textContent=d.f;w.textContent=d.w}
 document.querySelectorAll('input[name=sit]').forEach(r=>r.addEventListener('change',()=>show(r.value)));
 show('nosite');
})();

/* start: brief builder, with team preselected from the URL hash */
(function(){const form=document.getElementById('form');if(!form)return;const g=id=>document.getElementById(id);
 const map={'dev-ai':'t-dev','media':'t-med','lead-ops':'t-lead','closing':'t-close'};
 function fromHash(){const id=map[location.hash.slice(1)];if(id&&!document.querySelector('.checks input:checked')){g(id).checked=true;draw()}}
 function text(){const teams=[...document.querySelectorAll('.checks input:checked')].map(x=>x.value).join(', ')||'Not chosen yet';
  return 'Project brief for Quadramint\n\nName: '+(g('f-name').value||'-')+'\nBusiness: '+(g('f-biz').value||'-')+'\nTeams: '+teams+'\nStart: '+g('f-when').value+'\nNotes: '+(g('f-note').value||'-')}
 function draw(){const t=text();g('brief').textContent=t;
  if(CONTACT.email){const a=g('mail');a.hidden=false;a.href='mailto:'+CONTACT.email+'?subject='+encodeURIComponent('Project brief')+'&body='+encodeURIComponent(t)}
  if(CONTACT.whatsapp){const a=g('wa');a.hidden=false;a.href='https://wa.me/'+CONTACT.whatsapp+'?text='+encodeURIComponent(t)}}
 document.querySelectorAll('#form input,#form select,#form textarea').forEach(e=>{e.addEventListener('input',draw);e.addEventListener('change',draw)});
 form.addEventListener('submit',e=>e.preventDefault());
 g('copy').addEventListener('click',async()=>{const n=g('note');try{await navigator.clipboard.writeText(text());n.textContent='Brief copied. Send it to us by email or WhatsApp.'}catch(e){n.textContent='Select the brief above and copy it.'}});
 draw();addEventListener('DOMContentLoaded',fromHash);fromHash();addEventListener('hashchange',fromHash);
})();
