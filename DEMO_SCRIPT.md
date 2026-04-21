# Live Demonstration Script: "The Visual Layout Renderer"

This script provides the exact step-by-step flow for pitching the AI Agent to the Dollarama executive team, highlighting its autonomous **Space Conflict Resolution** guardrails.

---

## Step 1: Set the Scenario (The Impossible Request)

**Presenter (You):** 
> *"Let’s see what happens when a junior store manager tries to fit an impossible amount of inventory into a small footprint. We are going to ask the agent for 65 aisles inside a tiny 5,000 sq ft layout."*

**Interactive Testing Prompts for ADK Web:**
Copy and paste these exactly into the `adk web` dashboard chat:

1. **The Standard Feasibility Request:**
   > *"Please generate a layout for a new Dollarama store with a width of 30 meters, a length of 45 meters, 6 cash registers, and 15 merchandise aisles."*

2. **The Impossible Constraint (Space Conflict Guardrail Test):**
   > *"I have a tiny 5,000 sq ft footprint, and I want to squeeze in 65 merchandise aisles. Generate the layout and resolve any conflicts."*

---

## Step 2: The Agent's Guardrail Pivot (Real-Time Output)

**What the audience sees:**
The agent instantly detects that putting 65 aisles inside 5,000 sq ft violates the **5.0-foot double-cart passage standard**. 

Instead of failing or drawing a broken store, the agent automatically:
1. **Caps the layout** at 38 aisles to restore safety clearances.
2. **Upgrades the fixtures** to 84-inch high-density vertical shelving (H: 84").
3. **Outputs a high-fidelity SVG map** detailing the corrected layout.

---

## Step 3: The "Wow" Moment (Visualizing the Blueprint)

**Presenter (You):** 
> *"Notice the visual overlays generated autonomously by the AI. To view the full layout map, we will navigate to the **Artifacts tab** on the left dashboard menu."*

- **Serpentine Queue:** Highlighted clearly in blue to handle front-end impulse rushes.
- **Clearance Callouts:** Red marker text explicitly validating the "5.0' CLEARANCE".
- **Racetrack Circulation:** A green loop path ensuring 100% floor utilization without backrooms.


---

## Step 4: The Takeaway

**Presenter (You):** 
> *"This proves that the agent isn't just a drawing tool—it's a true Retail Intelligence engine that inherently understands Dollarama’s operational laws, ADA compliance, and direct-to-shelf SKU density."*

---

## 🗣️ Appendix: Addressing "How does it get its data?"

If an executive asks about integrating live store requirements or hosting the data in the cloud:

**Presenter (You):**
> *"For this live demonstration, the requirements specification is bundled as a zero-latency local file to guarantee absolute reliability and eliminate any network dependency risks.*
> 
> *When we deploy this to **Vertex AI Agent Engine** for production, we will connect the agent to a **Vertex AI Search Datastore** backed by Google Cloud Storage. That architecture allows our non-technical store managers to update requirement PDFs or leasing documents independently, without ever needing a developer to touch the agent's codebase."*

