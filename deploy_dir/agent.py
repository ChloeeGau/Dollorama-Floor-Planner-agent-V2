import os
import sys
import asyncio

current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

from config import MODEL, PROJECT_ID, LOCATION
from prompt import ROOT_PROMPT
from sub_agents.layout_engine import generate_store_svg, read_store_requirements
from google.adk.agents import Agent
from google.adk.apps.app import App

from sub_agents.geometry_agent import geometry_agent
from sub_agents.merchandising_agent import merchandising_agent
from sub_agents.compliance_agent import compliance_agent

root_agent = Agent(
    model=MODEL if MODEL else 'gemini-2.5-pro',
    name='floor_planner_agent',
    description="Supervisor routing spatial designs comfortably.",
    instruction=ROOT_PROMPT,
    tools=[read_store_requirements],
    sub_agents=[geometry_agent, merchandising_agent, compliance_agent]
)



app = App(
    name="dollarama_planner",
    root_agent=root_agent,
)

if __name__ == "__main__":
    print("Multi-agent orchestrator online.")
