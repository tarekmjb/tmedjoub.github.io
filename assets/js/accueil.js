/* Homepage: mobile menu, project panels, language memory */
(()=>{
const FR=document.documentElement.lang==='fr';
const $=i=>document.getElementById(i),mb=$('menuBtn'),nav=$('nav');
const menu=o=>{nav.classList.toggle('open',o);mb.setAttribute('aria-expanded',o);mb.textContent=o?(FR?'Fermer':'Close'):'Menu'};
mb.onclick=()=>menu(!nav.classList.contains('open'));nav.onclick=e=>{if(e.target.closest('a'))menu(false)};addEventListener('keydown',e=>{if(e.key==='Escape')menu(false)});
const pz=[...document.querySelectorAll('.pz')],phone=matchMedia('(max-width:1080px)');
pz.forEach(p=>p.querySelector('.pz-b').addEventListener('click',()=>{const same=p.classList.contains('on'),had=document.activeElement===p.querySelector('.pz-b');
pz.forEach(q=>{const on=q===p&&!(same&&phone.matches);q.classList.toggle('on',on);q.querySelector('.pz-b').setAttribute('aria-expanded',on)});
if(!phone.matches&&had)p.querySelector('.pill').focus({preventScroll:true})}));
phone.addEventListener('change',()=>{if(!phone.matches&&!pz.some(p=>p.classList.contains('on')))pz[0].querySelector('.pz-b').click()});
document.querySelectorAll('[data-lang]').forEach(a=>a.addEventListener('click',()=>{try{localStorage.setItem('tm-lang',a.dataset.lang)}catch(e){}}));
document.querySelectorAll('.yr').forEach(e=>e.textContent=new Date().getFullYear());
})();
