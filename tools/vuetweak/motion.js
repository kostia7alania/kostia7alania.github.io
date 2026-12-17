document.documentElement.classList.add('interactive');
const links = [...document.querySelectorAll('.mast nav a')];
const sections = links.map(link => document.querySelector(link.hash));
const reduce = matchMedia('(prefers-reduced-motion: reduce)');
const current = new IntersectionObserver(entries => {
  for (const entry of entries) {
    if (!entry.isIntersecting) continue;
    for (const link of links) link.removeAttribute('aria-current');
    links[sections.indexOf(entry.target)].setAttribute('aria-current', 'location');
  }
}, {rootMargin: '-20% 0px -45% 0px'});
sections.forEach(section => current.observe(section));

const reveal = new IntersectionObserver(entries => {
  for (const {target, isIntersecting} of entries) {
    if (!isIntersecting) continue;
    reveal.unobserve(target);
    if (!reduce.matches) target.animate(
      [{opacity: .4, transform: 'translateY(14px)'}, {opacity: 1, transform: 'translateY(0)'}],
      {duration: 420, easing: 'cubic-bezier(.2,.75,.22,1)'}
    );
  }
});
document.querySelectorAll('.detail > *, .setup > *').forEach(el => reveal.observe(el));

const screenshot = document.querySelector('.screenshot');
const steps = document.querySelectorAll('[data-step]');
for (const step of steps) {
  step.addEventListener('click', () => {
    for (const item of steps) item.setAttribute('aria-pressed', String(item === step));
    screenshot.dataset.view = step.dataset.step;
  });
}

const zoom = document.querySelector('#zoom');
screenshot.addEventListener('click', event => {
  if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || !zoom.showModal) return;
  event.preventDefault();
  if (!zoom.querySelector('img')) zoom.append(screenshot.querySelector('img').cloneNode());
  zoom.showModal();
});
zoom.addEventListener('click', event => {
  if (event.target === zoom || event.target.closest('button')) zoom.close();
});

const copy = document.querySelector('.copy');
const result = document.querySelector('.copied');
const ru = document.documentElement.lang === 'ru';
let timer;
copy.addEventListener('click', async () => {
  const address = copy.querySelector('code');
  try {
    await navigator.clipboard.writeText(address.textContent);
    result.textContent = ru ? 'Адрес скопирован' : 'Address copied';
  } catch {
    const range = document.createRange();
    range.selectNodeContents(address);
    const selection = getSelection();
    selection.removeAllRanges();
    selection.addRange(range);
    result.textContent = ru ? 'Скопируй выделенный адрес' : 'Copy the selected address';
  }
  clearTimeout(timer);
  timer = setTimeout(() => { result.textContent = ''; }, 2500);
});
