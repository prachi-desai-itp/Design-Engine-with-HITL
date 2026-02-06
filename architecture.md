# Design Engine - System Architecture

## Overview

The Design Engine is a sophisticated multi-agent system that guides users through a complete system design process, from requirements gathering to professional PDF documentation.

## High-Level Architecture

```
┌─────────────────────────────────────────────┐
│          User Input (Project Idea)          │
└────────────────┬────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────┐
│   Phase 1: Requirements Agent               │
│  - Gathers project details                  │
│  - Structures requirements                  │
│  - Human review loop                        │
└────────────────┬────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────┐
│   Phase 2: Design Agent                     │
│  - Creates system architecture              │
│  - Defines components                       │
│  - Describes data flow                      │
└────────────────┬────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────┐
│   Phase 3: Documentation Agent              │
│  - Converts design to markdown              │
│  - Structures as professional document      │
│  - Human review loop                        │
└────────────────┬────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────┐
│   Phase 4: PDF Generation                   │
│  - Parses markdown                          │
│  - Applies professional styling             │
│  - Generates PDF document                   │
└────────────────┬────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────────────┐
│      Professional PDF Output                │
│    (design_document.pdf)                    │
└─────────────────────────────────────────────┘
```

## Core Components

### 1. Main Orchestrator (`agent.py`)

**Responsibility:** Coordinates the entire pipeline and session management

**Key Functions:**
- `run_design_engine_pipeline()` - Main async orchestration function
- `human_review()` - Interactive feedback collection
- Session creation and state management
- Event logging and context preservation

**Configuration:**
- LLM: Groq Meta-Llama-4 Scout 17B
- Session Service: InMemorySessionService
- Framework: Google ADK SequentialAgent + Runner

### 2. RequirementsAgent

**Role:** Requirements Analyst

**Responsibilities:**
- Asks structured questions about the project
- Gathers information on:
  - Project goals and objectives
  - Target users and use cases
  - Core features and capabilities
  - Technical constraints
  - Budget and timeline constraints

**Output:** Structured requirements document

**Human Loop:** User can review and provide feedback for refinement

### 3. DesignAgent

**Role:** System Design Expert

**Responsibilities:**
- Analyzes approved requirements
- Generates system architecture
- Defines:
  - High-level architecture patterns
  - Core components and services
  - Component responsibilities
  - Data flow and interactions
  - Design assumptions

**Output:** System design document

**No Review Loop:** Automatically proceeds to documentation phase

### 4. DocumentationAgent

**Role:** Technical Documentation Specialist

**Responsibilities:**
- Converts design into professional documentation
- Structures document following template:
  - Overview (purpose and business value)
  - Requirements section
  - Architecture section
  - Data flow section
  - Conclusion with scalability notes
- Formats using markdown for PDF conversion

**Output:** Professional markdown document

**Human Loop:** User reviews and refines through feedback

### 5. PDF Generation Tool (`tools/context_tools.py`)

**Responsibility:** Convert markdown to professional PDF

