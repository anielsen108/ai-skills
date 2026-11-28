---
name: essay-explainer
description: 'Build a self-contained interactive HTML explainer ("argument field guide") for an essay or other argumentative prose — first distill the essay into a deep, formally structured argument outline, then treat that outline as source code: argument-map diagrams, line-synced outline step-throughs, hover-tooltip terms, glossary, and objection stress-tests. Use when the user asks for an argument map, essay explainer, walkthrough, deep-dive, or field guide for an essay, article, op-ed, or paper.'
argument-hint: <essay file> [audience / focus notes]
---

# Interactive Essay Explainer

A code explainer whose "source code" is an **argument outline** you distill from
the essay first: line-numbered source, step-throughs and a glossary, applied to
an argument. The outline is what the page teaches;
the essay is its upstream source. Produce a single standalone `.html`, viewable
straight from disk with no server and no network.

`BACKLOG.md` in this folder records standing directives and the inherited
rejected-feature categories — never add items from the rejected list.

## 1 · Establish inputs

- **Target essay.** Get the full text (file preferred; fetch if given a URL) and
  read it completely before outlining. Number the paragraphs first — all `¶N`
  provenance refs point at this numbering, so record it (e.g. a scratch copy with
  `¶N` prefixes).
- **Audience.** Default: smart general reader, novice in the essay's domain.
  Never explain ordinary rhetoric or common words; always explain domain concepts
  (tooltips + glossary).
- **Output location & naming.** Default `<essay's folder>/<EssayName>-Explainer.html`
  (repo `docs/` folder if the essay lives in a repo). The `-Explainer` suffix is
  the standard convention; use it unless the user names the file explicitly.

## 2 · Distill the argument outline (before any HTML)

Write the outline in **argument outline notation (AON)** in a scratch file and
iterate against the essay until it passes the audit below. Only then embed it.
Finalize the outline before writing walkthrough steps — step `a`/`b` ranges are
outline line numbers, and late outline edits silently shift them.

### AON node types

| Keyword | ID | Role |
|---|---|---|
| `THESIS` | T | The essay's central claim (usually one) |
| `CLAIM` | C | Intermediate conclusion — supported below, supports above |
| `PREMISE` | P | Atomic reason offered as true |
| `EVIDENCE` | E | Citation, study, fact, or observation offered as proof |
| `WARRANT` | W | The inference license connecting support to its claim |
| `ASSUMPTION` | A | Background commitment the argument needs |
| `DEFINITION` | D | A term the essay defines or stipulates |
| `EXAMPLE` | X | Illustration — clarifies, doesn't prove |
| `OBJECTION` | O | Counterargument, in-text or `[steelman]` |
| `REBUTTAL` | R | The essay's answer to an objection |
| `CONCESSION` | K | A point granted to the other side |
| `QUALIFIER` | Q | Scope limit on a claim |
| `IMPLICATION` | I | Consequence the essay draws from the thesis |

### Line grammar

```
<indent> TYPE ID [relation TARGET[, TARGET]] "compact paraphrase"  ¶N[-M]  [tag]…  // commentary
```

- **Indent** 2 spaces per level. Nesting implies the relation, and the child's
  type fixes which one: a `CLAIM`, `PREMISE`, `EVIDENCE` or `WARRANT` `supports`
  its parent; an `OBJECTION` `attacks` it; a `REBUTTAL` `answers` it; a
  `QUALIFIER` `qualifies` it; a `DEFINITION` `defines` a term in it; an `EXAMPLE`
  `illustrates` it; a `CONCESSION` `concedes` a point against it; an
  `ASSUMPTION` is something the parent `assumes`; an `IMPLICATION` is something
  the parent `implies`. Write the relation explicitly only when it differs or
  crosses the tree (`OBJECTION O2 attacks C1, C3`).
- **`cites`** is the one verb that takes no target: it marks an `EVIDENCE` line
  whose quoted text names a source (`EVIDENCE E1 cites "Bloom et al., Stanford
  WFH trial"`).
- **IDs** are the type letter + a per-type counter (`T1`, `C3`, `O2`) — unique
  page-wide; they anchor the claim inventory and cross-links.
- **Paraphrase** is always a double-quoted, neutral, atomic restatement in your
  words — never long verbatim quotation, and no smuggled evaluation (verdicts
  belong in stress tests and notes, not in node text).
- **Provenance** `¶N` or `¶N-M` = real paragraph numbers from §1. Omit only on
  analyst-added nodes, which instead carry `[unstated]` or `[steelman]`.
- **Tags** in brackets classify the node: `[empirical]` `[normative]`
  `[conceptual]` `[causal]` `[anecdotal]` `[unstated]` `[steelman]` `[weak]`.
