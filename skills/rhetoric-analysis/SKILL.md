---
name: rhetoric-analysis
description: Analyze the rhetoric of a passage by marking up text with interstitial **[bold bracket]** annotations identifying classical and modern rhetorical devices, followed by a glossary with definitions and pronunciation guides for non-English terms. Use when asked to analyze rhetoric, identify rhetorical devices, mark up rhetorical figures, analyze prose style, or perform syntactic analysis following Virginia Tufte's methodology. Also use when user pastes a passage and asks for rhetorical markup, or requests a public domain passage for analysis.
---

# Rhetorical Analysis

Analyze passages by inserting **[bold bracket]** annotations identifying rhetorical devices inline with the text, followed by a glossary of all terms used.

## Workflow

1. If user requests a passage by name, search for it (assume public domain)
2. Read the full passage to grasp its rhetorical strategy
3. Mark up the text with inline annotations
4. Append the glossary with all devices identified

For definitions, pronunciations and examples of the classical figures and sentence types, consult `references/devices.md`. It does not cover every term in the lists below (analogy, onomatopoeia, the voice, tense and aspect terms, and the syntactic effects are defined only here).

## Inline Markup Format

Insert device identifications immediately after the word, phrase, or clause exhibiting the device:

> To be, or not to be **[antithesis]**—that is the question **[hypophora: question posed and answered by speaker]**

For devices spanning multiple words, place the annotation at the end of the construction:

> It was the best of times, it was the worst of times **[anaphora: "it was"; antithesis: "best/worst"]**

When multiple devices overlap, combine them in a single bracket or use sequential brackets as clarity demands.

## Device Categories

### Classical Figures (Schemes and Tropes)

**Repetition patterns:**
- anaphora (repetition at start)
- epistrophe (repetition at end)
- symploce (anaphora + epistrophe combined)
- anadiplosis (end of one clause begins next)
- epanalepsis (beginning repeated at end)
- polyptoton (same root, different forms)

**Structural patterns:**
- chiasmus (ABBA structure)
- antimetabole (chiasmus that repeats the same words in reverse order)
- antithesis (contrasting ideas in parallel)
- isocolon (parallel clauses of equal length)
- tricolon (three parallel elements)
- climax/auxesis (ascending order of importance)
- anticlimax/bathos (descending, often for irony)

**Comparison & substitution:**
- metaphor, simile, analogy
- metonymy (substitution by association)
- synecdoche (part for whole or reverse)
- personification/prosopopoeia
- apostrophe (address to absent person/thing)

**Amplification & diminution:**
- hyperbole (exaggeration)
- litotes (understatement via negation)
- meiosis (understatement)
- pleonasm (redundancy for emphasis)

**Omission & compression:**
- ellipsis (omission of expected words)
- zeugma (one word governing unlike elements)
- syllepsis (zeugma with semantic shift)
- asyndeton (omission of conjunctions)
- polysyndeton (excess of conjunctions)
- brachylogia (extreme compression)

**Sound devices:**
- alliteration, assonance, consonance
- onomatopoeia
- homoioteleuton (similar endings)

**Argument & address:**
- rhetorical question/erotema
- hypophora (question posed and answered)
- aporia (feigned doubt)
- praeteritio/paralipsis (mentioning by claiming not to)
- enthymeme (implied premise)

### Syntax as Style (Tufte Methodology)

**Sentence architecture:**
- periodic sentence (main clause delayed to end)
- cumulative/loose sentence (main clause first, modifiers follow)
- balanced sentence (parallel independent clauses)
- freight-train sentence (coordinate clauses linked by conjunctions)

**Modification strategies:**
- left-branching (modifiers before head)
- right-branching (modifiers after head)
- mid-branching/embedding (modifiers interrupt)
- absolute phrase (noun + participle, grammatically independent)
- appositive (noun phrase renaming another)
- participial phrase (verb-derived modifier)

**Voice, tense, aspect:**
- passive voice (agent backgrounded)
- progressive aspect (ongoing action)
- perfect aspect (completed with present relevance)
- historical present (present tense for past events)

**Coordination & subordination:**
- parataxis (coordinate, minimal hierarchy)
- hypotaxis (subordinate, hierarchical)
- syndetic (with conjunction)
- asyndetic (without conjunction)

**Syntactic effects:**
- inversion (non-standard word order)
- fronting (moving element to sentence start)
- cleft sentence ("it was X that...")
- extraposition (moving element to end)
- compression (dense packing of information)
- expansion (elaborative extension)

## Glossary Format

After the marked passage, include:

```
## Glossary

**device-name** (pronunciation if non-English): Definition. Example if helpful.
```

Sort alphabetically, and include every device named in the markup. Include pronunciation for Greek and Latin terms using IPA or phonetic respelling; words long naturalised in English (climax, metaphor) need none.

## Example

**Input:** Analyze the rhetoric of this passage from Churchill:

"We shall fight on the beaches, we shall fight on the landing grounds, we shall fight in the fields and in the streets, we shall fight in the hills; we shall never surrender."

**Output:**

```markdown
We shall fight on the beaches, we shall fight on the landing grounds, we shall fight in the fields and in the streets, we shall fight in the hills **[anaphora: "we shall fight" opens four successive clauses; asyndeton: the clauses stand side by side with no conjunction between them; isocolon: clauses of similar length and build]**; we shall never surrender **[climax: the series resolves in its shortest and strongest clause]**. **[Sentence architecture: parataxis; coordinate clauses in series build momentum]**

## Glossary

**anaphora** (uh-NAF-er-uh, Greek ἀναφορά): Repetition of a word or phrase at the beginning of successive clauses.

**asyndeton** (uh-SIN-deh-ton, Greek ἀσύνδετον): Omission of conjunctions between clauses or phrases.

**climax** (Greek κλῖμαξ, "ladder"): Arrangement of words, phrases, or clauses in order of increasing importance.

**isocolon** (eye-SOH-koh-lon, Greek ἰσόκωλον): Parallel structure with clauses of approximately equal length.

**parataxis** (PAIR-uh-TAK-sis, Greek παράταξις): Coordination of clauses without subordination, creating a sense of equality among ideas.
```
