// Mobile menu
const header = document.querySelector('.site-header');
document.querySelector('.menu-toggle')?.addEventListener('click', (e) => {
  const open = document.body.classList.toggle('menu-open');
  e.currentTarget.setAttribute('aria-expanded', open);
});
document.querySelectorAll('.nav a').forEach((a) => a.addEventListener('click', () => document.body.classList.remove('menu-open')));

// Header shadow on scroll
const onScroll = () => header?.classList.toggle('scrolled', window.scrollY > 8);
window.addEventListener('scroll', onScroll, { passive: true });
onScroll();

// Tabs
document.querySelectorAll('[data-tabs]').forEach((tabs) => {
  const buttons = tabs.querySelectorAll('[role="tab"]');
  buttons.forEach((btn) => btn.addEventListener('click', () => {
    buttons.forEach((b) => b.setAttribute('aria-selected', b === btn));
    tabs.querySelectorAll('.tab-panel').forEach((p) => p.classList.toggle('active', p.id === btn.getAttribute('aria-controls')));
  }));
});

// Insurance plan filter
const search = document.querySelector('.plan-search');
if (search) {
  const items = document.querySelectorAll('.plans li');
  const none = document.querySelector('.no-match');
  search.addEventListener('input', () => {
    const q = search.value.trim().toLowerCase();
    let shown = 0;
    items.forEach((li) => {
      const hit = li.textContent.toLowerCase().includes(q);
      li.classList.toggle('hidden', !hit);
      if (hit) shown++;
    });
    none.style.display = shown ? 'none' : 'block';
  });
}

// Reveal on scroll
const io = 'IntersectionObserver' in window && new IntersectionObserver((entries) => {
  entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
}, { threshold: 0.12 });
document.querySelectorAll('.reveal').forEach((el) => (io ? io.observe(el) : el.classList.add('in')));

// Year
document.querySelectorAll('[data-year]').forEach((el) => (el.textContent = new Date().getFullYear()));
