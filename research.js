(() => {
  'use strict';
  document.documentElement.classList.add('js');
  const toggle = document.querySelector('.menu-toggle');
  const nav = document.querySelector('#navigation');
  if (toggle && nav) {
    const close = () => { toggle.setAttribute('aria-expanded', 'false'); nav.classList.remove('is-open'); nav.querySelectorAll('details[open]').forEach(item => { item.open = false; }); };
    toggle.addEventListener('click', () => {
      const open = toggle.getAttribute('aria-expanded') !== 'true';
      toggle.setAttribute('aria-expanded', String(open)); nav.classList.toggle('is-open', open);
    });
    nav.addEventListener('click', e => { if (e.target.closest('a')) close(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape' && toggle.getAttribute('aria-expanded') === 'true') { close(); toggle.focus(); } });
    document.addEventListener('click', e => { if (!e.target.closest('.site-header')) close(); });
  }
  const lab = document.querySelector('[data-bit-lab]');
  if (!lab) return;
  const bits = [0, 0, 0, 0, 0];
  const render = () => {
    lab.querySelectorAll('[data-bit]').forEach((button, i) => {
      button.setAttribute('aria-pressed', String(Boolean(bits[i])));
      button.querySelector('.bit-value').textContent = bits[i];
    });
    const syndrome = bits.slice(0, -1).map((b, i) => b ^ bits[i + 1]);
    lab.querySelectorAll('[data-check]').forEach((check, i) => { check.textContent = syndrome[i]; check.classList.toggle('active', Boolean(syndrome[i])); });
    document.querySelector('#syndrome').textContent = syndrome.join('');
    const weight = bits.reduce((a, b) => a + b, 0);
    document.querySelector('#lab-note').textContent = weight === 0 ? 'All bits agree. No disagreement is detected.' : weight === 5 ? 'All five bits flipped, yet the syndrome is still 0000. Agreement does not prove an absence of errors.' : 'The complementary error pattern gives the same syndrome. A decoder needs a noise model to choose between them.';
  };
  lab.querySelectorAll('[data-bit]').forEach((button, i) => button.addEventListener('click', () => { bits[i] ^= 1; render(); }));
  lab.querySelector('.reset-bits').addEventListener('click', () => { bits.fill(0); render(); });
  render();
})();
