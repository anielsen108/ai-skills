---
name: code-explainer
description: Build a self-contained interactive HTML explainer ("field guide") for .NET source files — architecture diagrams, line-synced code step-throughs, hover-tooltip terms, glossary, and test-coverage mapping. Use when the user asks for a visual/HTML explainer, walkthrough, deep-dive doc, or field guide for code.
argument-hint: <file(s) to explain> [audience / focus notes]
---

# Interactive Code Explainer

Produce a single standalone `.html` file that teaches an expert reader how a piece of
code works, viewable straight from disk with no server and no network.

**Scope: .NET only.** Targets are C# / F# sources — the template's tokenizer, idiom
explanations, and test conventions (MSTest/xUnit/NUnit) assume .NET. No other-language
support.

A finished worked example lives at
`c:\repos\OAToolsCommonCSLibraries\docs\MSAuthentication-Explainer.html`.
`BACKLOG.md` in this folder records user-approved future ideas and explicitly rejected
categories — never add items from the rejected list.

## 1 · Establish inputs

- **Target file(s).** Read them fully before planning. Auto-detect related files —
  the matching test file, interfaces the type implements, DI registrations — and
  include the test file by default (a test-coverage section is high value even when
  not asked). Mention other related files and offer to fold them in.
- **Audience.** Default: expert in C#, novice in the domain. Never explain language
  syntax; always explain domain concepts (tooltips + glossary).
- **Output location & naming.** Default `<repo-root>/docs/<ClassName>-Explainer.html`
  (the repository's top-level docs folder, not the project's) — the `-Explainer`
  suffix is the standard naming convention; always use both unless the user names
  the file or location explicitly.

## 2 · Design plan (write it down before coding)

- **Palette:** the template derives everything from a handful of base tokens via
  `color-mix()` — per theme you choose only `--bg`, `--surface`, `--ink` and four
  hues (`--accent`, `--good`, `--bad`, `--warn`). Pick a subject-appropriate accent;
  green/red stay reserved for pass/fail semantics. Never hand-pick derived colors.
- **Favicon:** the template head has an inline-SVG data-URI favicon — swap glyph and
  fill to suit the subject.
- **Type:** system faces only — serif display (Cambria/Palatino/Georgia), sans body
  (Segoe UI/system-ui), mono code (Cascadia/Consolas). Never link a webfont URL.
- **Tier** — choose scope by subject size:
  - *Minimal* (small class, <~150 lines): hero, one step-through, glossary, footnotes.
  - *Standard* (typical class): + architecture diagram, anatomy table, decision
    flowchart, test section.
  - *Deluxe* (complex class or subsystem spanning several files): + guards/rules
    tables, sequence/state diagrams, layered/zoomable diagrams, multiple steppers,
    per-file sections.

## 3 · Standard components

The template ships these; delete what the tier doesn't need.

1. **Hero** — one-sentence thesis + facts strip (class, public surface, dependencies,
   test count).
2. **Architecture diagram** — flex/grid nodes + labeled arrows. **No mermaid, no CDN
   scripts** — they don't render from disk. Nodes can be `<a class="node" href="#…">`
   to deep-link sections. `role="img"` + `aria-label` on every diagram.
3. **Anatomy table** — every member: name, visibility, one-line role, § link.
4. **Step-through(s)** — the centerpiece. Real source at real line numbers via
   `Explainer.initStepper` (§4): step buttons, explanation pane, line-range highlight,
   auto-scroll, deep-linkable steps, arrow-key control. Use **scenarios** for preset
   walkthroughs (happy path / failure path / cached vs cold). Use **notes** for
   line-level margin notes, **links** to cross-link identifiers to the anatomy table,
   **marks** for diff (`add`/`del`) or test-phase (`arrange`/`act`/`assert`) tinting,
   **folds** to collapse boilerplate ranges.
5. **Decision flowchart** — vertical `.vflow` for branching logic and fallbacks.
6. **Sequence / layered / zoomable diagrams** — `.seq` for cross-boundary call
   sequences; `.layerchips` + `data-layers` to toggle overlays (e.g. happy vs error
   path); `class="zoomable"` + `.zoomview` for large diagrams. State-machine,
   class-relationship, and timeline diagrams compose from `.node`/`.vflow` primitives.
