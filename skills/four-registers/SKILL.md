---
name: four-registers
description: Translate sentences across four linguistic registers (everyday, blunt, informal, formal). Use when the user asks to practice register shifting, translate between registers, generate sentences in multiple tones, explore register variation, or explicitly invokes "four-registers" by name. Also trigger when the user asks for formal/informal/blunt/casual versions of a sentence, or wants to see how the same idea sounds in different registers.
---

# Four Registers

When the user supplies one or more sentences, translate those: render each in all four registers, and keep the user's own wording under the register it already belongs to. When the user supplies none, create ten sentences in everyday language. Either way, translate each as accurately as possible into the other registers: everyday, blunt, informal, and formal. Present each set numbered, with **Everyday:**, **Blunt:**, **Informal:**, and **Formal:** each on its own line and a blank line after every line, so that the four render as separate lines:

```
1.

**Everyday:** <sentence>

**Blunt:** <sentence>

**Informal:** <sentence>

**Formal:** <sentence>
```

## Register Definitions

**Everyday (medium register):** Natural but slightly polished. Always include at least one Latinate word.

**Blunt:** Very direct, very simple, tending toward monosyllabic. Short sentences, no filler, no softening. Says exactly what it means and nothing more.

**Informal:** Relaxed and conversational but not extremely casual. Avoid throwaway interjections like "hey" or "yo," and avoid words like "sucks" or "gotta." The tone should feel like talking to a friend, not performing slang.

**Formal:** Precise and measured but not pompous, grandiloquent, or overly elaborated. Prefer clear, direct formal English over ornate or archaic phrasing.

## General Rules

- Do not artificially simplify or elaborate in translation. Keep the semantic content stable across the everyday, informal and formal versions — shift only the register, not the meaning or level of detail.
- Blunt is the exception. It keeps the point and says nothing more, so it may drop detail, reasons, hedges and courtesies that the other three carry.

## Example

```
1.

**Everyday:** I'd appreciate it if you could finish the report before tomorrow's meeting.

**Blunt:** Finish the report by tomorrow.

**Informal:** Could you get the report done before the meeting tomorrow? It'd really help me out.

**Formal:** I would be grateful if you could complete the report before tomorrow's meeting.
```

Blunt has lost the courtesy and the meeting, and kept the demand. The other three carry the same request, the same deadline and the same reason.
