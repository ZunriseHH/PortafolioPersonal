/* Reveal on scroll */
const io = new IntersectionObserver((entries)=>{
  entries.forEach(e => { if(e.isIntersecting){ e.target.classList.add('visible'); io.unobserve(e.target); } });
},{ threshold: 0.2 });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));

/* Tilt */
document.querySelectorAll('[data-tilt]').forEach(card =>{
  let rAF = null;
  const onMove = (e)=>{
    const rect = card.getBoundingClientRect();
    const x = (e.clientX - rect.left) / rect.width - 0.5;
    const y = (e.clientY - rect.top) / rect.height - 0.5;
    cancelAnimationFrame(rAF);
    rAF = requestAnimationFrame(()=>{
      card.style.transform = `rotateX(${(-y*6).toFixed(2)}deg) rotateY(${(x*8).toFixed(2)}deg) translateY(-4px) scale(1.02)`;
    });
  };
  const reset = ()=>{ card.style.transform = ''; };
  card.addEventListener('mousemove', onMove);
  card.addEventListener('mouseleave', reset);
});

/* Parallax layers */
const layers = [...document.querySelectorAll('.parallax [data-parallax]')];
function parallaxScroll(){
  const y = window.scrollY || window.pageYOffset;
  layers.forEach(el => {
    const f = parseFloat(el.dataset.parallax || '0.2');
    el.style.transform = `translate3d(0, ${-y*f}px, 0)`;
  });
}
parallaxScroll();
window.addEventListener('scroll', parallaxScroll, {passive:true});

// --- Superposición con desvanecido del panel anterior ---
const panels = [...document.querySelectorAll('.panel')];
const vh = ()=> window.innerHeight || document.documentElement.clientHeight;

function updatePanels(){
  const y = window.scrollY || window.pageYOffset;
  const h = vh();

  panels.forEach((p, i) => {
    const start = i * h;

    // phase: 0 -> antes de entrar | 1 -> en foco | 2 -> ya saliendo
    const phase = (y - start + h) / h;

    // revelado del panel actual (0..1) controla el clip diagonal
    const reveal = Math.max(0, Math.min(1, phase)) * 100;

    // al entrar el siguiente (phase > 1), empezamos a desvanecer el actual
    const fade = Math.max(0, Math.min(1, (phase - 1) / 0.45));  // 0.45 = rapidez del fade
    const alpha = 1 - fade; // 1 -> opaco, 0 -> invisible

    p.style.setProperty('--reveal', reveal.toFixed(2));
    p.style.setProperty('--alpha', alpha.toFixed(2));
    p.style.setProperty('--z', 10 + i);
  });
}
updatePanels();
window.addEventListener('scroll', updatePanels, {passive:true});
window.addEventListener('resize', updatePanels);

/* Nav activo + scroll suave */
const sections = ['home','stack','exp','edu','contacto'].map(id => document.getElementById(id)).filter(Boolean);
const navLinks = [...document.querySelectorAll('.topnav .links a')];
function setActive(){
  let current = sections[0];
  const y = window.scrollY + 120;
  for(const s of sections){ if(s.offsetTop <= y) current = s; }
  navLinks.forEach(a => a.classList.toggle('active', a.getAttribute('href') === '#' + current.id));
}
setActive();
window.addEventListener('scroll', setActive, {passive:true});

function smoothScrollTo(targetY, duration=800){
  const startY = window.scrollY;
  const diff = targetY - startY;
  let t0;
  const easeInOut = (t)=> t<0.5 ? 4*t*t*t : 1 - Math.pow(-2*t+2,3)/2;
  function step(ts){
    if(!t0) t0 = ts;
    const t = Math.min((ts - t0)/duration, 1);
    const y = startY + diff * easeInOut(t);
    window.scrollTo(0, y);
    if(t < 1) requestAnimationFrame(step);
  }
  requestAnimationFrame(step);
}
document.querySelectorAll('.topnav a[href^="#"]').forEach(a=>{
  a.addEventListener('click', e=>{
    const id = a.getAttribute('href').slice(1);
    const el = document.getElementById(id);
    if(!el) return;
    e.preventDefault();
    smoothScrollTo(el.offsetTop, 800);
  });
});