**Features:**
- Full markdown parsing:
  - Headings (## and ###)
  - Bullet lists (- items)
  - Numbered lists (1., 2., etc.)
  - Text formatting (**bold**, *italic*)
  
- Professional styling:
  - 5 custom paragraph styles
  - Color-coded hierarchy (blues)
  - Multiple font sizes (28, 16, 13, 11pt)
  - Proper spacing and indentation
  
- Document elements:
  - Auto-generated title page
  - Title extraction from first heading
  - Generation timestamp
  - Professional margins (60px+)
  - Footer with attribution

**Output:** `design_document.pdf` with professional formatting

## Data Flow

### Session State

```
Initial State:
{
  "project_description": "<user_input>"
}

After Requirements Phase:
{
  "project_description": "<user_input>",
  "requirements": "<structured_requirements>"
}

After Design Phase:
{
  "project_description": "<user_input>",
  "requirements": "<structured_requirements>",
  "design": "<system_design>"
}

After Documentation Phase:
{
  "project_description": "<user_input>",
  "requirements": "<structured_requirements>",
  "design": "<system_design>",
  "final_document": "<markdown_documentation>"
}
```

### Message Flow

1. **Phase 1** - User input → Requirements Agent → Requirements output
2. **Phase 2** - Requirements → Design Agent → Design output
3. **Phase 3** - Design → Documentation Agent → Markdown output
4. **Phase 4** - Markdown → PDF Tool → PDF file

## Technology Stack

| Layer | Technology |
|-------|-----------|
| **Framework** | Google ADK (Agents Development Kit) |
| **LLM** | Groq - Meta-Llama-4 Scout 17B |
| **Session Management** | InMemorySessionService |
| **Agent Type** | SequentialAgent + Runner pattern |
| **PDF Generation** | ReportLab (Platypus) |
| **Async Runtime** | Python asyncio |
| **API Client** | LiteLlm (unified LLM interface) |

## Key Design Patterns

### 1. Sequential Agent Pattern

Each phase uses a `SequentialAgent` with a single sub-agent:
```python
runner = Runner(
    agent=SequentialAgent(
        name="phase_name",
        sub_agents=[specific_agent]
    ),
    ...
)
```

### 2. Human-in-the-Loop Pattern

Two phases include feedback loops:

**Requirements Phase:**
```
Generate → Review → Approve OR Provide Feedback → Refine
```

**Documentation Phase:**
```
Generate → Review → Approve OR Provide Feedback → Refine
```

### 3. Event-Based State Management

State updates through Event objects:
```python
await session_service.append_event(
    session,
    Event(
        invocation_id="req_{timestamp}",
        author="system",
        actions=EventActions(state_delta={"key": "value"}),
        timestamp=time.time()
    )
)
```

## File Structure

```
design_engine/
├── agent.py                      # Main orchestration (230 lines)
├── requirements.txt              # Dependencies
├── README.md                     # This documentation
├── architecture.md               # System architecture (this file)
│
├── agents/                       # LLM-powered agents
│   ├── __init__.py
│   ├── requirements_agent.py    # Gathers requirements
│   ├── design_agent.py          # Creates architecture
│   └── documentation_agent.py   # Produces documentation
│
├── tools/                        # Utility functions
│   ├── __init__.py
│   └── context_tools.py         # PDF generation
│
├── state/                        # Session and state management
│   ├── __init__.py
│   └── design_state.py
│
└── __pycache__/                 # Python cache
```

## Execution Flow

### Session Lifecycle

1. **Create Session**
   - Initialize InMemorySessionService
   - Create session with APP_NAME, USER_ID, SESSION_ID
   - Set initial state with project description

2. **Phase Execution**
   - For each phase:
     - Create Runner with SequentialAgent
     - Send message to agent via runner.run_async()
     - Collect final response when is_final_response() is True
     - Process feedback if human loop exists
     - Update session state with Event

3. **Cleanup**
   - Close LiteLlm async clients
   - Return PDF path

### Error Handling

- GROQ_API_KEY validation at startup
- Async error handling in runner loops
- Session state consistency maintained throughout

## Configuration & Customization

### Environment

```python
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
APP_NAME = "Agentic Design Engine"
USER_ID = "design_user"
SESSION_ID = uuid.uuid4()
```

### LLM Selection

Update model in agent.py:
```python
llm = LiteLlm(
    model="groq/meta-llama/llama-4-scout-17b-16e-instruct",
    api_key=GROQ_API_KEY,
)
```

### PDF Customization

Modify `tools/context_tools.py`:
- Colors: Update `textColor=colors.HexColor('#...')`
- Fonts: Update `fontName='...'`
- Sizes: Update `fontSize=...`
- Margins: Update `SimpleDocTemplate()` parameters

See [implementation_guide.md](implementation_guide.md) for details.

## Performance Characteristics

| Phase | Typical Duration | LLM Calls |
|-------|-----------------|-----------|
| Requirements | 30-60s | Multiple (Q&A iterations) |
| Design | 30-60s | 1 per refinement |
| Documentation | 30-60s | 1 per refinement |
| PDF Generation | 300-500ms | 0 (local processing) |
| **Total** | **2-5 min** | Variable |

## Scalability Considerations

### Current Approach
- In-memory session storage (single-instance)
- Synchronous PDF generation
- Sequential agent processing

### For Production Scale
Consider:
- Persistent session storage (database)
- Message queue for async processing
- Distributed agent orchestration
- Caching of PDF generation
- Error recovery mechanisms

## Security

### Current
- LLM API key via environment variable
- In-memory state (no persistence)
- Local PDF generation (no cloud storage)

### Production Recommendations
- Secure credential management (secrets manager)
- Audit logging of all operations
- Access control for session data
- Encrypted PDF storage if persisted
- Rate limiting on LLM calls

---

**Architecture Version:** 1.0  
**Last Updated:** February 2026  
**Status:** Production Ready
