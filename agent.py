import os
import asyncio
import uuid
import time
from dotenv import load_dotenv

from google.adk.agents import SequentialAgent
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.genai import types
from google.adk.events import Event, EventActions
from google.adk.models.lite_llm import LiteLlm

from litellm import close_litellm_async_clients

from agents.requirements_agent import requirements_agent
from agents.design_agent import design_agent
from agents.documentation_agent import documentation_agent
from tools.context_tools import generate_pdf_tool

# -----------------------------
# Load environment
# -----------------------------
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is missing in .env")

# -----------------------------
# Initialize Groq LLM
# -----------------------------
llm = LiteLlm(
    model="groq/meta-llama/llama-4-scout-17b-16e-instruct",
    api_key=GROQ_API_KEY,
)

# Attach model to all agents
requirements_agent.model = llm
design_agent.model = llm
documentation_agent.model = llm

# -----------------------------
# App & Session Config
# -----------------------------
APP_NAME = "Agentic Design Engine"
USER_ID = "design_user"
SESSION_ID = str(uuid.uuid4())

# -----------------------------
# Human-in-the-loop helper
# -----------------------------
async def human_review(title: str, content: str) -> str:
    print("\n" + "=" * 40)
    print(title)
    print("=" * 40)
    print(content)
    print("\nType 'approve' or enter changes:\n")

    return await asyncio.to_thread(input, "> ")

# -----------------------------
# Main Pipeline
# -----------------------------
async def run_design_engine_pipeline(user_input: str):

    session_service = InMemorySessionService()

    # -----------------------------
    # Create Session
    # -----------------------------
    await session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
        state={"project_description": user_input},
    )

    # -----------------------------
    # Phase 1: Requirements
    # -----------------------------
    requirements_runner = Runner(
        agent=SequentialAgent(
            name="requirements_phase",
            sub_agents=[requirements_agent],
        ),
        app_name=APP_NAME,
        session_service=session_service,
    )

    requirements = ""

    async for event in requirements_runner.run_async(
        user_id=USER_ID,
        session_id=SESSION_ID,
        new_message=types.Content(
            role="user",
            parts=[types.Part(text=user_input)],
        ),
    ):
        if event.is_final_response():
            requirements = event.content.parts[0].text

    # -----------------------------
    # Human Review Loop
    # -----------------------------
    while True:

        feedback = await human_review("REQUIREMENTS REVIEW", requirements)

        if feedback.lower() == "approve":
            break

        async for event in requirements_runner.run_async(
            user_id=USER_ID,
            session_id=SESSION_ID,
            new_message=types.Content(
                role="user",
                parts=[types.Part(
                    text=f"Update requirements based on feedback:\n{feedback}"
                )],
            ),
        ):
            if event.is_final_response():
                requirements = event.content.parts[0].text

    # -----------------------------
    # Persist Requirements
    # -----------------------------
    session = await session_service.get_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id=SESSION_ID,
    )

    await session_service.append_event(
        session,
        Event(
            invocation_id=f"req_{int(time.time()*1000)}",
            author="system",
            actions=EventActions(
                state_delta={"requirements": requirements}
            ),
            timestamp=time.time(),
        ),
    )

    # -----------------------------
    # Phase 2: Design
    # -----------------------------
    design_runner = Runner(
        agent=SequentialAgent(
            name="design_phase",
            sub_agents=[design_agent],
        ),
        app_name=APP_NAME,
        session_service=session_service,
    )

    design = ""

    async for event in design_runner.run_async(
        user_id=USER_ID,
        session_id=SESSION_ID,
        new_message=types.Content(
            role="user",
            parts=[types.Part(text=requirements)],
        ),
    ):
        if event.is_final_response():
            design = event.content.parts[0].text

    # -----------------------------
    # Phase 3: Documentation + Review
    # -----------------------------
    doc_runner = Runner(
        agent=SequentialAgent(
            name="documentation_phase",
            sub_agents=[documentation_agent],
        ),
        app_name=APP_NAME,
        session_service=session_service,
    )

    draft_document = design

    while True:

        async for event in doc_runner.run_async(
            user_id=USER_ID,
            session_id=SESSION_ID,
            new_message=types.Content(
                role="user",
                parts=[types.Part(text=draft_document)],
            ),
        ):
            if event.is_final_response():
                draft_document = event.content.parts[0].text

        feedback = await human_review("DOCUMENT REVIEW", draft_document)

        if feedback.lower() == "approve":
            final_document = draft_document
            break

        draft_document = f"Apply the following changes:\n{feedback}"

    # =============================
    # Phase 4: PDF Generation
    # =============================
    pdf_path = generate_pdf_tool(final_document)

    print(f"\n" + "="*50)
    print(f"✅ PDF Generated Successfully!")
    print(f"📄 Location: {pdf_path}")
    print(f"="*50)

    # -----------------------------
    # Cleanup
    # -----------------------------
    await close_litellm_async_clients()

    return pdf_path

# -----------------------------
# CLI Entry Point
# -----------------------------
if __name__ == "__main__":
    user_input = input("Describe your project idea:\n")
    asyncio.run(run_design_engine_pipeline(user_input))

