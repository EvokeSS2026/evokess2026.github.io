{
for(const t of document.querySelectorAll('table.stack')){const h=[...t.rows[0].cells].map(c=>c.textContent);for(const r of [...t.rows].slice(1))[...r.cells].forEach((c,i)=>c.dataset.l=h[i]||'')}
const list=document.getElementById('plist');
if(list){
  const chips=[...document.querySelectorAll('.chip')],q=document.getElementById('q'),cnt=document.getElementById('count'),empty=document.getElementById('empty');
  let topic='all';
  const run=()=>{const s=q.value.trim().toLowerCase();let n=0;for(const li of list.children){const ok=(topic==='all'||li.dataset.t===topic)&&(!s||li.dataset.s.includes(s));li.hidden=!ok;if(ok)n++}cnt.textContent=n+(n===1?' publication':' publications');empty.hidden=n>0};
  const set=t=>{topic=chips.some(c=>c.dataset.t===t)?t:'all';chips.forEach(c=>c.setAttribute('aria-pressed',c.dataset.t===topic));run()};
  chips.forEach(c=>c.addEventListener('click',()=>{set(c.dataset.t);history.replaceState(null,'',c.dataset.t==='all'?location.pathname:'#'+c.dataset.t)}));
  q.addEventListener('input',run);
  addEventListener('hashchange',()=>set(location.hash.slice(1)));
  set(location.hash.slice(1));
}
const f=document.getElementById('cform');
if(f)f.addEventListener('submit',e=>{e.preventDefault();const s=document.getElementById('sent');s.hidden=false;s.textContent='Thank you. This preview cannot send messages yet; connect a form service to receive requests.';});
}
