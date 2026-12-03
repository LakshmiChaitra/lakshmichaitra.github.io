// This route is the original Fun view. The root route is always Professional.
// Keep stale legacy preferences from opening the retired professional design.
(() => {
  document.documentElement.dataset.background = 'glass';
  document.documentElement.dataset.hero = 'ribbon';
  document.documentElement.dataset.theme = 'paper';
  document.documentElement.style.colorScheme = 'light';
})();
