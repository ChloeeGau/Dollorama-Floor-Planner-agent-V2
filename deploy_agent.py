import vertexai
from vertexai.preview.reasoning_engines import ReasoningEngine

PROJECT_ID = "analytics-demo-cg"
LOCATION = "us-central1"

print("Initializing Vertex AI...")
vertexai.init(project=PROJECT_ID, location=LOCATION)

print("Deploying Agent to Vertex AI Reasoning Engine...")
try:
    # Deploying directly from the staging directory
    reasoning_engine = ReasoningEngine.create(
        reasoning_engine="deploy_dir/agent.py",
        requirements="deploy_dir/requirements.txt",
        display_name="Dollarama Floor Planner Direct",
    )
    print(f"\n[SUCCESS] Deployed Reasoning Engine successfully!")
    print(f"Resource Name: {reasoning_engine.resource_name}")
except Exception as e:
    print(f"\n[ERROR] Deployment failed: {e}")