7. **Rules/guards tables** — for validation code: check | rejects | what it stops,
   plus accepted/rejected example cards.
8. **Test section** — one card per test: what it feeds in, what it asserts, and what
   implementation choice it *pins down*. Use AAA `marks` in test code panels. Explain
   where magic values (GUIDs, literals) come from. Finish with a coverage matrix that
   honestly names untested branches.
9. **Glossary** — card grid, `id` anchors, `:target` highlight. Every domain term in
   prose is `<a class="term" href="#g-…" data-tip="…">` — tooltip on hover/focus AND
   a link to its card (the chrome script console-warns on broken wiring). Per card:
   definition, official-docs link, "in this file" pointer, and the sections where the
   term appears. Order cards by concept dependency (prerequisites first), not
   alphabetically. Add one real-world analogy for genuinely hard concepts. Give every
   acronym a tooltip on first use.
10. **Explanation aids** — `<details class="tldr">` summary at the top of long
    sections; a "common caller mistakes" section when the API is misusable.
11. **Footnotes & quirks** — namespace mismatches, sync-over-async, dead code, TODO
    comments answered.
12. **Regen footer + metadata** — fill the three `<meta name="explainer-*">` tags
    (source path, git blob SHA via `git hash-object <file>`, date) and the footer
    line naming the commit and the exact regeneration command.

## 4 · Build mechanics

- Start from `template.html` in this skill's folder. Page chrome (scroll-spy TOC,
  live search, progress bar, back-to-top, heading anchors, collapsible sections,
  copy-code buttons, `[`/`]` section keys, print stylesheet, glossary audit)
  **initializes itself from the DOM** — no wiring, just keep the two script blocks.
- Code panels and steppers use the library in script 2:
  - `Explainer.renderCode(preEl, {src, first, notes, links, marks, folds})` for
    static panels.
  - `Explainer.initStepper('#id', {src, first, scenarios:[{name, steps:[{t,a,b,h}]}],
    notes, links, marks, folds})` for step-throughs; the container markup pattern is
    in the template. Multiple steppers per page are supported; give each container a
    unique id (enables `#id-sN` deep links).
- The file is large: write it in chunks. Write the skeleton ending in `<!--@NEXT-->`
  inside `<main>`, then repeatedly Edit-replace `<!--@NEXT-->\n</main>` with
  `section + <!--@NEXT-->\n</main>`.
- Embedding source in a JS string/template literal: check first for `` ` ``, `${`,
  and a literal closing script tag — escape or use an array of strings if present.

## 5 · Known pitfalls (each one has bitten before)

- **Inline-code style leaking into code panels.** A global
  `code{background:…;border:…}` rule will wrap every generated code line in a light
  pill on the dark panel (illegible). The template's
  `pre.code code{background:none;…}` reset must survive any CSS changes.
- **Scroll-into-view math.** `element.offsetTop` is relative to the nearest positioned
  ancestor — the scrollable `.codewrap` needs `position:relative` (already in the
  template) or stepper scrolling jumps wildly.
- **Literal closing script tag inside JS** (even in a comment) terminates the script
  element early.
- **Specificity fights.** Style through tokens; never restyle components inside the
  media query.
- **`prefers-reduced-motion`** must keep disabling smooth scroll and transitions.

## 6 · Verify before declaring done

1. Tag balance: `grep -o "<div[ >]" | wc -l` vs `</div>` for div/section/table/span/
   code/pre/ul/li/button — mismatches from void elements (`input`, `meta`, `link`)
   and tags mentioned inside comments are false positives; check them before fixing.
2. JS syntax: extract each `<script>` block and run it through
   `node -e "new Function(src)"`.
3. Open the page (or reason through it) and check the console: the chrome script
   warns about terms missing `data-tip`, terms pointing at missing glossary ids, and
   broken in-page anchors. Zero warnings expected.
4. Contrast pass: both themes — dark panel text, tooltip bubbles, pills. Anything
   styled with a hand-picked color instead of a token is suspect.
5. Confirm zero external requests (no `http` in `src=`/`href=` except documentation
   links that are meant to leave the page).
