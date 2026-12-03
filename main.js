// nav state, mobile menu, scroll reveals, contact form
const nav = document.querySelector('.nav');
const onScroll = () => nav.classList.toggle('scrolled', scrollY > 20);
addEventListener('scroll', onScroll, { passive: true }); onScroll();

document.querySelector('.burger').addEventListener('click', e => {
  const open = document.body.classList.toggle('menu-open');
  e.currentTarget.setAttribute('aria-expanded', open);
});

const io = new IntersectionObserver(es => es.forEach(e => {
  if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
}), { rootMargin: '0px 0px -12% 0px' });
document.querySelectorAll('.rv, .proj').forEach(el => io.observe(el));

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
document.querySelectorAll('.nav ul a').forEach(a => a.addEventListener('click', () => document.body.classList.remove('menu-open')));
