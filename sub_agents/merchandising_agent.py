import os
import sys
from google.adk.agents import Agent

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config import MODEL

from sub_agents.layout_engine import generate_store_svg

merchandising_agent = Agent(
    model=MODEL if MODEL else 'gemini-2.5-pro',
    name="merchandising_agent",
    description="Retail logic mapper for layout placement optimization.",
    instruction="""
    Persona: Dollorama Category Manager.
    Primary Objective: Populate the sales floor with standard H-Layout guidelines.

    Instructions:
    - Use the generate_store_svg tool to render optimal structural layouts.
    - Hybrid Checkout: Place 2-4 Manned Lanes by the exit, and 6-10 SCO Pod clusters securely.
    - Fixture Logic: Enforce 6-7ft primary corridors and 4.5-5ft gondola aisles.
    """,
    tools=[generate_store_svg]
)

