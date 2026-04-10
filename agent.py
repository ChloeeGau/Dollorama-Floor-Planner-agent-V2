import os
import sys
from config import MODEL
from prompt import ROOT_PROMPT
from sub_agents.layout_engine import generate_store_svg

import asyncio
from config import MODEL
from prompt import ROOT_PROMPT
from sub_agents.layout_engine import generate_store_svg
from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

root_agent = Agent(
    model=MODEL if MODEL else 'gemini-3.1-pro-preview',
    name='floor_planner_agent',
    description="Expert architectural floor planner for Dollarama new store layouts.",
    instruction=ROOT_PROMPT,
    tools=[generate_store_svg],
)

async def main():
    print(f"--- 🚀 Booting Floor Planner Agent using {root_agent.model} ---")
    session_service = InMemorySessionService()
    await session_service.create_session(app_name="dollarama_planner", user_id="architect", session_id="demo_session")
    runner = Runner(agent=root_agent, app_name="dollarama_planner", session_service=session_service)
    
    prompt = (
        "Apply these changes to Store #1010: I need to maximize inventory. "
        "Increase the aisle count to 65 aisles and keep the 12 registers with the long serpentine queue, "
        "all within this 5,000 sq ft footprint (approx 20m x 23m)."
    )
    print(f"\n[User]: {prompt}\n")
    
    async for event in runner.run_async(
        user_id="architect", 
        session_id="demo_session",
        new_message=types.Content(role="user", parts=[types.Part.from_text(text=prompt)]),
    ):
        if event.is_final_response():
            print(f"🤖 [Agent]:\n{event.content.parts[0].text}")

if __name__ == "__main__":
    asyncio.run(main())
