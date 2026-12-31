(() => {
  const stage = document.querySelector('.stage');
  const light = navigator.connection?.saveData || navigator.deviceMemory <= 2;
  if (light) stage.classList.add('lightweight');

  // Static positions make the star field stable between visits and on resize.
  const stars = document.querySelector('.stars');
  if (!light) {
    for (let n = 1; n <= 34; n++) {
      const star = document.createElement('i');
      star.style.left = (n * 61.803 % 100) + '%';
      star.style.top = (n * n * 7.13 % 41) + '%';
      star.style.setProperty('--size', (.85 + (n * 7.9 % 1.7)) + 'px');
      star.style.setProperty('--period', (3 + n % 6) + 's');
      star.style.setProperty('--delay', (-n * .43) + 's');
      stars.append(star);
    }
  }
})();
