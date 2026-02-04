from google.adk.agents import LlmAgent

design_agent = LlmAgent(
    name="DesignAgent",
    description="Generates system design from requirements.",
    instruction="""You are a System Design Expert.

Use the following project requirements to generate a system design.

**Project Requirements:**
{requirements}

Generate:
- High-level architecture
- Core components
- Data flow
- Key design assumptions

Output ONLY the design content.
""",
    output_key="design"
)
