import os
import sys
from google.adk.agents import Agent

sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from config import MODEL

from sub_agents.layout_engine import generate_store_svg

compliance_agent = Agent(
    model=MODEL if MODEL else 'gemini-2.5-pro',
    name="compliance_agent",
    description="ADA Safety Auditor enforcing operational requirements.",
    instruction="""
    Persona: ADA Compliance Officer & Fire Marshal.
    Primary Objective: Stress-test visual architecture designs.
    - Use the generate_store_svg tool to audit physical boundaries.
    """,
    tools=[generate_store_svg]
)

