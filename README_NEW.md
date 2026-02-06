# Design Engine (Google ADK)

A lightweight **Design Engine** using Google ADK and Groq LLMs that generates professional design documents following a structured 4-phase pipeline with human-in-the-loop refinement.

## Overview

The Design Engine guides you through a complete system design process:

1. **Requirements Analysis** - Gather and structure project requirements with interactive Q&A
2. **System Design** - Generate architecture and design specifications from validated requirements
3. **Documentation** - Create professional design documentation with markdown formatting
4. **PDF Generation** - Export to professionally formatted PDF with styled headings, lists, and text

## Quick Start

### Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

### Environment Setup

```bash
# Create .env file with your Groq API key
export GROQ_API_KEY="your_groq_api_key_here"
```

### Running the Engine

```bash
python agent.py
```

Follow the interactive prompts to:
- Describe your project idea
- Review and refine requirements (with feedback loop)
- Review and refine documentation (with feedback loop)
- Get your professional PDF export

## Architecture

The system uses a 4-agent pipeline architecture:

- **RequirementsAgent** - Gathers project details through intelligent questioning
- **DesignAgent** - Creates system architecture and technical design
- **DocumentationAgent** - Structures output into professional markdown documentation
- **PDF Generator** - Converts markdown to professionally styled PDF

See [architecture.md](architecture.md) for detailed technical architecture.

## Features

### Pipeline
- ✅ **4-Phase Workflow** - Requirements → Design → Documentation → PDF
- ✅ **Human-in-the-Loop** - Review and refine at requirements and documentation phases
- ✅ **Session Management** - Maintains context across all phases
- ✅ **Event-Based State** - Tracks all modifications and decisions

### PDF Output
- ✅ **Markdown Parsing** - Converts markdown to styled PDF
- ✅ **Styled Headings** - Color-coded hierarchy with proper sizing
- ✅ **Formatted Lists** - Bullet points (•) and numbered lists
- ✅ **Text Formatting** - Bold and italic text properly converted
- ✅ **Professional Layout** - Title page, metadata, proper margins
- ✅ **Typography** - Multiple font sizes for visual hierarchy

### LLM Integration
- ✅ **Groq-Powered** - Meta-Llama-4 Scout 17B model
- ✅ **Streaming Responses** - Async processing with event handling
- ✅ **Context Preservation** - Maintains session state across phases

## Configuration

### Environment Variables

Required:
- `GROQ_API_KEY` - Your Groq API key for model access

Optional (defaults provided):
- `APP_NAME` - Application name (default: "Agentic Design Engine")
- `USER_ID` - User identifier (default: "design_user")

### PDF Customization

Edit `tools/context_tools.py` to customize:
- **Colors** - Update HexColor values (e.g., #1565c0 for blue)
- **Fonts** - Change fontName (Helvetica, Times-Roman, Courier, etc.)
- **Sizes** - Adjust fontSize values (currently 28/16/13/11pt)
- **Margins** - Modify page margins in SimpleDocTemplate

See [implementation_guide.md](implementation_guide.md) for detailed customization examples.

## Workflow Details

### Phase 1: Requirements Gathering

The RequirementsAgent asks structured questions to understand:
- **Project Goals** - What are the primary objectives?
- **Target Users** - Who will use this system?
- **Core Features** - What functionality is needed?
- **Constraints** - What are technical, budget, and timeline constraints?

**Output:** Structured requirements document

**Feedback Loop:** You review requirements and can provide feedback to refine them before proceeding.

### Phase 2: System Design

The DesignAgent creates comprehensive system design including:
- **High-Level Architecture** - Overall system structure and patterns
- **Core Components** - Key services, modules, and their responsibilities
- **Data Flow** - How data moves through the system
- **Design Assumptions** - Key decisions and trade-offs

**Output:** System design document (no review loop, proceeds to documentation)

### Phase 3: Professional Documentation

The DocumentationAgent structures design into professional markdown with:
- **Overview Section** - Purpose and business value
- **Requirements Section** - Project goals, users, features, constraints
- **Architecture Section** - Detailed architecture and components
- **Data Flow Section** - Step-by-step process flows
- **Conclusion** - Benefits, scalability, and extensibility

**Output:** Professional markdown document

**Feedback Loop:** You review documentation and can provide feedback to refine before PDF export.

### Phase 4: PDF Generation

The enhanced PDF generator:
1. Parses markdown structure (headings, lists, formatting)
2. Extracts title from first heading for title page
3. Generates title page with creation date
4. Applies professional styling:
   - Heading 1: 16pt blue with visual emphasis
   - Heading 2: 13pt darker blue
   - Headings marked within blue color hierarchy
   - Bullets properly formatted with bullet points
   - Bold and italic text preserved
   - Professional margins and spacing
5. Exports as `design_document.pdf`

## Output

The system generates:
- **PDF File**: `design_document.pdf` with professional formatting
- **File Location**: Printed to console for easy access
- **Ready for Sharing**: Professional quality suitable for presentations, documentation, and stakeholder review

## Example Usage

```bash
$ python agent.py
Describe your project idea:
> Build a real-time collaborative document editing platform

# System: Analysis phase runs...
# System: Generation phase runs...
# System: Documentation phase runs...

==================================================
✅ PDF Generated Successfully!
📄 Location: C:\path\to\design_document.pdf
==================================================
```

## Documentation Files

- **[README.md](README.md)** - This file, quick start and overview
- **[architecture.md](architecture.md)** - Detailed technical architecture and design patterns
- **[implementation_guide.md](implementation_guide.md)** - Usage guide, customization options, troubleshooting

## Requirements

- Python 3.8+
- Google ADK - Agent development framework
- Groq API access - For LLM inference
- ReportLab - For PDF generation

See `requirements.txt` for exact dependency versions.

## Use Cases

- **System Design Documentation** - Create professional design documents for projects
- **Architecture Planning** - Generate architecture documentation with human feedback
- **Project Onboarding** - Create comprehensive documentation for new team members
- **Stakeholder Communication** - Generate polished documents for presentations
- **Design Review** - Iteratively refine designs with feedback loops

## Support & Customization

For detailed customization options, usage examples, and troubleshooting, see [implementation_guide.md](implementation_guide.md).

For technical architecture details and design patterns, see [architecture.md](architecture.md).

---

**Status:** ✅ Production Ready  
**Version:** 1.0  
**Created:** February 2026  
**Framework:** Google ADK  
**LLM:** Groq Meta-Llama-4 Scout 17B
