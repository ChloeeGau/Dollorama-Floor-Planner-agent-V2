# 🏗️ Dollarama Floor Planner ADK Agent

> [!IMPORTANT]
> This repository contains a standalone **Agent Development Kit (ADK)** agent engineered specifically for Dollarama's store development and expansion team.

---

## 📖 Overview

When opening a new Dollarama location, development teams typically rely on manual CAD drafting or basic blueprints to design a floor plan. 

The **Dollarama Floor Planner Agent** automates this process by leveraging AI reasoning and programmatic geometric layout generation. It ingests raw spatial specifications and instantly produces both a **detailed layout brief** and a **scalable vector graphic (SVG)** representing the optimized store layout.

---

## ⚙️ How It Works (Technical Flow)

1. **Ingestion**: The agent accepts a JSON payload containing specific dimensions (width, length) and structural parameters (number of registers, merchandise aisles).
2. **Geometric Reasoning (`sub_agents/layout_engine.py`)**: 
   - Allocates precisely **20%** of the rear footprint for a dedicated delivery and storage space (backroom).
   - Distributes the requested cash registers strategically near the main entrance to optimize checkout throughput and loss prevention.
   - Spatially spaces out merchandise shelving uniformly across the remaining sales floor.
3. **Output Rendering**: Generates a fully portable, zero-dependency vector file (`.svg`) that can be previewed natively across all web browsers and operating systems without proprietary software.

---

## 🏢 Real-World Dollarama Integration

In a real operational context within Dollarama, this agent is designed to act as a **pre-architectural copilot**:

### 1. Multi-Modal Ingestion (Text & PDF)
Rather than entering manual specifications, the agent can be hooked into an LLM vision pipeline to ingest real estate PDF schematics, leasing brochures, or raw text emails from real estate brokers. It autonomously extracts the raw dimensions and proposes a feasible layout instantly.

### 2. Feasibility Analysis at Scale
When Dollarama's real estate division evaluates dozens of prospective retail spaces simultaneously, the agent generates rapid visual feasibility studies for each site, highlighting potential constraints (e.g., insufficient checkout space, disproportionate stockrooms) before a human architect commits hours to drafting a formal blueprint.

### 3. API-Ready for Internal Dashboards
Because the agent is built on the standard ADK framework, it can be seamlessly deployed to **Vertex AI Agent Engine** and integrated into internal web applications, allowing non-technical regional managers to preview new store configurations via a simple web interface.

---

## 🚀 Getting Started (Demo Mode)

To execute the agent locally and preview a generated layout:

```bash
# 1. Ensure you are in the agent directory
cd /Users/chloegaudreau/.gemini/jetski/scratch/dollarama_floor_planner_agent

# 2. Execute the layout generator
python3 agent.py
```

This command will output a structured planning brief to the terminal and create a vector graphic named `layout_preview.svg` in the current folder. Open this file in any browser (Chrome, Safari) to view the visual schematic.
