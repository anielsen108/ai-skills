---
name: site-ideas
description: Inspects the current site or project and generates five grounded, actionable ideas across eight categories (Fixes, Quality-of-Life, Design, Technical, Authoring, Additional Content, New Features, and Wildcard). Use when invoking /site-ideas or brainstorming categorized site improvements.
---

# Site Ideas

Generate **5 specific, grounded ideas** for this site in each of the following **8 categories** (40 ideas total), in this exact order and with these bracketed shortcut keys (`FQDTACNW`):

1. **[F]ixes**
2. **[Q]uality-of-Life Improvements**
3. **[D]esign & Visual Polish**
4. **[T]echnical Improvements**
5. **[A]uthoring & Maintainer Experience**
6. **Additional [C]ontent**
7. **[N]ew Features**
8. **[W]ildcard Ideas**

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

- **[F]ixes**: Actual bugs, broken or fragile flows, visual/responsive glitches, accessibility defects, dead links, stale copy, or unhandled edge cases.
- **[Q]uality-of-Life Improvements**: Visitor-facing UX polish, navigation clarity, keyboard/mobile ergonomics, loading/empty/error states, and search or filtering ergonomics.
- **[D]esign & Visual Polish**: Typography, spacing, visual hierarchy, color/contrast, motion, imagery, layout craft, and overall aesthetic cohesion.
- **[T]echnical Improvements**: Performance, Core Web Vitals, SEO/structured data, security, build/deploy setup, code architecture, maintainability, or automated checks.
- **[A]uthoring & Maintainer Experience**: Workflow upgrades for updating and operating the site—content authoring pipelines, templates, frontmatter/CMS ergonomics, previewing, automation, or maintainer docs.
- **Additional [C]ontent**: New pages, sections, guides, examples, FAQs, visuals, or supporting copy that increase the site's usefulness and depth.
- **[N]ew Features**: Net-new capabilities, interactive tools, or integrations that meaningfully expand what visitors can do on the site.
- **[W]ildcard Ideas**: Bold, unconventional, or surprising bets that could make the site genuinely memorable, even if they are higher-effort or off the beaten path.

## Output Format

Use the exact bracketed headings in order (`## [F]ixes`, `## [Q]uality-of-Life Improvements`, `## [D]esign & Visual Polish`, `## [T]echnical Improvements`, `## [A]uthoring & Maintainer Experience`, `## Additional [C]ontent`, `## [N]ew Features`, `## [W]ildcard Ideas`), numbering **`1.`–`5.`** freshly inside each category. For each item, include:

- **Bold short title**
- **1–2 concise sentences** explaining the concrete recommendation and why it helps *this* site (referencing relevant pages, routes, or files where helpful)
- **Impact & Effort tag** on the same or next line, e.g. `Impact: High · Effort: Low`

At the end of the response, include a one-line prompt reminding the user they can pick whole categories or numbered items with shorthand (e.g., `Do FQD(1,3)C(4)N(2,4)` or `N:1,3,4`).

## Follow-Up Shorthand Selection

The user may reply using compact category keys (`F`, `Q`, `D`, `T`, `A`, `C`, `N`, `W`, case-insensitive) to select items from the most recent `/site-ideas` output:

- **Bare letter** (not followed by item numbers) = **all 5 items** in that category (e.g., `F` = all of Fixes; `FQ` = all of Fixes and Quality-of-Life).
- **Parentheses syntax**: `<KEY>(<nums>)`, e.g., `D(1,3)`, `C(4)`, `N(2,4)` (also accept ranges like `N(1-3)`).
- **Colon syntax**: `<KEY>:<nums>`, e.g., `N:1,3,4`.
- **Chained expressions**: Parse contiguous or space/comma-separated combinations left-to-right, where each letter either takes the immediately following `(...)` / `:<nums>` selector or selects the whole category if followed directly by another letter or the end of the expression.
  - Example: `Do FQD(1,3)C(4)N(2,4)` resolves to:
    - All of **[F]ixes** (`1–5`)
    - All of **[Q]uality-of-Life Improvements** (`1–5`)
    - **[D]esign & Visual Polish**: `1`, `3`
    - **Additional [C]ontent**: `4`
    - **[N]ew Features**: `2`, `4`

When the user replies with a shorthand selection, briefly list the resolved item titles so it's clear what was matched, then carry out their requested action (e.g., implement for `Do ...`, or plan/discuss if they ask to `Plan ...` or `Explain ...`).
