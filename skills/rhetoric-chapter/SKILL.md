---
name: rhetoric-chapter
description: Generate PDF chapters about rhetorical devices styled after the Prestwick House handbook (Rhetorical Devices - A Handbook and Activities for Student Writers). Use when asked to create a chapter, handbook entry, or educational PDF about a rhetorical device including definition, examples, and exercises.
---

# New Rhetoric Chapter Generator

Generate professional PDF chapters about rhetorical devices in the style of the Prestwick House handbook.

## Chapter Structure

Each chapter follows this format:

1. **Header**: "Device #N" with device name (right-aligned)
2. **Tagline**: A witty one-liner demonstrating the device itself
3. **Definition & Explanation**: 3-5 paragraphs covering:
   - What the device is
   - How and when to use it effectively
   - Common pitfalls or misuse
4. **Examples**: 3 labeled examples showing proper usage
5. **Exercises**: 2 exercises (fill-in and analysis)

## PDF Generation

Use reportlab with these style specifications:

```python
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_RIGHT, TA_CENTER, TA_JUSTIFY

# Page setup
margins = 0.75 * inch

# Styles
device_header = ParagraphStyle(
    'DeviceHeader', fontSize=12, alignment=TA_RIGHT,
    spaceAfter=6, fontName='Helvetica-Bold'
)
device_name = ParagraphStyle(
    'DeviceName', fontSize=18, alignment=TA_RIGHT,
    spaceAfter=12, fontName='Helvetica-Bold'
)
tagline = ParagraphStyle(
    'Tagline', fontSize=11, alignment=TA_CENTER,
    fontStyle='italic', spaceAfter=18, spaceBefore=12,
    fontName='Helvetica-Oblique'
)
body = ParagraphStyle(
    'Body', fontSize=11, alignment=TA_JUSTIFY,
    spaceAfter=12, leading=14, firstLineIndent=24,
    fontName='Times-Roman'
)
example_label = ParagraphStyle(
    'ExampleLabel', fontSize=11, fontName='Helvetica-Bold',
    spaceBefore=12, spaceAfter=6
)
example_text = ParagraphStyle(
    'ExampleText', fontSize=11, leftIndent=36, rightIndent=36,
    fontName='Times-Italic', spaceAfter=12
)
exercise_header = ParagraphStyle(
    'ExerciseHeader', fontSize=12, fontName='Helvetica-Bold',
    spaceBefore=18, spaceAfter=6
)
```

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

See `references/chapter_template.md` for the complete content template.
