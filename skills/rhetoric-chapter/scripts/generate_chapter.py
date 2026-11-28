#!/usr/bin/env python3
"""
Generate a PDF chapter for a rhetorical device in the style of
"Rhetorical Devices: A Handbook and Activities for Student Writers"

Usage:
    python generate_chapter.py output.pdf

The script reads chapter content from stdin as JSON with this structure:
{
    "device_number": 34,  // optional; omit when the user gives no number
    "device_name": "Aposiopesis",
    "pronunciation": "ap oh sigh oh PEE sis",  // optional
    "tagline": "Sometimes the most powerful thing to say is...",
    "paragraphs": [
        "First paragraph of explanation...",
        "Second paragraph...",
        ...
    ],
    "examples": [
        {"text": "Example text here, without quotation marks", "attribution": "Source", "explanation": "How it works"},
        ...
    ],
    "exercise1": {
        "instructions": "Write sentences using...",
        "items": [
            {"prompt": "A dramatic moment", "example": "She opened the door and—"},
            {"prompt": "An emotional speech"},
            ...
        ]
    },
    "exercise2": {
        "instructions": "Analyze the following passage...",
        "passage": "The full passage text...",
        "passage_attribution": "Author, Work",
        "questions": [
            "Identify where aposiopesis occurs.",
            "What effect does it create?"
        ]
    }
}

Strings are reportlab paragraph markup: use <b>...</b> and <i>...</i> (not
Markdown), close every tag, and write a literal & as &amp;. The built-in
fonts cannot print macrons, IPA symbols or Greek letters.
"""

import sys
import json
from reportlab.lib.pagesizes import letter
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, KeepTogether
)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_RIGHT, TA_CENTER, TA_JUSTIFY
from reportlab.lib import colors


def create_styles():
    """Create all paragraph styles for the chapter."""
    styles = {}
    
    # Device header (e.g., "Device #34")
    styles['device_header'] = ParagraphStyle(
        'DeviceHeader',
        fontSize=11,
        alignment=TA_RIGHT,
        spaceAfter=2,
        fontName='Helvetica-Bold'
    )
    
    # Device name (e.g., "Aposiopesis:")
    styles['device_name'] = ParagraphStyle(
        'DeviceName',
        fontSize=16,
        alignment=TA_RIGHT,
        spaceAfter=6,
        fontName='Helvetica-Bold'
    )
    
    # Pronunciation guide
    styles['pronunciation'] = ParagraphStyle(
        'Pronunciation',
        fontSize=10,
        alignment=TA_RIGHT,
        spaceAfter=12,
        fontName='Helvetica-Oblique',
        textColor=colors.Color(0.3, 0.3, 0.3)
    )
    
    # Tagline (witty one-liner)
    styles['tagline'] = ParagraphStyle(
        'Tagline',
        fontSize=11,
        alignment=TA_CENTER,
        spaceBefore=12,
        spaceAfter=18,
        fontName='Helvetica-Oblique',
        leading=14
    )
    
    # Body text
    styles['body'] = ParagraphStyle(
        'Body',
        fontSize=11,
        alignment=TA_JUSTIFY,
        spaceAfter=10,
        leading=14,
        firstLineIndent=20,
        fontName='Times-Roman'
    )
    
    # Body text without indent (first paragraph)
    styles['body_no_indent'] = ParagraphStyle(
        'BodyNoIndent',
        fontSize=11,
        alignment=TA_JUSTIFY,
        spaceAfter=10,
        leading=14,
        fontName='Times-Roman'
    )
    
    # Example label
    styles['example_label'] = ParagraphStyle(
        'ExampleLabel',
        fontSize=11,
        fontName='Helvetica-Bold',
        spaceBefore=14,
        spaceAfter=4,
        leftIndent=24
    )
    
    # Example quotation
    styles['example_quote'] = ParagraphStyle(
        'ExampleQuote',
        fontSize=11,
        leftIndent=48,
        rightIndent=36,
        fontName='Times-Italic',
        spaceAfter=2,
        leading=14
    )
    
    # Example attribution
    styles['example_attribution'] = ParagraphStyle(
        'ExampleAttribution',
        fontSize=10,
        leftIndent=48,
        rightIndent=36,
        fontName='Times-Roman',
        spaceAfter=4,
        alignment=TA_RIGHT
    )
    
    # Example explanation
    styles['example_explanation'] = ParagraphStyle(
        'ExampleExplanation',
        fontSize=10,
        leftIndent=48,
        rightIndent=36,
        fontName='Times-Roman',
        spaceAfter=8,
        leading=13,
        textColor=colors.Color(0.2, 0.2, 0.2)
    )
    
    # Exercise header
    styles['exercise_header'] = ParagraphStyle(
        'ExerciseHeader',
        fontSize=11,
        fontName='Helvetica-Bold',
        spaceBefore=20,
        spaceAfter=8,
        borderWidth=0,
        borderPadding=0
    )
    
    # Exercise instructions
    styles['exercise_instructions'] = ParagraphStyle(
        'ExerciseInstructions',
        fontSize=11,
        fontName='Times-Roman',
        spaceAfter=12,
        leading=14,
        alignment=TA_JUSTIFY
    )
    
    # Exercise item
    styles['exercise_item'] = ParagraphStyle(
        'ExerciseItem',
        fontSize=11,
        fontName='Times-Roman',
        spaceAfter=20,
        leading=14,
        leftIndent=24
    )
    
    # Passage text (for Exercise 2)
    styles['passage'] = ParagraphStyle(
        'Passage',
        fontSize=10,
        fontName='Times-Roman',
        leftIndent=36,
        rightIndent=36,
        spaceAfter=6,
        spaceBefore=8,
        leading=13,
        alignment=TA_JUSTIFY,
        borderWidth=0.5,
        borderColor=colors.lightgrey,
        borderPadding=8
    )
    
    # Question text
    styles['question'] = ParagraphStyle(
        'Question',
        fontSize=11,
        fontName='Times-Roman',
        spaceAfter=24,
        leading=14,
        leftIndent=24
    )
    
    return styles


