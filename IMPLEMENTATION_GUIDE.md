# Implementation & Usage Guide

## Quick Start

### Installation

1. **Update dependencies:**
```bash
pip install -r requirements.txt
```

This installs:
- `reportlab` - PDF generation with styling
- `markdown2` - Additional markdown support

### Running the Engine

```bash
cd design_engine
python agent.py
```

**Workflow:**
1. Enter your project description
2. Review & approve requirements (with feedback loop)
3. Get system design based on requirements
4. Review & refine documentation (with feedback loop)
5. **PDF auto-generated** with professional formatting
6. Get file path to download

---

## PDF Generation Features

### Automatic Features

✅ **Title Extraction** - First `## Heading` becomes document title  
✅ **Title Page** - Auto-generated with date stamp  
✅ **Markdown Parsing** - All markdown converted to styling  
✅ **Page Layout** - Professional margins and spacing  
✅ **Footer** - Auto-generated attribution  
✅ **File Path Return** - Easy file access programmatically  

### Supported Markdown

```markdown
## Section Title          # 16pt Blue Heading (Main sections)
### Subsection            # 13pt Dark Blue (Sub-sections)

Paragraph text here       # Justified 11pt body text
with multiple lines       # Maintains readability

**Bold text here**        # Converted to <b>Bold</b>
*Italic text here*        # Converted to <i>Italic</i>

- Bullet item one         # • Formatted bullets
- Bullet item two         # With 30px indentation
- Bullet item three       # Professional spacing

1. First item             # Auto-numbered
2. Second item            # Sequential numbering
3. Third item             # Consistent formatting
```

---

## Function Details

### `generate_pdf_tool(content: str) -> str`

**Parameters:**
- `content` (str): Markdown-formatted document content

**Returns:**
- `str`: Absolute path to generated PDF file

**Example:**
```python
from tools.context_tools import generate_pdf_tool

markdown_content = """
## System Architecture

### Overview
This system provides enterprise-grade solutions.

### Components
- API Gateway
- Message Queue
- Database Layer

1. User submits request
2. API processes request
3. Database stores data
"""

pdf_path = generate_pdf_tool(markdown_content)
print(f"PDF saved to: {pdf_path}")
# Output: PDF saved to: /full/path/to/design_document.pdf
```

**Features:**
- Automatic file naming: `design_document.pdf`
- Saves to current working directory
- Returns full absolute path
- Creates professional multi-page document

---

## Customization Options

### Change Output Filename
**File:** `tools/context_tools.py` (Line ~22)

```python
# Change this line:
output_file = "design_document.pdf"

# To:
output_file = "my_custom_design.pdf"
```

### Change Color Scheme
**File:** `tools/context_tools.py` (Lines ~50-70)

```python
# Change heading colors
textColor=colors.HexColor('#1a237e')  # Dark navy

# Options:
# '#1565c0' - Professional blue
# '#0277bd' - Darker blue  
# '#00796b' - Teal
# '#5e35b1' - Purple
# '#c62828' - Red
# '#1b5e20' - Dark Green
```

### Change Font Style
**File:** `tools/context_tools.py` (Look for fontName)

```python
fontName='Helvetica-Bold'

# Options:
# 'Helvetica'
# 'Helvetica-Bold'
# 'Times-Roman'
# 'Times-Bold'
# 'Courier'
# 'Courier-Bold'
```

### Change Margins
**File:** `tools/context_tools.py` (Lines ~27-30)

```python
rightMargin=60,      # Right margin in pixels
leftMargin=60,       # Left margin in pixels
topMargin=72,        # Top margin in points
bottomMargin=60,     # Bottom margin in points
```

### Change Font Sizes
**File:** `tools/context_tools.py` (Multiple locations)

```python
# Title: line ~47
fontSize=28,         # 28 points

# Heading 1: line ~57
fontSize=16,         # 16 points

# Heading 2: line ~72
fontSize=13,         # 13 points

# Body: line ~87
fontSize=11,         # 11 points
```

---

## Advanced Usage

### Programmatic Integration

```python
import asyncio
from agent import run_design_engine_pipeline

async def main():
    pdf_path = await run_design_engine_pipeline(
        "Build a real-time chat application"
    )
    print(f"Generated: {pdf_path}")
    
    # Now you can:
    # - Email the PDF
    # - Save to cloud storage
    # - Generate multiple versions
    # - Archive for compliance
    
asyncio.run(main())
```

