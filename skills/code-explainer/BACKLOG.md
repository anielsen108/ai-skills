# code-explainer — feature backlog

Triage interview 2026-07-14: 100 ideas proposed, 46 accepted. Most template-able
items were implemented into `template.html` the same day (see below). When
generating an explainer, prefer pending items where they fit naturally. Never add
items from the rejected list.

## Standing directive

- **.NET only.** Explainers target C# / F# sources. Tokenizer, comment rules, idiom
  explanations, and test conventions (MSTest/xUnit/NUnit) are .NET-specific. No
  general language-adapter system.

## Implemented in template.html (2026-07-14)

Navigation & wayfinding — all auto-initializing chrome:
- Scroll-spy TOC · live search (glossary cards + code lines) · collapsible sections
  (localStorage) · reading progress bar · deep-linkable stepper steps (#id-sN) ·
  heading copy-anchor buttons · back-to-top · keyboard nav ([ ] sections, ←/→ stepper)

Code panels — `Explainer.renderCode` / `initStepper`:
- C#/F# syntax highlighting (self-contained tokenizer) · copy-code buttons ·
  line notes (ⓘ margin notes) · diff marks (add/del) · arrange/act/assert marks ·
  foldable regions (auto-expand when stepped into) · identifier cross-links ·
  multiple steppers per page · scenario presets (covers exception-path walkthroughs)

Diagrams:
- Clickable nodes (`a.node`) · sequence-diagram component (`.seq`) · zoom & pan
  (`.zoomable`) · layered overlays (`.layerchips` + `data-layers`) · print stylesheet

Glossary & structure:
- Terms are links to glossary cards with console audit for broken wiring ·
  `<details class="tldr">` per-section summaries

Theming & lifecycle:
- Single-accent `color-mix()` token derivation · inline-SVG favicon ·
  regen footer + `explainer-*` meta tags (source path, blob SHA, date)

Authoring guidance now in SKILL.md (content-side, per explainer):
- Related-file detection · magic-value provenance · learning-path glossary order ·
  term mini-index · official-docs links · analogies · acronym expander ·
  caller-mistakes section · template tiers (minimal/standard/deluxe) ·
  subsystem explainers (deluxe tier, per-file sections)

## Pending (accepted, not yet implemented)

- Flowchart trace dot synced to the active stepper step (needs per-explainer
  step→node mapping; consider an `Explainer` helper)
- Architecture mini-map ("you are here") per section
- SVG export of diagrams (hard: diagrams are HTML/CSS; print stylesheet covers PDF —
  revisit only if genuinely needed)
- Dedicated state-machine / class-relationship / timeline diagram components
  (currently composed from `.node`/`.vflow` primitives; promote to first-class CSS
  if a real explainer strains the primitives)
- Staleness *banner* (runtime warning when source changed — static pages can't diff
  themselves; would need a generated-time check step instead)

## Rejected categories (do not resurrect without asking)

- Gamification & exercises: quizzes, predict-the-output, flashcards, depth toggles
- Live simulators/sandboxes: input decoders, guard sandboxes, what-if toggles, truth tables
- Auto-analysis sections: git history, reverse-dependency graphs, security flags,
  performance notes, mutation hints, coverage badges, test-pyramid visuals,
  run-this-test commands, missing-test skeletons, property-based suggestions
- Stepper motion: auto-play, hover-to-evaluate, animated arrow pulses
- Reading-comfort controls: density/font-size toggles, high-contrast theme, dyslexia font
- Visual polish: hero watermark, section icons, scroll-reveal, styled scrollbars
- Verification tooling: bundled verify script, screenshot pass, WCAG checker, anchor
  checker (keep doing the manual SKILL.md §6 checks; the in-page console audit stays)
- Integrations: vscode:// links, companion .md, Artifact publishing, README snippets
- Multi-page infrastructure: docs index, cross-page glossary, batch mode,
  size-splitting, top-tabs layout, incremental updates, regeneration config islands
- Branding/domain palette presets; project overview mode
- Wildcards: presenter notes, guided tour, team Q&A, preference memory