- **`//` comments** are analyst margin commentary, sparing.

### Depth requirements (the outline is the product — go deep)

- Every paragraph of the essay maps to ≥1 node, or is explicitly listed as
  framing/filler in the coverage matrix. No silent gaps.
- Decompose until each `PREMISE` is atomic — a single proposition a reader could
  accept or reject on its own.
- Every non-obvious inferential step gets a `WARRANT`; unstated warrants and
  assumptions are made explicit, tagged `[unstated]`, and marked `add`.
- Add `[steelman]` objections for the strongest attacks the essay never
  addresses — these feed the stress-test coverage matrix.
- Expect ≥3 levels below the thesis and, for a typical long-form essay, dozens
  of nodes. An outline that fits on one screen is not done.

### Outline audit (must pass before embedding)

Walk the essay start to finish: every `¶` mapped or logged. Walk the outline:
every ID unique, every relation target exists, every `[unstated]`/`[steelman]`
node marked `add` and surfaced in the stress-test section.

## 3 · Design plan (write it down before coding)

- **Palette:** the template derives everything from a handful of base tokens via
  `color-mix()` — per theme you choose only `--bg`, `--surface`, `--ink` and four
  hues (`--accent`, `--good`, `--bad`, `--warn`). Pick a subject-appropriate
  accent; green/red stay reserved for supports/attacks semantics. Never hand-pick
  derived colors.
- **Favicon:** the template head has an inline-SVG data-URI favicon. Its default
  glyph is `∴`; swap glyph and fill per subject.
- **Type:** system faces only — serif display (Cambria/Palatino/Georgia), sans
  body (Segoe UI/system-ui), mono code (Cascadia/Consolas). Never link a webfont
  URL.
- **Tier** — choose scope by essay size:
  - *Minimal* (short op-ed, <~15 ¶): hero, full-outline panel, one walkthrough,
    glossary, footnotes.
  - *Standard* (typical essay): + argument map, claim inventory, dialectical-fork
    flowchart, stress-test section.
  - *Deluxe* (long-form or multi-part): + assumptions table, sequence diagrams for
    extended dialectic, layered/zoomable maps, multiple walkthroughs, per-part
    sections.

## 4 · Standard components

The template ships these; delete what the tier doesn't need.

1. **Hero** — the thesis in one sentence + facts strip (author, venue/year,
   paragraph count, node count, objections handled).
2. **Argument map** — flex/grid nodes + labeled arrows (`supports`/`attacks`/
   `answers`). Thesis = `hero-node`; objections `.node.obj`; rebuttals `.node.reb`;
   dashed `.ext` = context beyond the essay. **No mermaid, no CDN scripts.**
   `role="img"` + `aria-label` on every diagram.
3. **Claim inventory** — every node worth naming: ID, type, one-line paraphrase,
   relation, ¶ refs, § link.
4. **Full-outline panel** — a static `Explainer.renderCode` panel of the entire
   outline (folds per part) so the whole argument is scannable and live-searchable.
5. **Walkthrough(s)** — the centerpiece: `Explainer.initStepper` over the outline.
   Use **scenarios** for preset paths ("Main line" thesis→support, "Dialectic"
   objection→rebuttal→concession, "Evidence audit"). Use **notes** for line-level
   commentary, **links** to cross-link node IDs to the claim inventory, **marks**
   (`add` = analyst-added, `del` = withdrawn/conceded away, arrange/act/assert =
   setup/move/payoff of a passage), **folds** to collapse settled subtrees.
6. **Dialectical-fork flowchart** — vertical `.vflow` for the essay's key forks
   ("Accept P1?" → thesis stands / falls to O1).
7. **Assumptions table** — assumption, tag, what rests on it, what falls if it's
   false. The `[unstated]` rows are the interesting ones.
8. **Stress-test section** — one card per objection: what it targets, the essay's
   answer, and a verdict pill (answered / partial / unanswered). `[steelman]`
   objections are always "unanswered by the text". Finish with a coverage matrix
   that honestly names unsupported claims, unanswered objections, and unmapped
   paragraphs.
9. **Glossary** — card grid, `id` anchors, `:target` highlight. Every domain term
   in prose is `<a class="term" href="#g-…" data-tip="…">` — tooltip on hover/focus
   AND a link to its card. Per card: definition, authoritative link (SEP,
   dictionary, primary source), "in this essay" pointer, sections where it appears.
   Order by concept dependency, not alphabetically. One real-world analogy for
   genuinely hard concepts; every acronym gets a tooltip on first use.
10. **Explanation aids** — `<details class="tldr">` summary atop long sections; a
    "common misreadings" section when the essay is often misread.
