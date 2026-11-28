---
name: rhetoric-chapter
description: Generate PDF chapters about rhetorical devices styled after the Prestwick House handbook (Rhetorical Devices - A Handbook and Activities for Student Writers). Use when asked to create a chapter, handbook entry, or educational PDF about a rhetorical device including definition, examples, and exercises.
---

# Rhetoric Chapter Generator

Generate professional PDF chapters about rhetorical devices in the style of the Prestwick House handbook.

## Chapter Structure

Each chapter follows this format:

1. **Header**: "Device #N" (when the user gives a number) with device name (right-aligned)
2. **Tagline**: A witty one-liner demonstrating the device itself
3. **Definition & Explanation**: 3-5 paragraphs covering:
   - What the device is
   - How and when to use it effectively
   - Common pitfalls or misuse
4. **Examples**: 3 labeled examples showing proper usage
5. **Exercises**: 2 exercises (fill-in and analysis)

## Workflow

1. Read `references/chapter_template.md` for the content template.
2. Draft the chapter as a JSON file in the schema documented at the top of `scripts/generate_chapter.py`.
3. Build the PDF with the bundled script, naming the file after the device. The script needs Python with reportlab (`pip install reportlab` if `import reportlab` fails):

   ```bash
   python scripts/generate_chapter.py aposiopesis.pdf < content.json
   ```

4. Open the PDF and check it against the text rules below before delivering it.

The script is the single source of layout and type styles. Do not write new PDF code for a chapter.

### Device number

Use the number the user gives. If the user gives none, leave `device_number` out of the JSON; the script then prints the device name without a "Device #N" line. Do not invent a number.

### Text rules for the JSON

The script passes each string to reportlab as paragraph markup, so:

- Use `<b>…</b>` and `<i>…</i>` for bold and italics. Markdown asterisks print as literal asterisks.
- Close every tag, and write a literal `&` as `&amp;` and a literal `<` as `&lt;`. An unclosed tag stops the build with a parse error.
- Give example `text` without surrounding quotation marks. The script adds them.
- Keep to letters the built-in fonts carry: plain Latin letters, common accents such as é, curly quotes and dashes. Macrons, IPA symbols and Greek letters print as black boxes, so transliterate them.
- Write `pronunciation` as a plain respelling with the stressed syllable in capitals, for example "ap oh sigh oh PEE sis".

## Content Guidelines

### Tagline
- Must itself be an example of the device
- Should be clever but accessible
- Keep under 15 words

### Explanation
- Define the device clearly in the first paragraph
- Explain its rhetorical purpose and effect
- Describe when to use it (persuasion, emphasis, clarity, etc.)
- Warn about overuse or misuse
- Connect to related devices where appropriate

### Examples
- Draw from literature, speeches, or everyday language
- Include attribution when possible
- Vary the contexts (political, literary, conversational)

### Exercises
- **Exercise 1**: 5-7 fill-in-the-blank or short creation tasks
- **Exercise 2**: Longer analysis of a passage using the device

## Template Reference

See `references/chapter_template.md` for the complete content template and `scripts/generate_chapter.py` for the JSON schema.
