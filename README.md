# ai-skills

Ari Nielsen's agent skills in the open `SKILL.md` format, packaged once and installable in Claude Code, OpenAI Codex, Gemini CLI and Grok Build. The marketplace is `ai-skills`; the plugin is `ari`.

## Install

**Claude Code** (skills are invoked as `/ari:<skill>`)

```
/plugin marketplace add anielsen108/ai-skills
/plugin install ari@ai-skills
```

**OpenAI Codex**

```
codex plugin marketplace add anielsen108/ai-skills
codex plugin add ari@ai-skills
```

**Gemini CLI**

```
gemini extensions install https://github.com/anielsen108/ai-skills
```

**Grok Build**

Grok Build reads this repository's `.grok-plugin/marketplace.json`, and also reads Claude Code plugins directly. Add the repository as a marketplace from `/plugin`, then install `ari`.

Outside Claude Code the `/ari:` prefix does not apply: each agent activates a skill by its bare name or by matching its description. A few skills mention Claude Code tools by name (for example `AskUserQuestion`); other agents substitute their own equivalents.

## Skills

| Skill | What it does |
| --- | --- |
| `animatic-voice` | Make an animatic-style explainer video with synthetic voiceover from a paper, essay or concept |
| `alignment-briefing` | alignment-briefing diagnoses how a passage participates in competitive sensemaking |
| `code-explainer` | Build a self-contained interactive HTML explainer ("field guide") for .NET source files |
| `deep-critique` | Full critique of a written piece in a file: style, structure and argument, with comments written into the file |
| `diagram-playground` | Interview the user to identify diagram elements, topology, geometric constraints, and allowed degrees of freedom; then generate a constrained… |
| `engagement-guide` | Create an Engagement Guide for a source document |
| `essay-explainer` | Build a self-contained interactive HTML explainer ("argument field guide") for an essay or other argumentative prose |
| `four-registers` | Translate sentences across four linguistic registers (everyday, blunt, informal, formal) |
| `performance-markup` | Mark up monologues, poems, and speeches for performance study with IPA transcription, energy direction, and prosody notation |
| `quick-critique` | Quick sentence-level critique of pasted writing, returned inline with bracketed comments |
| `rhetoric-analysis` | Analyze the rhetoric of a passage by marking up text with interstitial **[bold bracket]** annotations identifying classical and modern rhetorical… |
| `rhetoric-chapter` | Generate PDF chapters about rhetorical devices styled after the Prestwick House handbook (Rhetorical Devices - A Handbook and Activities for… |
| `rhetoric-tutor` | Interactive rhetoric tutor that teaches rhetorical devices through writing practice |
| `stage-mapping` | Annotate personal narratives, interview transcripts, or written reflections with markers from adult developmental frameworks (Kegan, Cook-Greuter,… |
| `untangle-concept` | Decompose a tangled concept into its overlapping senses and the dimensions that distinguish them |
| `voice-practice` | Generate tailored voice practice routines from a desired voice quality description |
| `voter-quiz` | Build a personalized, shareable interactive voter quiz for any specific election and location |

## Layout

```
skills/<skill>/SKILL.md             one folder per skill; folder name = skill name
.claude-plugin/plugin.json          plugin "ari" for Claude Code (also read by Grok Build)
.claude-plugin/marketplace.json     Claude Code marketplace
.codex-plugin/plugin.json           plugin "ari" for Codex
.agents/plugins/marketplace.json    Codex marketplace
.grok-plugin/marketplace.json       Grok Build marketplace
gemini-extension.json               Gemini CLI extension
```

To add a skill, create `skills/<name>/SKILL.md` with `name: <name>` and a `description` in its frontmatter, then bump `version` in `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` and `gemini-extension.json`.

## Former names

This repository was `anielsen108/claude-skills`. It absorbs `anielsen108/claude-skills-public` and the skills that previously lived only as claude.ai uploads.

| Now | Was |
| --- | --- |
| `deep-critique` | oxford-review, explore-writing-reviewer, explore-writing-rhetoric/skill.md |
| `quick-critique` | oxford-literary-review |
| `rhetoric-analysis` | rhetorical-analysis |
| `performance-markup` | performance-mark-up |
| `voice-practice` | voice-practice-builder |
| `diagram-playground` | diagram-playground-skill (constrained-diagram-playground) |
| `stage-mapping` | developmental-stage-mapping |
| `four-registers` | four-register-translation |
| `code-explainer` | interactive-code-explainer |
| `essay-explainer` | interactive-essay-explainer |
| `rhetoric-chapter` | new-rhetoric-chapter |
