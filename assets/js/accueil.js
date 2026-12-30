/* Homepage: mobile menu, project rail, language memory */
(()=>{
const FR=document.documentElement.lang==='fr',calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const $=i=>document.getElementById(i),r=$('rail'),mb=$('menuBtn'),nav=$('nav');
const menu=o=>{nav.classList.toggle('open',o);mb.setAttribute('aria-expanded',o);mb.textContent=o?(FR?'Fermer':'Close'):'Menu'};
mb.onclick=()=>menu(!nav.classList.contains('open'));nav.onclick=e=>{if(e.target.closest('a'))menu(false)};addEventListener('keydown',e=>{if(e.key==='Escape')menu(false)});
const go=d=>r.scrollBy({left:d*(r.firstElementChild.offsetWidth+20),behavior:calm?'auto':'smooth'}),up=()=>{$('pv').disabled=r.scrollLeft<8;$('nt').disabled=r.scrollLeft>r.scrollWidth-r.clientWidth-8};
$('pv').onclick=()=>go(-1);$('nt').onclick=()=>go(1);r.addEventListener('scroll',up,{passive:true});addEventListener('resize',up);up();
document.querySelectorAll('[data-lang]').forEach(a=>a.addEventListener('click',()=>{try{localStorage.setItem('tm-lang',a.dataset.lang)}catch(e){}}));
document.querySelectorAll('.yr').forEach(e=>e.textContent=new Date().getFullYear());
})();
