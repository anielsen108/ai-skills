# claude-skills

Ari Nielsen's Claude skills, packaged as a plugin marketplace with a single plugin, `ari`. Every skill is invoked as `/ari:<skill>`.

## Install

```
/plugin install ari --marketplace anielsen108/claude-skills
```

Or in two steps:

```
/plugin marketplace add anielsen108/claude-skills
/plugin install ari@anielsen108
```

## Skills

| Command | What it does |
| --- | --- |
| `/ari:animatic-voice` | Make an animatic-style explainer video with synthetic voiceover from a paper, essay or concept |
| `/ari:alignment-briefing` | alignment-briefing diagnoses how a passage participates in competitive sensemaking |
| `/ari:code-explainer` | Build a self-contained interactive HTML explainer ("field guide") for .NET source files |
| `/ari:diagram-playground` | Interview the user to identify diagram elements, topology, geometric constraints, and allowed degrees of freedom; then generate a constrained… |
| `/ari:engagement-guide` | Create an Engagement Guide for a source document |
| `/ari:essay-explainer` | Build a self-contained interactive HTML explainer ("argument field guide") for an essay or other argumentative prose |
| `/ari:four-registers` | Translate sentences across four linguistic registers (everyday, blunt, informal, formal) |
| `/ari:oxford-review` | Review writing in the voice of a 1950s Oxford professor of literature and linguistics, marking up text with interstitial comments in **[bold… |
| `/ari:performance-markup` | Mark up monologues, poems, and speeches for performance study with IPA transcription, energy direction, and prosody notation |
| `/ari:rhetoric-analysis` | Analyze the rhetoric of a passage by marking up text with interstitial **[bold bracket]** annotations identifying classical and modern rhetorical… |
| `/ari:rhetoric-chapter` | Generate PDF chapters about rhetorical devices styled after the Prestwick House handbook (Rhetorical Devices - A Handbook and Activities for… |
| `/ari:rhetoric-tutor` | Interactive rhetoric tutor that teaches rhetorical devices through writing practice |
| `/ari:stage-mapping` | Annotate personal narratives, interview transcripts, or written reflections with markers from adult developmental frameworks (Kegan, Cook-Greuter,… |
| `/ari:untangle-concept` | Decompose a tangled concept into its overlapping senses and the dimensions that distinguish them |
| `/ari:voice-practice` | Generate tailored voice practice routines from a desired voice quality description |
| `/ari:voter-quiz` | Build a personalized, shareable interactive voter quiz for any specific election and location |

## Layout

```
.claude-plugin/marketplace.json   marketplace "anielsen108", listing one plugin
.claude-plugin/plugin.json        plugin "ari" (the namespace in /ari:<skill>)
skills/<skill>/SKILL.md           one folder per skill; folder name = skill name
```

To add a skill, create `skills/<name>/SKILL.md` with `name: <name>` and a `description` in its frontmatter, then bump `version` in `.claude-plugin/plugin.json`.

## Former names

This repository absorbs `anielsen108/claude-skills-public` and the skills that previously lived only as claude.ai uploads.

| Now | Was |
| --- | --- |
| `oxford-review` | oxford-literary-review, explore-writing-reviewer, explore-writing-rhetoric/skill.md |
| `rhetoric-analysis` | rhetorical-analysis |
| `performance-markup` | performance-mark-up |
| `voice-practice` | voice-practice-builder |
| `diagram-playground` | diagram-playground-skill (constrained-diagram-playground) |
| `stage-mapping` | developmental-stage-mapping |
| `four-registers` | four-register-translation |
| `code-explainer` | interactive-code-explainer |
| `essay-explainer` | interactive-essay-explainer |
| `rhetoric-chapter` | new-rhetoric-chapter |
