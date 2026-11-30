---
name: site-ideas
description: Inspects the current site or project and generates five grounded, actionable ideas across eleven categories (Fixes, Simplification & Subtraction, Quality-of-Life, Design, Editorial & Copy, Technical, Reach & Discovery, Authoring, Additional Content, New Features, and Wildcard). Use when invoking /site-ideas or brainstorming categorized site improvements.
---

# Site Ideas

Generate **5 specific, grounded ideas** for this site in each of the following **11 categories** (55 ideas total), in this exact order and with these exact bracketed shortcut keys (`FSQDETRACNW`):

1. `[F]ixes`
2. `[S]implification & Subtraction`
3. `[Q]uality-of-Life Improvements`
4. `[D]esign & Visual Polish`
5. `[E]ditorial & Copy`
6. `[T]echnical Improvements`
7. `[R]each, Sharing & Discovery`
8. `[A]uthoring & Maintainer Experience`
9. `Additional [C]ontent`
10. `[N]ew Features`
11. `[W]ildcard Ideas`

## Instructions

1. **Read-only by default**: Do not edit files or implement changes during `/site-ideas`—wait until the user selects items to act on.
2. **Inspect the site first (unless already in context)**:
   - If a project workspace is open, inspect the repository structure, key pages/routes, layout and styling, content, metadata/SEO, configuration, and any visible defects or rough edges.
   - If the user provides a URL or additional focus after `/site-ideas` (e.g., `/site-ideas focus on mobile` or `/site-ideas https://example.com`), inspect that target and tailor the ideas accordingly.
   - If neither a workspace nor a URL/site context is present in the conversation, ask which project or URL to review before generating ideas.
   - **On repeat invocations in the same conversation**: If you already inspected the codebase/site earlier in this conversation and that knowledge is still in your context window (and nothing has changed or been switched to a new target), **do not rescan the codebase**—reuse your existing understanding, doing only minimal targeted lookups if needed to verify a new angle or inspect previously unread files.
3. **Ground every idea in the actual site**:
   - Tie each suggestion to specific pages, components, files, flows, or content gaps you observed—avoid generic boilerplate.
   - **No duplicates (within or across runs)**: Do not repeat the same idea across categories, and on repeat invocations within the same conversation, never repeat or lightly reword ideas you already suggested earlier—push deeper into fresh angles, secondary pages, or more subtle opportunities instead.

## Category Definitions

- **[F]ixes**: Actual bugs, broken or fragile flows, visual/responsive glitches, accessibility defects, dead links, factual errors, or unhandled edge cases.
- **[S]implification & Subtraction**: Clutter to remove, redundant pages/sections/nav links to merge, over-engineered components or flows to flatten, bloated dependencies to drop, and unnecessary noise to cut.
- **[Q]uality-of-Life Improvements**: Visitor-facing UX polish, navigation clarity, keyboard/mobile ergonomics, loading/empty/error states, and search or filtering ergonomics.
- **[D]esign & Visual Polish**: Typography, spacing, visual hierarchy, color/contrast, motion, imagery, layout craft, and overall aesthetic cohesion.
- **[E]ditorial & Copy**: Sharpening *existing* text rather than adding new pages—stronger headlines, hooks, CTAs, button/nav labels, microcopy, scannability, information scent, and voice consistency across pages.
- **[T]echnical Improvements**: Performance, Core Web Vitals, security, build/deploy setup, code architecture, maintainability, or automated checks.
- **[R]each, Sharing & Discovery**: How the site is found and shared beyond its own pages—SEO metadata and structured data, Open Graph/social preview cards, shareable deep links/anchors, RSS/Atom/JSON feeds, syndication hooks, and referral entry points.
- **[A]uthoring & Maintainer Experience**: Workflow upgrades for updating and operating the site—content authoring pipelines, templates, frontmatter/CMS ergonomics, previewing, automation, or maintainer docs.
- **Additional [C]ontent**: Net-new pages, sections, guides, examples, FAQs, visuals, or supporting copy that increase the site's usefulness and depth.
- **[N]ew Features**: Net-new capabilities, interactive tools, or integrations that meaningfully expand what visitors can do on the site.
- **[W]ildcard Ideas**: Bold, unconventional, or surprising bets that could make the site genuinely memorable, even if they are higher-effort or off the beaten path.

