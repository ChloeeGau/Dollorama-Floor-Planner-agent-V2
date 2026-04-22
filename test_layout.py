import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), "deploy_dir"))

from sub_agents.layout_engine import generate_store_svg

if __name__ == "__main__":
    print("Executing local layout engine verification...")
    result = generate_store_svg(
        width_m=120.0,
        length_m=100.0,
        registers=6,
        aisles=12,
        user_prompt="Create a store blueprint with the checkout queue arranged near the exit path."
    )
    print("\n[SUCCESS] Workflow resolved.")
    print(f"GCS URL: {result.get('gcs_public_url')}")
    print(f"Local File Path: {result.get('generated_file_path')}")
