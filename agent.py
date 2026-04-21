import os
import sys
import asyncio
from config import MODEL, PROJECT_ID, LOCATION

os.environ["GOOGLE_CLOUD_PROJECT"] = PROJECT_ID
os.environ["GOOGLE_CLOUD_LOCATION"] = "us-central1"
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"

from prompt import ROOT_PROMPT
from sub_agents.layout_engine import generate_store_svg, read_store_requirements
from google.adk.agents import Agent
from google.adk.apps.app import App

# The primary Gemini agent definition matching standard ADK developer protocol
root_agent = Agent(
    model=MODEL if MODEL else 'gemini-3.1-pro-preview',
    name='floor_planner_agent',
    description="Expert architectural floor planner for Dollarama new store layouts.",
    instruction=ROOT_PROMPT,
    tools=[read_store_requirements, generate_store_svg],
)

# Standard entry point mapping for the official web evaluation GUI dashboard scanner
app = App(
    name="dollarama_planner",
    root_agent=root_agent,
)

if __name__ == "__main__":
    print(f"--- 🚀 Local Execution: Use 'python3 -m google.adk.cli web .' to test in dashboard ---")
