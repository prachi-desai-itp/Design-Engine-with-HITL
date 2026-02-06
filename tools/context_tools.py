import os
import re
from datetime import datetime
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, 
    Table, TableStyle, Preformatted
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY, TA_RIGHT


def process_markdown_formatting(text: str) -> str:
    """
    Convert markdown formatting to ReportLab HTML-like tags.
    Handles: **bold**, *italic*, and removes orphaned asterisks.
    """
    # First handle bold (**text**)
    text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
    
    # Then handle italic (*text* but not already processed)
    # Use lookahead/lookbehind to avoid catching ** patterns
    text = re.sub(r'(?<!\*)\*(?!\*)([^\*]+?)\*(?!\*)', r'<i>\1</i>', text)
    
    # Clean up any remaining orphaned asterisks or markdown artifacts
    text = text.replace('***', '<b><i>')
    text = text.replace('***', '</i></b>')
    
    return text


def generate_pdf_tool(content: str) -> str:
    """
    Generates a professional PDF file from markdown-formatted document content.
    Parses markdown and applies professional styling.
    """

    output_file = "design_document.pdf"
    output_path = os.path.join(os.getcwd(), output_file)

    # Create document with professional margins
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=60,
        leftMargin=60,
        topMargin=72,
        bottomMargin=60,
        title="Design Document"
    )

    # Create custom styles
    styles = getSampleStyleSheet()
    
    # Enhanced title style
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=28,
        textColor=colors.HexColor('#1a237e'),
        spaceAfter=6,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    # Heading 1 (## sections)
    heading1_style = ParagraphStyle(
        'CustomHeading1',
        parent=styles['Heading1'],
        fontSize=16,
        textColor=colors.HexColor('#1565c0'),
        spaceAfter=12,
        spaceBefore=12,
        alignment=TA_LEFT,
        fontName='Helvetica-Bold'
    )
    
    # Heading 2 (### subsections)
    heading2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=13,
        textColor=colors.HexColor('#0277bd'),
        spaceAfter=10,
        spaceBefore=10,
        alignment=TA_LEFT,
        fontName='Helvetica-Bold'
    )
    
    # Body text with justification
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontSize=11,
        alignment=TA_JUSTIFY,
        spaceAfter=12,
        leading=16
    )
    
    # Bullet list style
    bullet_style = ParagraphStyle(
        'BulletStyle',
        parent=styles['Normal'],
        fontSize=11,
        alignment=TA_LEFT,
        spaceAfter=6,
        leftIndent=30,
        leading=14
    )

    story = []
    
    # Parse content and build story
    lines = content.split("\n")
    i = 0
    
    # Extract title (first h2 or h1)
    title_text = "Design Document"
    for line in lines[:5]:
        if line.startswith("##"):
            title_text = line.replace("##", "").strip()
            break
    
    # Add title page elements
    story.append(Spacer(1, 1*inch))
    story.append(Paragraph(title_text, title_style))
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph(
        f"<i>Generated on {datetime.now().strftime('%B %d, %Y')}</i>", 
        ParagraphStyle('DateStyle', parent=styles['Normal'], alignment=TA_CENTER, textColor=colors.grey)
    ))
    story.append(Spacer(1, 1.5*inch))
    story.append(PageBreak())

    # Process content line by line
    while i < len(lines):
        line = lines[i]
        
        # Skip empty lines (but use them for spacing)
        if not line.strip():
            i += 1
            continue
        
        # Process Heading 1 (##)
        if line.startswith("## "):
            heading_text = line.replace("##", "").strip()
            heading_text = process_markdown_formatting(heading_text)
            story.append(Paragraph(heading_text, heading1_style))
            i += 1
            
        # Process Heading 2 (###)
        elif line.startswith("### "):
            heading_text = line.replace("###", "").strip()
            heading_text = process_markdown_formatting(heading_text)
            story.append(Paragraph(heading_text, heading2_style))
            i += 1
            
        # Process bullet lists (-)
        elif line.strip().startswith("- "):
            bullet_items = []
            while i < len(lines) and lines[i].strip().startswith("- "):
                item_text = lines[i].replace("- ", "").strip()
                item_text = process_markdown_formatting(item_text)
                bullet_items.append(Paragraph(f"<bullet>•</bullet> {item_text}", bullet_style))
                i += 1
            
            story.extend(bullet_items)
            if i < len(lines) and lines[i].strip():
                story.append(Spacer(1, 0.1*inch))
                
        # Process numbered lists (1., 2., etc.)
        elif re.match(r'^\d+\.\s', line.strip()):
            num_items = []
            item_num = 1
            while i < len(lines) and re.match(r'^\d+\.\s', lines[i].strip()):
                item_text = re.sub(r'^\d+\.\s', '', lines[i].strip())
                item_text = process_markdown_formatting(item_text)
                num_style = ParagraphStyle(
                    'NumStyle',
                    parent=body_style,
                    leftIndent=30,
                    spaceAfter=6
                )
                num_items.append(Paragraph(f"{item_num}. {item_text}", num_style))
                item_num += 1
                i += 1
            
            story.extend(num_items)
            if i < len(lines) and lines[i].strip():
                story.append(Spacer(1, 0.1*inch))
                
        # Regular paragraph
        else:
            paragraph_text = line.strip()
            if paragraph_text:
                # Process markdown formatting
                paragraph_text = process_markdown_formatting(paragraph_text)
                story.append(Paragraph(paragraph_text, body_style))
            i += 1

    # Add footer
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph(
        f"<font size=8 color='grey'>Page generated automatically by Design Engine</font>",
        ParagraphStyle('Footer', parent=styles['Normal'], alignment=TA_CENTER)
    ))

    # Build PDF
    doc.build(story)

    return output_path
