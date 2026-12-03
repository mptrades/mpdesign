// nav, menu, reveals, scroll-linked progress (--p), cursor, clock, contact form
const $ = (s, r = document) => r.querySelectorAll(s);
const nav = document.querySelector('.nav');
let lastY = scrollY;

document.querySelector('.burger').addEventListener('click', e => {
  const open = document.body.classList.toggle('menu-open');
  e.currentTarget.setAttribute('aria-expanded', open);
});
$('.nav ul a').forEach(a => a.addEventListener('click', () => document.body.classList.remove('menu-open')));

const io = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
}), { rootMargin: '0px 0px -10% 0px' });
$('.rv, .clip').forEach(el => io.observe(el));

// split .words into spans so CSS can light them up one by one
$('.words').forEach(el => {
  const words = el.textContent.trim().split(/\s+/);
  el.style.setProperty('--n', words.length);
  el.innerHTML = words.map((w, i) => `<span class="w" style="--i:${i}">${w}</span>`).join(' ');
});

// --p: 0→1 while an element crosses the viewport; data-p="pin" = progress through a sticky section
const els = [...$('[data-p]')];
const setShift = () => $('.hscroll').forEach(s => {
  const t = s.querySelector('.track');
  s.style.setProperty('--shift', Math.max(0, t.scrollWidth - innerWidth) + 'px');
});
function frame() {
  const vh = innerHeight, y = scrollY;
  nav.classList.toggle('scrolled', y > 20);
  nav.classList.toggle('hide', y > lastY && y > 300 && !document.body.classList.contains('menu-open'));
  lastY = y;
  for (const el of els) {
    const r = el.getBoundingClientRect();
    if (r.bottom < -vh || r.top > 2 * vh) continue;
    const p = el.dataset.p === 'pin' ? -r.top / (r.height - vh)
      : el.dataset.p === 'top' ? -r.top / r.height
      : el.dataset.p === 'end' ? (vh - r.top) / r.height
      : (vh - r.top) / (vh + r.height);
    el.style.setProperty('--p', Math.min(1, Math.max(0, p)).toFixed(4));
  }
}
let ticking = false;
addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(() => { frame(); ticking = false; }); } }, { passive: true });
addEventListener('resize', () => { setShift(); frame(); });
addEventListener('load', setShift);
setShift(); frame();

// cursor (fine pointers only)
if (matchMedia('(pointer:fine)').matches) {
  const c = document.createElement('div'); c.className = 'cursor'; document.body.append(c);
  addEventListener('mousemove', e => { c.style.transform = `translate(${e.clientX}px,${e.clientY}px)`; });
  addEventListener('mouseover', e => {
    c.classList.toggle('view', !!e.target.closest('.card, .pj .clip'));
    c.classList.toggle('hov', !!e.target.closest('a, button, input, textarea'));
  });
}

// local time
const clock = document.querySelector('#clock');
const tick = () => clock && (clock.textContent = new Date().toLocaleTimeString('de-DE', { timeZone: 'Europe/Berlin', hour: '2-digit', minute: '2-digit' }));
tick(); setInterval(tick, 10000);

const form = document.querySelector('#contact-form');
if (form) form.addEventListener('submit', async e => {
  e.preventDefault();
  const msg = form.querySelector('.form-msg'), btn = form.querySelector('button');
  btn.disabled = true; msg.textContent = 'Wird gesendet …';
  try {
    const r = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' } });
    if (!r.ok) throw 0;
    form.reset(); msg.textContent = 'Danke! Deine Nachricht ist angekommen – ich melde mich in Kürze.';
  } catch {
    msg.textContent = 'Das hat nicht geklappt. Schreib mir gern direkt an mpoertner06@gmail.com.';
  }
  btn.disabled = false;
});