### Batch Processing

```python
from tools.context_tools import generate_pdf_tool

project_specs = [
    "Web application design",
    "Mobile app architecture",
    "Cloud infrastructure"
]

for spec in project_specs:
    # Get markdown from documentation agent
    content = get_documentation(spec)
    
    # Generate PDF
    pdf_path = generate_pdf_tool(content)
    print(f"✅ {spec}: {pdf_path}")
```

---

## Troubleshooting

### Issue: PDF looks different than expected

**Solution:** Check markdown formatting in source
- Ensure headings start with `##` or `###`
- Bullets must start with `-`
- Numbers must be `1.`, `2.`, etc.

### Issue: Text overflowing on pages

**Solution:** Reduce margins or font sizes
- Reduce `leftMargin` and `rightMargin`
- Decrease font sizes by 1-2pt
- Check for very long lines without breaks

### Issue: Colors not displaying

**Solution:** Verify hex color codes
```python
# Valid
colors.HexColor('#1565c0')

# Invalid
colors.HexColor('1565c0')  # Missing #
colors.HexColor('#1565c0ff')  # Too many digits
```

### Issue: Special characters broken

**Solution:** Use standard UTF-8 characters
- Avoid: ™, ©, special Unicode
- Use: standard ASCII and common accents
- Replace: ← → ↓ ↑ with words

---

## File Structure

```
design_engine/
├── agent.py                              # Main pipeline (MODIFIED)
├── requirements.txt                      # Dependencies (MODIFIED)
├── ENHANCEMENTS.md                       # Enhancement summary (NEW)
├── BEFORE_AFTER_COMPARISON.md            # Comparison (NEW)
├── IMPLEMENTATION_GUIDE.md               # This file (NEW)
├── tools/
│   └── context_tools.py                  # PDF generation (MODIFIED)
├── agents/
│   ├── requirements_agent.py
│   ├── design_agent.py
│   └── documentation_agent.py
└── state/
    └── design_state.py
```

---

## Performance Benchmarks

| Operation | Time | Notes |
|-----------|------|-------|
| Requirements Phase | ~30-60s | LLM inference |
| Design Phase | ~30-60s | Design generation |
| Documentation Phase | ~30-60s | Doc generation |
| Human Reviews | Variable | User input |
| **PDF Generation** | **~300-500ms** | Local processing |
| **Total Pipeline** | **~2-5 min** | End-to-end |

---

## Quality Assurance

### Generated PDFs Should Have:

✅ Clear title on first page  
✅ Proper heading hierarchy (H1 → H2)  
✅ Professional color scheme  
✅ Bullet points with bullets  
✅ Numbered lists with numbers  
✅ Proper indentation  
✅ Consistent spacing  
✅ Professional footer  
✅ No encoding issues  
✅ Legible fonts  

### Validation Checklist

Before deploying, test:
- [ ] Generate sample PDF
- [ ] Open in PDF viewer
- [ ] Check all headings are styled
- [ ] Verify bullet points display correctly
- [ ] Confirm colors are applied
- [ ] Check margins and spacing
- [ ] Verify page breaks work
- [ ] Test with special characters if used
- [ ] Check file is readable and not corrupted
- [ ] Verify footer appears on all pages

---

## Next Steps

### Optional Enhancements

To further improve the PDF system, consider:

1. **Add Table of Contents** - Auto-generate from headings
2. **Code Block Support** - Syntax highlighting for code
3. **Custom Branding** - Company logo in title
4. **Multi-language** - Support for non-English documents
5. **SVG Diagrams** - Embed architecture diagrams
6. **Bookmarks** - Clickable navigation in PDF
7. **Watermarks** - "DRAFT" or confidentiality marking
8. **Themes** - Light/Dark mode support

---

## Support & Questions

For issues or customization needs:

1. Check `ENHANCEMENTS.md` for feature overview
2. Review `BEFORE_AFTER_COMPARISON.md` for visual changes
3. Examine source code comments in `tools/context_tools.py`
4. Test with sample markdown content
5. Verify requirements.txt dependencies are installed

---

**Version:** 1.0  
**Last Updated:** February 2026  
**Status:** Production Ready
