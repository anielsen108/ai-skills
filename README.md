# ai-skills

Ari Nielsen's agent skills in the open `SKILL.md` format, packaged once and installable in Claude Code, OpenAI Codex, Gemini CLI, Google Antigravity and Grok Build. The marketplace is `ai-skills`. It holds two plugins: `ari`, the finished skills, and `ari-experimental`, skills that are unfinished and may change or move.

## Install

**Claude Code** (skills are invoked as `/ari:<skill>`)

```
/plugin marketplace add anielsen108/ai-skills
/plugin install ari@ai-skills
/plugin install ari-experimental@ai-skills
```

The experimental plugin's skills are invoked as `/ari-experimental:<skill>`.

**OpenAI Codex**

```
codex plugin marketplace add anielsen108/ai-skills
codex plugin add ari@ai-skills
codex plugin add ari-experimental@ai-skills
```

**Gemini CLI**

```
gemini extensions install https://github.com/anielsen108/ai-skills
```

That installs the `ari` skills as the extension `ai-skills`. Gemini CLI installs an extension from the root of a repository or from a local folder, so the experimental extension needs a clone:

```
git clone https://github.com/anielsen108/ai-skills
gemini extensions install ./ai-skills/plugins/ari-experimental
```

**Google Antigravity**

Clone the repository and register `ari` and/or `ari-experimental` in `~/.gemini/config/plugins.json` so Antigravity reads directly from your checkout (or install a copy with `agy plugin install`):

```json
{
  "entries": [
    {
      "path": "/path/to/parent-of-ai-skills",
      "include_only": ["ai-skills"]
    },
    {
      "path": "/path/to/parent-of-ai-skills/ai-skills/plugins",
      "include_only": ["ari-experimental"]
    }
  ]
}
```

Use forward slashes in paths on Windows (for example `"C:/repos"`), or `~/` for paths under your home directory.

**Grok Build**

Grok Build reads this repository's `.grok-plugin/marketplace.json`, and also reads Claude Code plugins directly. Add the repository as a marketplace from `/plugin`, then install `ari`, `ari-experimental` or both.

Outside Claude Code the `/ari:` and `/ari-experimental:` prefixes do not apply: each agent activates a skill by its bare name or by matching its description. Where a skill names one host's tool (for example `AskUserQuestion`), it also says what to do on a host that lacks it.

## Skills

| Skill | What it does |
| --- | --- |
| `animatic-voice` | Make an animatic-style explainer video with synthetic voiceover from a paper, essay or concept |
| `deep-critique` | Full critique of a written piece in a file: style, structure and argument, with comments written into the file |
| `developmental-analysis` | Annotate personal narratives, interview transcripts, or written reflections with markers from adult developmental frameworks (Kegan, Cook-Greuter,… |
| `performance-markup` | Mark up monologues, poems, and speeches for performance study with IPA transcription, energy direction, and prosody notation |
| `quick-critique` | Quick sentence-level critique of pasted writing, returned inline with bracketed comments |
| `rhetoric-analysis` | Analyze the rhetoric of a passage by marking up text with interstitial **[bold bracket]** annotations identifying classical and modern rhetorical… |
| `untangle-concept` | Decompose a tangled concept into its overlapping senses and the dimensions that distinguish them |
| `voter-quiz` | Build a personalized, shareable interactive voter quiz for any specific election and location |

## Experimental skills

These are in the plugin `ari-experimental`, under `plugins/ari-experimental/`. Install it only if you want unfinished work.

| Skill | What it does | Why it is here |
| --- | --- | --- |
| `alignment-briefing` | alignment-briefing diagnoses how a passage participates in competitive sensemaking | It has no full worked example yet |
| `site-ideas` | Inspect the current site or project and generate five grounded, actionable ideas across eleven categories (Fixes, Simplification & Subtraction, Quality-of-Life, Design, Editorial & Copy, Technical, Reach & Discovery, Authoring, Additional Content, New Features, and Wildcard) | Early version; still being tested and refined |

## Layout

```
skills/<skill>/SKILL.md             one folder per skill; folder name = skill name
.antigravity-plugin/plugin.json     plugin "ari" for Google Antigravity
.claude-plugin/plugin.json          plugin "ari" for Claude Code (also read by Grok Build)
.claude-plugin/marketplace.json     Claude Code marketplace
.codex-plugin/plugin.json           plugin "ari" for Codex
.agents/plugins/marketplace.json    Codex marketplace
.grok-plugin/marketplace.json       Grok Build marketplace
gemini-extension.json               Gemini CLI extension

plugins/ari-experimental/           plugin "ari-experimental", laid out the same way:
  skills/<skill>/SKILL.md
  .antigravity-plugin/plugin.json
  .claude-plugin/plugin.json
  .codex-plugin/plugin.json
  gemini-extension.json
```

The three marketplace files at the root list both plugins. `ari` is the repository root; `ari-experimental` is its own folder, so neither plugin loads the other's skills.

To add a skill, create `skills/<name>/SKILL.md` with `name: <name>` and a `description` in its frontmatter, then bump `version` in `.antigravity-plugin/plugin.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` and `gemini-extension.json`. An experimental skill goes in `plugins/ari-experimental/skills/<name>/` instead, with the same four files bumped under `plugins/ari-experimental/`. To graduate a skill, `git mv` its folder to `skills/` and bump both plugins.

## Former names

This repository was `anielsen108/claude-skills`. It absorbs `anielsen108/claude-skills-public` and the skills that previously lived only as claude.ai uploads.

| Now | Was |
| --- | --- |
| `deep-critique` | oxford-review, explore-writing-reviewer, explore-writing-rhetoric/skill.md |
| `quick-critique` | oxford-literary-review |
| `rhetoric-analysis` | rhetorical-analysis |
| `performance-markup` | performance-mark-up |
| `developmental-analysis` | stage-mapping, developmental-stage-mapping |

## Moved

`alignment-briefing` moved from `ari` to `ari-experimental` in version 1.3.0. It is now `/ari-experimental:alignment-briefing` in Claude Code.

## Removed

`four-registers`, `rhetoric-chapter` and `rhetoric-tutor` left the plugin in version 1.4.0. Their last versions are in the git history at commit `8280857` (version 1.3.0).

`code-explainer`, `diagram-playground`, `engagement-guide`, `essay-explainer` and `voice-practice` left the plugin in version 1.3.0. Their last versions are in the git history at commit `37b1e2c` (version 1.2.0).
