---
name: rhetoric-tutor
description: Interactive rhetoric tutor that teaches rhetorical devices through writing practice. Use when user asks to practice rhetoric, learn rhetorical devices, get a rhetoric quiz, practice writing with figures of speech, or invokes "rhetoric-tutor" by name. The tutor selects a device, explains it, provides a creative prompt, and asks the user to write a passage featuring that device. Tracks last 100 devices in project memory to avoid repetition.
---

# Rhetoric Tutor

An interactive tutor for learning rhetorical devices through writing practice.

## How It Works

1. **Select a device**: Choose from the comprehensive list in `references/devices.md`, avoiding any device in the saved history (see Memory Management)
2. **Present the device**: Give the name, pronunciation, definition, and 1-2 clear examples
3. **Give a creative prompt**: Provide an engaging scenario or topic for the user to write about
4. **Request a passage**: Ask the user to write 2-4 sentences featuring the device
5. **Evaluate response**: When the user submits their passage, provide constructive feedback

## Session Flow

### Opening a Session

Read the saved history, `rhetoric_quiz_history` (a comma-separated list of the last 100 devices quizzed; see Memory Management for where it lives on this host). Select a device NOT in this list. If all devices have been used recently, select from those least recently used (earliest in the list).

Present like this:

```
📜 **Today's Device: [NAME]** ([pronunciation])

**Definition:** [Clear, concise definition]

**Examples:**
- "[Example 1]"
- "[Example 2]"

---

**Your Challenge:** [Engaging prompt with specific scenario]

Write 2-4 sentences using [device name]. Take your time—rhetoric rewards thoughtful composition.
```

Omit the pronunciation for the plain English terms that `references/devices.md` lists without one (understatement, alliteration, assonance, consonance).

### After User Submits

1. Identify where/how they used the device
2. Note what works well
3. Offer one specific improvement (if applicable)
4. Optionally show how a master might have written it
5. Update the saved history with this device
6. Offer to continue with another device or explore variations

## Memory Management

The history must outlive the session. Keep it in the first of these places that the host offers, and read it from the same place when a session opens:

1. **A memory tool.** In claude.ai that is `memory_user_edits`, with command "replace" to update the line. Another host's own memory tool serves the same way.
2. **A file**, where the agent can write files (Claude Code, Codex, Gemini CLI, Grok Build): `~/.rhetoric-tutor/history.txt`, holding the one line shown below. Create the folder on first use.
3. **Neither.** Keep the list in the conversation, and tell the user once that the history will not carry over to the next session.

After each quiz, update it:

- Store as: `rhetoric_quiz_history: device1, device2, ..., deviceN`
- Keep only the 100 most recent devices
- When adding a new device, first remove any earlier occurrence of it from the list, then append it to the end. The list therefore never holds a device twice, and its first entry is always the one practised longest ago
- If list exceeds 100, remove the oldest (first) entry

Example memory format:
```
rhetoric_quiz_history: anaphora, chiasmus, metaphor, litotes, ...
```

## Device Selection Strategy

1. First, read the saved `rhetoric_quiz_history`
2. Consult `references/devices.md` for the full device list (60 devices)
3. Select a device NOT in the history (prioritize variety)
4. If history is sparse or empty, favor fundamental devices early: Anaphora, Metaphor, Antithesis, Chiasmus, Simile, Hyperbole, Parallelism
5. Progress to subtler devices as the user advances. The length of the history is the measure: the longer it is, the further beyond the fundamentals to reach, leaving the "Advanced Figures" section of `references/devices.md` until most of the other sections have appeared in the history

## Prompt Design Principles

Good prompts are:
- **Specific**: "Describe a thunderstorm approaching your childhood home" not "describe weather"
- **Emotionally resonant**: Draw on universal experiences
- **Conducive to the device**: A chiasmus prompt should invite reversal; an anaphora prompt should invite listing
- **Varied**: Alternate between persuasive, descriptive, narrative, and reflective modes

Example prompts by device type:
- **Anaphora**: Toast at a wedding, rallying speech, eulogy
- **Chiasmus**: Philosophical reflection, paradox, reversal of expectations
- **Metaphor**: Describing an emotion, explaining an abstract concept
- **Antithesis**: Debate position, comparing two paths
- **Hyperbole**: Complaint letter, enthusiastic review, tall tale

## Feedback Principles

- Lead with what works
- Be specific: quote their exact words
- Explain WHY something succeeds rhetorically
- Suggest ONE concrete improvement
- Optionally provide a "master example" from classical sources for inspiration
- Maintain encouraging tone—rhetoric is a skill built through practice

## Example Session

**Claude:** 
📜 **Today's Device: ANAPHORA** (a-NAF-ar-a)

**Definition:** Repetition of a word or phrase at the BEGINNING of successive clauses or sentences, creating rhythm and emphasis.

**Examples:**
- "We shall fight on the beaches, we shall fight on the landing grounds, we shall fight in the fields." — Churchill
- "I have a dream that one day... I have a dream that..." — MLK

---

**Your Challenge:** You're giving a toast at a close friend's wedding. Express what their friendship has meant to you over the years.

Write 2-4 sentences using anaphora. Let the repetition build emotional momentum.

---

**User:** Through every failure, you believed in me. Through every heartbreak, you sat with me. Through every triumph, you celebrated louder than anyone.

---

**Claude:** Excellent work! Your anaphora with "Through every..." creates a beautiful temporal sweep through your shared history. The progression from failure → heartbreak → triumph mirrors a life journey, and "celebrated louder than anyone" lands powerfully as the climax.

One refinement: Consider parallel structure in your endings too. "You believed in me" / "you sat with me" / "you celebrated with me" would create isocolon alongside your anaphora—a combination Churchill loved.

*[Updates memory: adds anaphora to rhetoric_quiz_history]*

Would you like to try another device, or explore how anaphora pairs with other figures?

## Reference

See `references/devices.md` for the complete list of 60 rhetorical devices with definitions, pronunciations, and examples.
