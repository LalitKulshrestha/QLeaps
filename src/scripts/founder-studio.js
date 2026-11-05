import { motionPaused } from './motion.js';
export function initFounderStudio() {
  document.querySelectorAll('[data-founder-studio]').forEach((root) => {
    if (root.dataset.initialized) return;
    root.dataset.initialized = 'true';
    const tabs = [...root.querySelectorAll('[data-studio-tab]')];
    const scenes = [...root.querySelectorAll('[data-studio-scene]')];
    const play = root.querySelector('[data-studio-play]');
    const icon = root.querySelector('[data-studio-play-icon]');
    const bar = root.querySelector('[data-studio-progress]');
    const reduce = matchMedia('(prefers-reduced-motion: reduce)');
    let active = 0,
      timer,
      animation,
      visible = false,
      paused = reduce.matches;
    function stop() {
      clearTimeout(timer);
      animation?.cancel();
    }
    function sync() {
      stop();
      const running =
        visible &&
        !paused &&
        !reduce.matches &&
        !motionPaused &&
        !document.hidden;
      root.classList.toggle('is-paused', !running);
      play.setAttribute('aria-pressed', String(!paused && !reduce.matches));
      play.setAttribute(
        'aria-label',
        paused || reduce.matches
          ? 'Play writing demonstration'
          : 'Pause writing demonstration',
      );
      icon.setAttribute(
        'd',
        paused || reduce.matches ? 'M4 2l6 4-6 4Z' : 'M4 2v8M8 2v8',
      );
      bar.style.transform = `scaleX(${(active + 1) / scenes.length})`;
      if (!running) return;
      animation = bar.animate(
        [
          { transform: `scaleX(${active / scenes.length})` },
          { transform: `scaleX(${(active + 1) / scenes.length})` },
        ],
        { duration: 6500, easing: 'linear', fill: 'forwards' },
      );
      timer = setTimeout(() => select((active + 1) % scenes.length), 6500);
    }
    function select(index, manual = false) {
      active = index;
      if (manual) paused = true;
      tabs.forEach((tab, i) => {
        tab.setAttribute('aria-selected', String(i === index));
        tab.tabIndex = i === index ? 0 : -1;
      });
      scenes.forEach((scene, i) => {
        scene.hidden = i !== index;
        scene.classList.toggle('is-entering', i === index);
      });
      sync();
    }
    tabs.forEach((tab, index) => {
      tab.addEventListener('click', () => select(index, true));
      tab.addEventListener('keydown', (event) => {
        let next;
        if (event.key === 'ArrowRight') next = (index + 1) % tabs.length;
        if (event.key === 'ArrowLeft')
          next = (index + tabs.length - 1) % tabs.length;
        if (event.key === 'Home') next = 0;
        if (event.key === 'End') next = tabs.length - 1;
        if (next !== undefined) {
          event.preventDefault();
          select(next, true);
          tabs[next].focus();
        }
      });
    });
    play.addEventListener('click', () => {
      if (reduce.matches) return;
      paused = !paused;
      sync();
    });
    if ('IntersectionObserver' in window)
      new IntersectionObserver(
        (entries) => {
          visible = entries[0].isIntersecting;
          sync();
        },
        { threshold: 0.2 },
      ).observe(root);
    else visible = true;
    reduce.addEventListener('change', () => {
      paused = reduce.matches;
      sync();
    });
    document.addEventListener('visibilitychange', sync);
    document.addEventListener('ql-motion-change', sync);
    select(0);
  });
}
