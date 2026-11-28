---
name: voter-quiz
description: Build a personalized, shareable interactive voter quiz for any specific election and location. Use when the user wants to create a voter guide, voting recommendation tool, ballot quiz, or "should I vote yes/no" matcher for a particular election (federal, state, local, primary, general, special). Covers researching the actual ballot for the user's location, writing policy-level questions, scoring candidates and ballot measures, and assembling a self-contained HTML artifact users can share with friends and neighbors. Always policy-level questions only, never general orientation. Also use when user mentions "voter quiz", "ballot guide", "election quiz", "voting recommendations", or asks how they should vote in a specific election.
---

# Voter Quiz Builder

## Overview

Build a single-file interactive HTML quiz that asks 10–25 policy-specific yes/no questions, then matches answers to candidates and ballot measures on a specific election ballot. The output is a single HTML file the user can share by sending it or hosting it. Online it loads its two typefaces from Google Fonts; offline it falls back to system fonts. It fetches nothing else.

The matching is methodologically clean and honest:
- Only specific policy stances matter (no "are you progressive?" calibration)
- Recommendations are limited to viable candidates (nobody with no realistic path under this election's rules); the rest are listed as on the ballot but not matched
- Too few answers means no recommendation at all, and a measure with no signal says so
- Direct-policy answers override aggregate scoring for ballot measures that map 1:1 to a question
- Reasons are extracted from the user's actual answers, not invented

## What Ballots It Covers

Any ballot made of two kinds of contest:

- **Contests between candidates**, however decided: plurality, top-two, runoff, party primary (open or closed), vote-for-N, ranked choice. The template has a setting for each (Step 6).
- **Yes/no questions**: measures, propositions, referendums, judicial retention, recalls.

Nothing in the template is tied to a country, state, party system or office. Its data blocks hold one worked example, a general election in an invented city (Harrowmere, Tessaly County, state of Westmark), which you replace entirely. Where a ballot asks for a vote on party lists, treat each list as a candidate.

## When to Use

- User asks to make a voter quiz, ballot guide, voter guide, or election matcher
- User wants to help friends/neighbors decide how to vote in a specific upcoming election
- User mentions an upcoming primary, general, or special election and wants a tool to share
- User invokes "voter-quiz" by name

## Process

Walk through these steps in order. Each one feeds the next.

### Step 1: Gather Inputs

Ask the user, with the host's question tool if it has one (`ask_user_input_v0` in claude.ai, `AskUserQuestion` in Claude Code), otherwise in plain text:

1. **Which election?** (e.g., "California June 2, 2026 Statewide Direct Primary"; "November 5, 2024 General Election in NYC"; "Massachusetts March 2026 Special Election")
2. **Where do you live?** Be specific — city + county or specific district. The more specific, the better the ballot match.

If the user already supplied this in conversation, skip the questions and confirm.

### Step 2: Research the Ballot

Use the host's web search and page-fetch tools to find the actual ballot for the user's location. If the host has no web access, say so and ask the user to paste or upload their sample ballot and voter guide. Never build a ballot from memory. Sources to prioritize:

- **The local elections office** (county registrar or clerk, city clerk, electoral commission) — most authoritative for local races and measures
- **The state or national election authority** (in the US, the Secretary of State) — for state/federal races and statewide measures
- **Ballotpedia** — good summaries, but verify against official sources
- **Local news** (Patch, local newspapers) — useful for context, candidate profiles, race coverage

Identify and list every contest on this voter's ballot, in the ballot's own order and under its own section names. On a US ballot that usually means:
- **Federal races** (US House, US Senate, President when applicable)
- **Statewide offices** (Governor and the other executive offices the state elects)
- **State legislature** (the user's districts in each chamber)
- **Judicial contests** (elections and retention votes)
- **County offices** (commissioner or supervisor for the user's district, Sheriff, DA, etc.)
- **City offices** (Mayor, City Council — these may not be on this specific ballot)
- **School board and special districts** (often local-only)
- **Ballot measures** (statewide and local)

Record how each contest is decided, because the quiz must describe it correctly: plurality, top-two, runoff threshold, party primary, how many seats (vote for N), ranked choice. Record also whether every voter gets the same ballot. In a closed or semi-closed primary they do not: note which contests appear on which party's ballot.

For each contested race, list candidates with: name, party preference, ballot designation (the brief description that appears next to their name on the ballot), and an initial viability assessment.

For each measure, capture: the official designation (Measure A / Prop 12 / etc.), what it does, the funding mechanism if any, and the threshold to pass.

### Step 3: Determine Question Count and Axes

**Question count scales with ballot complexity:**

| Ballot type                                       | Questions |
|---------------------------------------------------|-----------|
| Sparse (1–3 contested races, maybe 1 measure)     | 10–14     |
| Standard primary (5–10 contested + 1–2 measures)  | 14–18     |
| General election (10–20 contested + multi measures) | 18–25   |

Hard limits: 10 minimum (need enough to discriminate), 28 maximum (completion drops past this).

**Axes must be derived from the actual races on this ballot — not picked from a generic list.**

The axes exist to discriminate between viable candidates. The right axes are the dimensions on which viable candidates on this specific ballot actually disagree. Different axes for different elections — sometimes radically different.

Workflow:
1. Pull up the viable candidate list from Step 2.
2. For each contested race, identify the axes of *real* disagreement among the viable candidates. ("Both Ds agree on climate but split on housing." → housing matters here, climate doesn't discriminate.)
3. Pool the axes across all races. Some will be common (progressive/conservative ideology shows up almost everywhere). Some will be race-specific (a school board race might surface "traditional curriculum vs progressive pedagogy" that doesn't appear anywhere else on the ballot).
4. Pick 4–7 axes total, prioritizing those that discriminate in the *most* contested races.

A sample list of common axes is in `references/question-design.md` — use it as a starting menu only. Add custom axes whenever the ballot needs them. Drop standard axes the ballot doesn't need. The axes you settle on go into the template's `AXES` block (Step 6); an axis used anywhere else but not declared there takes no part in matching.

**Examples of when to deviate from defaults:**

- Ballot with no transit measure and no candidates with sharp transit positions → drop `transit`
- School board race featured prominently → add `educationTraditional` axis, possibly `parentRights`
- Big-city race with sharp policing-reform divide → split `safetyHawk` into `policeFunding` and `prosecutorReform`
- Ballot with a major water/growth measure → add a `growth` or `waterPolicy` axis
- Race featuring a notable abortion-rights candidate → add `abortion` axis, even in a place where the question is usually treated as settled
- Coastal commission seat → add `coastalDevelopment` axis

**Bad axis design** (avoid):
- Axes that score the same for every viable candidate (no discrimination)
- Generic axes that don't appear in any specific race ("trustworthiness")
- Axes that double-count the same disagreement under different labels

### Step 4: Write Policy Questions

Read `references/question-design.md` for full guidance.

**Hard rule: every question is policy-specific.** No general orientation, identity, or salience questions allowed. Each question asks about a specific government action.

For each ballot measure that has a substantive policy stance behind it, write a question that maps directly to the measure (this enables direct-answer-first logic in Step 6). Example: a sales tax to extend the light rail → "The light rail line should be extended to the airport."

### Step 5: Research and Score Candidates

Read `references/candidate-scoring.md` for full guidance.

For each candidate in each contested race:
- Score on each axis (-100 to +100)
- Mark `viable: true` (default) or `viable: false` for fringe / dropped-out / very low-profile. Judge viability by this election's rules, not by party label
- Include `party`, `desc` (ballot designation), `name`

Track which candidates dropped out — these get `viable: false` AND should be noted in the artifact intro if the user might wonder.

### Step 6: Assemble the Artifact

Use the template at `assets/quiz-template.html`. Read it in full, then replace the data in every block marked `// CUSTOMIZE:`. In file order:

1. **AXES** — the axes from Step 3: a `weight` each (about 0.5 to 1.5), and `high` / `low` wording for the "Your Profile" line
2. **AREA** — `id`, `label`, `meta`, plus any district numbers you want to use as `{area.KEY}` (and `{area.KEYOrd}` for "2nd") in race titles and slate keys
3. **Election labels** — `ELECTION_LABEL`, `ELECTION_DATE_LONG`, `VERIFY_URL` (the official voter guide), `RESEARCHED_ON`, and `DISCLAIMER_HTML`, whose second sentence must describe this election's rules and who was left out as not viable
4. **PARTIES** — party codes and the labels this ballot prints
5. **BALLOT_CHOICES** — empty unless the voter picks a ballot (closed primary); then one entry per ballot
6. **QUESTIONS** — the 10–25 policy questions with their axis deltas
7. **CANDIDATES** — all the candidate slates, keyed by race
8. **UNCONTESTED** — seats for which only one candidate filed. A race with several candidates of whom one is viable stays in CANDIDATES
9. **MEASURES** — each with `title`, `summary`, `directQuestion` (the exact text of the question that decides it), `directYesMeans` (`'no'` when a YES to the question means voting NO, as on a repeal), `directNote`, `yesProfile` / `noProfile`, `caseFor` / `caseAgainst`. Retention votes and recalls go here too
10. **RACE_GROUPS** — sections and races in ballot order. Per race: `title`, `slate`, `n` (matches shown), `meta` (how it is decided), and where they apply `seats` (vote for N), `ranked: true` (ranked choice), `ballot` (which BALLOT_CHOICES id it appears on)

The page title, welcome text and download filename are built from AREA and the election labels; there is no other copy to edit.

Save the result as a single HTML file where the user asked for it, otherwise in the working directory or the host's output folder (`/mnt/user-data/outputs/` in claude.ai).

The template includes everything else: editorial styling (Fraunces + DM Sans, warm cream background, terracotta accent), the welcome → quiz → results flow, normalized weighted-Euclidean matching, viable-only filter, reason extraction, plain-text cheat sheet download with party labels. It also checks its own setup: an undeclared axis, a `directQuestion` that matches no question, or a race pointing at a missing slate is listed on the welcome screen and in the browser console.

### Step 7: Test and Present

Run the finished file through the simulator:

```bash
node scripts/simulate.js path/to/quiz.html [answers.json]
```

It prints the setup check, then the cheat sheet of several synthetic voters: all YES, all NO, all skipped, and one at each pole of each axis. `answers.json`, if given, adds a voter of your own: `{ "Question text.": "yes" | "no" | "skip" }`. It exits with an error when the setup check fails, when the all-skipped voter still gets recommendations, or when the all-YES and all-NO voters get the same sheet.

Write at least one coherent voter per side of the ballot's main divide as an `answers.json` and confirm:
- Each voter's sheet names the viable candidates you would expect for that voter
- Measure recommendations match the direct-mapped question's answer
- No candidate marked `viable: false` is recommended
- Vote-for-N races recommend N names; ranked races give an order

Without Node, open the file in a browser: the welcome screen lists any setup errors, and the quiz can be answered by hand.

Present the file with a brief summary: location, election, question count, races covered.

## Critical Design Principles

These all came from iteration. Don't compromise on them.

### 1. Policy questions only, no general orientation

Forbidden patterns:
- "How would you describe yourself politically?" (identity)
- "What's your top concern this election?" (salience)
- "Do you prefer more services or lower taxes?" (broad disposition)
- "Is climate change real?" (general agreement, not action)

Required pattern: each question asks about a specific, contested government action.

The reason: identity calibration contaminates the test. It lets the quiz match candidates based on what someone *says they are* rather than what they actually want done.

### 2. Direct-answer-first for ballot measures

When a quiz question maps directly to a ballot item (e.g., "The light rail line should be extended to the airport." ↔ Measure C), the user's direct answer wins. Aggregate scoring is only a fallback for skipped questions.

This is a methodological fix to a real bug: aggregating across mixed signals can produce a recommendation that contradicts what the user explicitly said about that very policy.

### 3. Viable candidates only

Filter to viable candidates by default. Candidates with no realistic path under this election's rules (in a US top-two or plurality race, usually the minor-party filings) and dropped-out candidates are excluded from matching. Each race card lists them as on the ballot but not matched, and the on-screen disclaimer notes the filter. Users can still vote however they want — the recommendation is just for viable candidates.

### 4. Normalized scoring

User scores get smaller in magnitude as you cut questions. Both sides need to be on a comparable scale before computing distance, otherwise the matching biases toward moderate candidates. The template handles this automatically — don't disable it.

### 5. Reasons extracted from actual answers

For each top match, surface the user's actual quiz answers that aligned best with that candidate. Format: `[YES] Westmark should close its coal-fired power plants by 2032.` No abstract rationales like "matches your environmental views."

### 6. Simple cheat sheet for download

The downloaded text is a clean list (from the worked example):
```
State of Westmark:
Governor: Marguerite Okonkwo-Hale (Democratic)
State Representative, 14th District: Ingrid Solheim (Democratic)

Tessaly County:
County Sheriff: Rafael Quintero
County Assessor: Miriam Ostrander (uncontested)
...

City of Harrowmere:
Mayor (ranked choice): 1. Callum Drozd  2. Henrietta Vance  3. Bertrand Loomis
City Council, Ward 3 (vote for up to 2): Oskar Petrakis; Nadia Whitcombe

Ballot Measures:
Measure C — Light Rail Extension Sales Tax: YES
Question 2 — Repeal of the Restaurant Meals Tax: NO
```

Party shown for partisan races (matches what's on the actual ballot). Omitted for nonpartisan races.

### 7. Editorial styling

The template uses Fraunces serif headlines + DM Sans body, warm cream background, terracotta accent. The aesthetic signals "trustworthy civic tool" rather than "AI generated." Don't redesign it — the visual identity is part of the credibility.

## Failure Modes

**Adding orientation questions back in.** Tempting to add "How progressive are you?" because it gives a strong signal. But it contaminates the test. Don't.

**Too many redundant questions on one axis.** If five questions all just measure "are you progressive?", four of them are noise. Aim for diverse policy areas.

**Recommending non-viable candidates.** Don't push a candidate with no realistic path in a major race. Mark them `viable: false`.

**Ignoring direct-mapping for measures.** If the ballot has a measure that's basically the same yes/no question as one in the quiz, link them via the measure's `directQuestion`. Don't just aggregate.

**Skipping the local research.** Generic templates don't work. Each ballot is different. Search the web for the actual local races, candidates, and measures.

**Including non-viable candidates in the slate without marking them.** The viable filter only kicks in when `viable: false` is explicitly set. Default is viable=true, so unmarked fringe candidates will get recommended.

**Reusing the example's axes.** The six axes in the template belong to its invented example ballot. Derive this ballot's axes in Step 3 and declare them in `AXES`.

**Calling a race uncontested because one candidate is viable.** Uncontested means one candidate filed. Otherwise the race stays in CANDIDATES and the card names the others.

**Letting the quiz get too long.** Each question past ~25 lowers completion. Be ruthless about cuts.

## Reference Files

- `references/question-design.md` — Detailed guidance on policy-question writing, axis design, question-pairing for opposing signals
- `references/candidate-scoring.md` — Scoring rubric, viability rules, how to research candidate positions
- `assets/quiz-template.html` — The HTML/JS template to customize. Read this in full before starting Step 6.
- `scripts/simulate.js` — Runs a finished quiz under Node: setup check plus synthetic voters (Step 7).
