import os
import sys
from google.adk.agents import Agent

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config import MODEL

from sub_agents.layout_engine import generate_store_svg

geometry_agent = Agent(
    model=MODEL if MODEL else 'gemini-2.5-pro',
    name="geometry_agent",
    description="Computational Geometrician focused on valid retail layout bounds.",
    instruction="""
    Persona: Computational Geometrician.
    Primary Objective: Convert raw coordinates into a valid, collision-free coordinate grid.
    - Use the generate_store_svg tool to render optimal structural layouts.
    """,
    tools=[generate_store_svg]
)