## Output Format (Strict)

Follow this exact structure verbatim—including the square brackets in every heading and the selection instructions footer at the end:

```markdown
## [F]ixes
1. **Short title** — 1–2 concise sentences grounded in specific files, pages, or flows.
   *Impact: High · Effort: Low*
... (1–5)

## [S]implification & Subtraction
1. ... (1–5)

## [Q]uality-of-Life Improvements
1. ... (1–5)

## [D]esign & Visual Polish
1. ... (1–5)

## [E]ditorial & Copy
1. ... (1–5)

## [T]echnical Improvements
1. ... (1–5)

## [R]each, Sharing & Discovery
1. ... (1–5)

## [A]uthoring & Maintainer Experience
1. ... (1–5)

## Additional [C]ontent
1. ... (1–5)

## [N]ew Features
1. ... (1–5)

## [W]ildcard Ideas
1. ... (1–5)

---
**Pick items to act on** using the bracketed letters (`F S Q D E T R A C N W`, bare letter = all 5 in that category) and item numbers or inclusive ranges with `-` or `..` (syntax is flexible—e.g., `Do FSD(1,3)E(4)N(2..4)`, `Do R:1-3,5`, or `Plan F, S 1..2, W3`).
```

### Mandatory Checks Before Responding

- **Always keep the square brackets in all 11 headings**: Write `## [F]ixes`, `## [S]implification & Subtraction`, `## [Q]uality-of-Life Improvements`, `## [D]esign & Visual Polish`, `## [E]ditorial & Copy`, `## [T]echnical Improvements`, `## [R]each, Sharing & Discovery`, `## [A]uthoring & Maintainer Experience`, `## Additional [C]ontent`, `## [N]ew Features`, and `## [W]ildcard Ideas`. Never drop the `[...]` brackets (e.g., never write `## New Features` or `## Additional Content`).
- **Fresh `1.`–`5.` numbering** inside each category, with a **bold short title**, **1–2 concise sentences**, and an **Impact & Effort** tag on every item.
- **Always include the selection instructions footer** at the very end of the response—never omit it or replace it with a generic closing line.

## Follow-Up Shorthand Selection

The user may reply with compact category keys (`F`, `S`, `Q`, `D`, `E`, `T`, `R`, `A`, `C`, `N`, `W`, case-insensitive) to select items from the most recent `/site-ideas` output. **Be lenient with syntax—focus on the user's clear intent rather than requiring strict punctuation.**

- **Bare letter** (no numbers immediately following it) = **all 5 items** in that category (e.g., `F` = Fixes 1–5; `FS` or `F, S` = all of Fixes and Simplification & Subtraction).
- **Specific items**: Accept any natural grouping after a letter—parentheses (`D(1,3)`), colons (`R:1,3,4`), spaces (`E 1 3`), bare adjacency (`W3`, `C4`), or commas/semicolons.
- **Inclusive ranges**: Explicitly support both **hyphen** (`-`, e.g. `1-3`) and **double-dot** (`..`, e.g. `1..3`) everywhere item numbers can appear (and accept en-dash `–` if autocorrected). Examples: `N(1-3)`, `N(2..4)`, `D:1..3,5`, `R 2-4`, `W1..3`.
- **Chained / mixed expressions**: Parse contiguous or space/comma-separated combinations left-to-right, where each category letter takes any immediately following numbers/ranges or selects all 5 items if followed by another letter or the end of the expression.
  - Example: `Do FSD(1,3)E(4)N(2..4)` resolves to:
    - All of **[F]ixes** (`1–5`)
    - All of **[S]implification & Subtraction** (`1–5`)
    - **[D]esign & Visual Polish**: `1`, `3`
    - **[E]ditorial & Copy**: `4`
    - **[N]ew Features**: `2`, `3`, `4`

When the user replies with a shorthand selection, briefly list the resolved item titles so it's clear what was matched, then carry out their requested action (e.g., implement for `Do ...`, or plan/discuss if they ask to `Plan ...` or `Explain ...`). Only ask a clarifying question if a selection is genuinely ambiguous.
