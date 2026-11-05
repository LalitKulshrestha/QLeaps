# Founder Voice content adaptation — 5 November 2026

Reviewed the existing live Founder Voice layout before adapting the supplied /Users/lalit/Downloads/founder-voice.html. Treated its developer comments as reference material rather than deployment instructions.

## Included

- Dedicated Founder Voice main-navigation tab, correctly active only on that page.
- Existing /founder-voice/ URL retained; replaced the generic service rendering with a dedicated page, avoiding duplicate routes.
- Existing Space Grotesk/Instrument Sans fonts, header/footer, blue-white palette, hero image, service heading scale and spacing retained. No new external fonts or media.
- Founder-focused hook, free sample CTA, fictional writing comparison, monthly proposal of 12 posts and 2 newsletters, 45-minute planning conversation, revision scope, approval process, related employer/careers writing and eight FAQs.
- Sample requests use the existing contact handler and Submissions tab. Name/email/consent required; LinkedIn, company website and brief are serialized into Message. No simulated success message, new paid service or backend migration.
- SEO title/description, Service and breadcrumb structured data; FAQ markup generated from the same data as the visible questions.

## Editorial choices

- Omitted the unnamed writer's experience figures and promised future bio until approved evidence is provided.
- Removed blanket criticism of AI tools and did not introduce an operational AI claim.
- Omitted guaranteed one-working-day response/delivery. The form accurately requests a review and follow-up.
- Retained proposed engagement terms from supplied content, with final scope/ownership confirmed in writing.
- Kept the existing non-confidential-brief policy. The sample does not request confidential customer or revenue data or account credentials.
- Used one verified, clearly dated research fact rather than three large statistics. Source: 2024 Edelman–LinkedIn report, page 8, 73% of B2B decision-makers; study surveyed 3,484 executives in seven countries. It is explicitly not a Quantum Leaps client result.
  https://www.edelman.com/sites/g/files/aatuss191/files/2024-02/_2024%20Edelman-LinkedIn%20B2B%20Thought%20Leadership%20Impact%20Report%20Final.pdf

## Validation

- Production build, all automated tests, Prettier and whitespace check passed.
- 29 routes retained; local links/assets, canonical and sitemap tests passed.
- Added contract checks for navigation, required sample-form fields and exact visible FAQ/structured-data parity.
- Browser width checks at 320, 390, 768, 1024, 1280 and 1440 px: no horizontal overflow; original heading font confirmed; only Founder Voice navigation active.
- Native FAQ expansion, mobile menu and sample CTA checked.
- Isolated local sample request returned LOCAL-TEST-1; captured payload includes source label, LinkedIn URL, company website and brief. No production Google write or email was performed.
- No browser console errors captured during final preview.

Local review only. No commit, push or deployment performed. No Apps Script change required. The existing webhook stores enquiries; this work does not add email delivery automation.

## Editorial workspace animation

Replaced the photo/text demo and earlier thread/manuscript iterations with an original three-scene editorial workspace, informed by the user's dashboard-animation reference: https://dribbble.com/shots/24673090-Team-Management-Dashboard-UI-Animation

Scenes: founder brief, LinkedIn-style draft preview, review and illustrative editorial plan. Native HTML/CSS/JS, no copied media, no video download and no additional service dependencies. Clearly labelled as a service demonstration, not a connected publishing app. The heading and site fonts remain unchanged.

Automatic playback, manual stage selection, arrow-key navigation and pause/resume verified in browser. Timer stops offscreen, when the page is hidden, or under reduced-motion preferences; reduced-motion visitors can inspect scenes manually. All scenes share the same grid footprint to avoid layout shifts. At 320/390/768/1280 px the three scene frame heights remained identical within each width and no page overflow was detected. Fresh build, tests and formatting passed. No deployment performed.

## Foreground image restored; video moved into background

At the user's direction, restored the original founder photo in the hero and moved FounderStudio into a dedicated lower section after How it works. Created a new original 10-second MP4 editorial-network background inspired by the user's isometric-dashboard reference. It uses no reference footage and requires no external media host or service. Foreground fonts and 18 px label spacing retained.

Browser verification at 320/390/768/1280 px: original photo in hero, demo outside hero and farther down the page, no horizontal overflow. Background video decoded at readyState 4, duration 10 s, played while visible and paused when scrolled to the lower demo. A white overlay keeps the headline and supporting copy readable. Reduced-motion/data-saver behavior uses the existing shared motion handling.

## Executive editorial example

Replaced the generic hiring anecdote in The brief and The writing with a coherent CEO argument: leadership capacity, decision rights, succession planning and sustainable growth. Audience and editorial checks now reflect founders and boards. The example remains explicitly illustrative; it does not attribute results or statements to a real client. No form, animation or publishing behavior changed.

Verification: production build and existing test suite passed; component formatted and diff whitespace checked. Browser checks at 320/390/768/1280 px confirmed both scenes fit without horizontal overflow and retain equal frame height when switched. No production deployment performed.
