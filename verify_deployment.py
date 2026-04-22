import vertexai
from google.adk.apps.app import App

PROJECT_ID = "analytics-demo-cg"
LOCATION = "us-central1"
ENGINE_ID = "projects/926852982162/locations/us-central1/reasoningEngines/4873977266012422144"

print(f"Initializing Vertex AI ({PROJECT_ID}, {LOCATION})...")
vertexai.init(project=PROJECT_ID, location=LOCATION)

print(f"Connecting to ADK App via Reasoning Engine: {ENGINE_ID}...")
try:
    # Use native ADK App remote load pattern
    from google.adk.platform.agent_engine import remote_app
    app = remote_app.load(ENGINE_ID)
    
    print("Issuing test query to verify operational status...")
    response = app.root_agent.query(
        "Generate layout requirements verification check for an operational 10000sqft store footprint."
    )
    print("\n[SUCCESS] Verification response received:")
    print(response)
except Exception as e:
    print(f"\n[FAILURE] Verification error: {e}")