11. **Footnotes & quirks** — rhetorical moves that aren't arguments, equivocations,
    scope shifts, motte-and-bailey patterns, terms that drift mid-essay.
12. **Regen footer + metadata** — fill the three `<meta name="explainer-*">` tags
    (essay path, blob SHA via `git hash-object <file>`, date) and the footer line
    naming the exact regeneration command.

## 5 · Build mechanics

- Start from `template.html` in this skill's folder. Page chrome (scroll-spy TOC,
  live search, progress bar, back-to-top, heading anchors, collapsible sections,
  copy-code buttons, `[`/`]` section keys, print stylesheet, glossary audit)
  **initializes itself from the DOM** — no wiring, just keep the two script blocks.
- Outline panels and steppers use the library in script 2:
  - `Explainer.renderCode(preEl, {src, first, notes, links, marks, folds})` for
    static panels.
  - `Explainer.initStepper('#id', {src, first, scenarios:[{name, steps:[{t,a,b,h}]}],
    notes, links, marks, folds})` for step-throughs; the container markup pattern is
    in the template. Multiple steppers per page are supported; give each container a
    unique id (enables `#id-sN` deep links).
- The file is large: write it in chunks. Write the skeleton ending in a
  `<!--@NEXT-->` comment just before `</main>`, then repeatedly replace
  `<!--@NEXT-->\n</main>` with `section + <!--@NEXT-->\n</main>`. Remove the
  comment when the last section is in.
- Before embedding the outline, check it for `` ` ``, `${`, and a literal closing
  script tag — escape them or use an array of strings if present.
- The tokenizer targets AON, not C#/F#: keywords = node types + relation verbs;
  `"…"` paraphrases render as strings; `[tags]` render in the number color;
  `¶` refs render muted; IDs light up via the capitalized-word rule. There is
  deliberately **no single-quote string rule**, so an apostrophe in a paraphrase
  renders as plain text.
- `first` is an outline line number (usually 1), not a source line.
- Embed the outline as a `String.raw` template literal, as the template does.
  Apostrophes, double quotes and backslashes are then literal. In a quoted JS
  string an apostrophe such as the one in "don't" ends the string and the page
  fails to load.

## 6 · Known pitfalls

Template-level:

- **Inline-code style leaking into outline panels.** A global
  `code{background:…;border:…}` rule will wrap every generated line in a light
  pill on the dark panel (illegible). The template's
  `pre.code code{background:none;…}` reset must survive any CSS changes.
- **Scroll-into-view math.** `element.offsetTop` is relative to the nearest
  positioned ancestor — the scrollable `.codewrap` needs `position:relative`
  (already in the template) or stepper scrolling jumps wildly.
- **Literal closing script tag inside JS** (even in a comment) terminates the
  script element early.
- **Specificity fights.** Style through tokens; never restyle components inside
  the media query.
- **`prefers-reduced-motion`** must keep disabling smooth scroll and transitions.

Essay-specific:

- **Outline drift.** Editing the embedded outline after steps are written shifts
  every `a`/`b` range below the edit. Finalize the outline first; re-audit ranges
  after any late change.
- **Invented provenance.** Every `¶N` must point at the real numbered paragraph;
  a wrong ref is worse than none. Analyst-added nodes get tags, not fake refs.
- **Editorializing paraphrases.** Node text states what the essay claims, not
  whether it's right. Evaluation lives in stress tests, notes, and footnotes.
- **Over-quoting.** The outline paraphrases; keep verbatim quotation to short
  phrases inside explanations, not node text — fidelity and copyright both.

## 7 · Verify before declaring done

1. Tag balance: `grep -o "<div[ >]" | wc -l` vs `</div>` for div/section/table/span/
   code/pre/ul/li/button — mismatches from void elements (`input`, `meta`, `link`)
   and tags mentioned inside comments are false positives; check them before fixing.
2. JS syntax: extract each `<script>` block and run it through
   `node -e "new Function(src)"`.
3. Open the page (or reason through it) and check the console: the page warns
   about terms missing `data-tip`, terms pointing at missing glossary ids, broken
   in-page anchors, and step ranges outside the outline. Zero warnings expected.
4. Contrast pass: both themes — dark panel text, tooltip bubbles, pills. Anything
   styled with a hand-picked color instead of a token is suspect.
5. Confirm zero external requests (no `http` in `src=`/`href=` except reference
   links that are meant to leave the page).
6. Outline audit re-run against the embedded copy: IDs unique, relation targets
   exist, every ¶ mapped or logged, step `a`/`b` ranges within the outline's line
   count, every `[steelman]`/`[unstated]` node appears in the stress-test section.
