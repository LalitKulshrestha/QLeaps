import { initMotion, initReveals } from './motion.js';
import { initNavigation } from './navigation.js';
import { initServiceExplorer, initServiceEnquiry } from './services.js';
import { resolveLegacyLinks } from './legacy-links.js';

initMotion();
initNavigation();
initReveals();
initServiceExplorer();
initServiceEnquiry();
resolveLegacyLinks();
// A lazily loaded feature can fail (offline, or a stale tab after a deploy
// removed old chunks). Log it, and tell users on form pages how to reach us.
function loadFeature(name, loader, onError) {
  return loader().catch((error) => {
    console.error(`[ql] ${name} failed to load`, error);
    if (onError) onError();
  });
}
function formsUnavailable() {
  document
    .querySelectorAll('#cvStatus,#jobStatus,#msgStatus,#feedbackStatus')
    .forEach((el) => {
      el.textContent =
        'This form couldn’t load. Please refresh the page or email contact@qleaps.in.';
      el.className = 'submission-status error';
    });
}
if (
  document.querySelector(
    '#cvForm,#jobForm,#msgForm,#feedbackForm,#serviceForm,#rolesList,#activeMandatesStatus',
  )
)
  loadFeature(
    'forms',
    () => import('./forms.js').then((module) => module.initForms()),
    formsUnavailable,
  );
if (document.querySelector('#blogSearch'))
  loadFeature('knowledge', () =>
    import('./knowledge.js').then((module) => module.initKnowledge()),
  );
if (document.querySelector('.open-dossier-btn,[data-open-dossier]'))
  loadFeature('dossier', () =>
    import('./dossier.js').then((module) => module.initDossierModal()),
  );
if (document.querySelector('#qlFit'))
  loadFeature('recruitment interactions', () =>
    import('./recruitment-interactions.js').then((module) =>
      module.initRecruitmentInteractions(),
    ),
  );
if (document.querySelector('#heroCanvas'))
  loadFeature('hero canvas', () =>
    import('./recruitment-canvas.js').then((module) =>
      module.initHeroClashCanvas(),
    ),
  );
if (
  ['/', '/index.html', '/recruitment/', '/recruitment'].includes(
    location.pathname,
  )
)
  loadFeature('audio', () =>
    import('./audio.js').then((module) => module.initBackgroundMusic()),
  );