def build_chapter(data, output_path):
    """Build the PDF chapter from the content data."""
    
    # Create document
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        leftMargin=0.75*inch,
        rightMargin=0.75*inch,
        topMargin=0.75*inch,
        bottomMargin=0.75*inch
    )
    
    styles = create_styles()
    story = []
    
    # Device header
    if data.get('device_number') is not None:
        story.append(Paragraph(f"Device #{data['device_number']}", styles['device_header']))
    story.append(Paragraph(f"{data['device_name']}:", styles['device_name']))
    
    # Pronunciation (if provided)
    if data.get('pronunciation'):
        story.append(Paragraph(f"({data['pronunciation']})", styles['pronunciation']))
    
    # Tagline
    story.append(Paragraph(f"<i>{data['tagline']}</i>", styles['tagline']))
    
    # Main explanation paragraphs
    for i, para in enumerate(data['paragraphs']):
        if i == 0:
            story.append(Paragraph(para, styles['body_no_indent']))
        else:
            story.append(Paragraph(para, styles['body']))
    
    # Examples
    for i, example in enumerate(data['examples'], 1):
        example_block = []
        example_block.append(Paragraph(f"Example #{i}:", styles['example_label']))
        example_block.append(Paragraph(f'"{example["text"]}"', styles['example_quote']))
        if example.get('attribution'):
            example_block.append(Paragraph(f"— {example['attribution']}", styles['example_attribution']))
        if example.get('explanation'):
            example_block.append(Paragraph(example['explanation'], styles['example_explanation']))
        story.append(KeepTogether(example_block))
    
    # Exercise 1
    story.append(Spacer(1, 12))
    ex1 = data['exercise1']
    story.append(Paragraph("Exercise 1:", styles['exercise_header']))
    story.append(Paragraph(ex1['instructions'], styles['exercise_instructions']))
    
    for i, item in enumerate(ex1['items'], 1):
        prompt = item['prompt']
        if item.get('example'):
            text = f"{i}. {prompt}<br/><br/><i>{item['example']}</i>"
        else:
            text = f"{i}. {prompt}<br/><br/>_" + "_" * 60
        story.append(Paragraph(text, styles['exercise_item']))
    
    # Exercise 2
    story.append(Spacer(1, 12))
    ex2 = data['exercise2']
    story.append(Paragraph("Exercise 2:", styles['exercise_header']))
    story.append(Paragraph(ex2['instructions'], styles['exercise_instructions']))
    
    # Passage with attribution
    passage_text = ex2['passage']
    if ex2.get('passage_attribution'):
        passage_text += f"<br/><br/>— {ex2['passage_attribution']}"
    story.append(Paragraph(passage_text, styles['passage']))
    
    story.append(Spacer(1, 12))
    
    # Questions
    for i, q in enumerate(ex2.get('questions', []), 1):
        story.append(Paragraph(f"{i}. {q}", styles['question']))
    
    # Build the PDF
    doc.build(story)
    print(f"Generated: {output_path}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python generate_chapter.py output.pdf < content.json")
        print("       OR pipe JSON content via stdin")
        sys.exit(1)
    
    output_path = sys.argv[1]
    
    # Read JSON from stdin
    content = json.load(sys.stdin)
    
    build_chapter(content, output_path)


if __name__ == '__main__':
    main()
