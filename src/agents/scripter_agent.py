import os
import json
import argparse
from typing import List, TypedDict
from langgraph.graph import StateGraph, END

# --- Schema Definitions ---
# ... (rest of imports and schema definitions remain same)

class ScriptSection(TypedDict):
    section_name: str
    text: str
    visual_cue: str
    visual_data: dict
    duration_estimate: int # in seconds

class ScripterState(TypedDict):
    research_summary: str
    target_duration: int
    narrative_sections: List[ScriptSection]
    final_json_script: str

# --- Helpers ---
def get_accent_color(str_val: str):
    colors = ['#58a6ff', '#7ee787', '#f0883e', '#d2a8ff', '#ff7b72', '#ffa657']
    hash_val = 0
    for i in range(len(str_val)):
        hash_val = ord(str_val[i]) + ((hash_val << 5) - hash_val)
    return colors[abs(hash_val) % len(colors)]

# --- Agent Node Definitions ---

def narrative_planner(state: ScripterState):
    """
    Step 1: Outlines the video using aggressive, high-opinion Narrative Archetypes.
    """
    print("--- SCRIPTER: SELECTING BESPOKE ARCHETYPE ---")
    import random
    
    # Extract tools from research_summary
    tools = [line.replace("## ", "").strip() for line in state["research_summary"].split("\n") if line.startswith("## ")]
    tool_name = tools[0] if tools else "New AI Agentic Workflows"
    
    # ... (archetypes and selected logic remains same)

    # Define Archetypes with aggressive, high-opinion technical language
    archetypes = [
        {
            "name": "The System Implementer",
            "hook_text": f"Stop theorizing about {tool_name}. Most developers are stuck in the chat interface, but today we're deploying it into a production-ready, enterprise-grade environment. If you're not building real infrastructure, you're just playing with toys. We are here to architect defensive moats, and that starts with a clean, programmatic deployment of the {tool_name} stack.",
            "hook_cue": "terminal_execution_zoom",
            "blueprint_text": f"Architecture is nothing without execution. We're wiring {tool_name} into a multi-agent state machine that handles 1,000 concurrent requests per minute with near-zero latency. This isn't just a script; it's a modular engine built for scalability. We use a LangGraph-driven orchestrator to manage state across dozens of nodes, ensuring that {tool_name} remains stable even under extreme load. This is the blueprint for sovereign technical authority.",
            "blueprint_cue": "meta_stack_reveal",
            "deep_dive_text": f"Now, let's get into the actual setup. The secret is in the orchestration layer. We're going to clone the repository, initialize our environment, and spin up the docker containers. By containerizing {tool_name} and using an asynchronous logic bridge, we eliminate the common bottlenecks found in standard, manual setups. Watch the terminal as we initialize the logic-bridge and verify the connection. This is where the theory becomes a live-fire system.",
            "deep_dive_cue": "terminal_execution_zoom"
        },
        {
            "name": "The Technical Provocateur",
            "hook_text": f"Stop using {tool_name} like a hobbyist. Most engineers are just burning tokens, but we're architecting defensive moats around this stack.",
            "hook_cue": "terminal_execution_zoom",
            "blueprint_text": f"The logic in {tool_name} is only as good as the state-machine driving it. We've built a headless audit node to ensure 99% logic stability.",
            "blueprint_cue": "performance_gauge",
            "deep_dive_text": f"Generic prompts are a security risk and a cost center. We're replacing natural language with structured schema validation.",
            "deep_dive_cue": "metric_dashboard"
        },
        {
            "name": "The Minimalist Architect",
            "hook_text": f"One agent. Zero bloat. We deconstructed {tool_name} and stripped out the marketing hype. This is pure, unadulterated system logic.",
            "hook_cue": "metric_dashboard",
            "blueprint_text": f"We reduced the {tool_name} overhead by 60%. No complex UIs, no chat bubbles. Just raw ROI at scale.",
            "blueprint_cue": "terminal_execution_zoom",
            "deep_dive_text": "By stripping the stack to its bare essentials, we've achieved sub-100ms response times for the entire agentic loop.",
            "deep_dive_cue": "performance_gauge"
        }
    ]
    
    # Selection logic: Prefer Implementer if specified, else random
    selected = archetypes[0] # Default to the new Implementer for this session
    
    # FORCE VAULT REVEAL for internal data
    if "META-STACK" in state["research_summary"]:
        selected = next((a for a in archetypes if a["name"] == "The Vault Reveal"), archetypes[0])
    
    print(f"Selected Archetype: {selected['name']}")
    
    # Generate visual data based on cues
    def get_data(cue):
        if cue == "metric_dashboard":
            return {
                "target": tool_name,
                "latency": random.randint(200, 800),
                "roi": random.randint(60, 95),
                "throughput": random.randint(5, 18),
                "layout": "split"
            }
        elif cue == "performance_gauge":
            return {
                "target": tool_name,
                "value": random.randint(40, 98),
                "color": get_accent_color(tool_name),
                "layout": "centered"
            }
        elif cue == "meta_stack_reveal":
            return {"target": "VAULT_INFRASTRUCTURE", "layout": "centered"}
        elif cue == "mermaid_diagram_reveal":
            return {"central_node": tool_name.upper(), "layout": "centered"}
        else:
            return {"target": tool_name, "layout": "split"}

    state["narrative_sections"] = [
        {
            "section_name": "The Hook",
            "text": selected["hook_text"],
            "visual_cue": selected["hook_cue"],
            "visual_data": get_data(selected["hook_cue"]),
            "duration_estimate": 20
        },
        {
            "section_name": "The Blueprint",
            "text": selected["blueprint_text"],
            "visual_cue": selected["blueprint_cue"],
            "visual_data": get_data(selected["blueprint_cue"]),
            "duration_estimate": 40
        },
        {
            "section_name": "Technical Setup",
            "text": selected["deep_dive_text"],
            "visual_cue": selected["deep_dive_cue"],
            "visual_data": get_data(selected["deep_dive_cue"]),
            "duration_estimate": 40
        },
        {
            "section_name": "The Outro",
            "text": "Join the Agentic.Arch network to access the full deployment blueprints. Stop watching. Start building.",
            "visual_cue": "terminal_execution_zoom",
            "visual_data": {"target": "VAULT_FINALIZED", "layout": "centered"},
            "duration_estimate": 20
        }
    ]
    return state

def retention_optimizer(state: ScripterState):
    """
    Step 2: Adds closing CTAs and final re-engagement hooks.
    """
    print("--- SCRIPTER: OPTIMIZING FINAL RETENTION ---")
    import random
    
    ctas = [
        " Subscribe to build the full autonomous department.",
        " Clone the repo below to run this sandbox yourself.",
        " Comment 'ARCHITECT' if you want the private vault access.",
        " In the next build, we're giving this agent 'Hands'. Don't miss it."
    ]
    
    # Append a unique CTA to the very end
    state["narrative_sections"][-1]["text"] += random.choice(ctas)
    return state

def script_compiler(state: ScripterState):
    """
    Step 3: Compiles everything into a machine-readable JSON for Remotion/ElevenLabs.
    """
    print("--- SCRIPTER: COMPILING FINAL SCRIPT ---")
    state["final_json_script"] = json.dumps(state["narrative_sections"], indent=2)
    return state

# --- Graph Construction ---

workflow = StateGraph(ScripterState)

workflow.add_node("planner", narrative_planner)
workflow.add_node("optimizer", retention_optimizer)
workflow.add_node("compiler", script_compiler)

workflow.set_entry_point("planner")
workflow.add_edge("planner", "optimizer")
workflow.add_edge("optimizer", "compiler")
workflow.add_edge("compiler", END)

app = workflow.compile()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Agentic.Arch Scripter Agent")
    parser.add_argument("--in_path", type=str, default="data/scout_research.json", help="Path to research JSON")
    parser.add_argument("--out_path", type=str, default="data/final_video_script.json", help="Path to save compiled script")
    args = parser.parse_args()

    print(f"Agentic.Arch Scripter Agent Initialized. Reading from: {args.in_path}")
    
    # Load research from Scout
    research_summary = "General AI Agents" # Fallback
    try:
        with open(args.in_path, "r") as f:
            data = json.load(f)
            research_summary = data.get("research_summary", research_summary)
            print("Successfully loaded research data.")
    except Exception as e:
        print(f"Using fallback research: {e}")

    initial_state = {
        "research_summary": research_summary,
        "target_duration": 900,
        "narrative_sections": [],
        "final_json_script": ""
    }
    
    final_state = app.invoke(initial_state)
    print("\n--- SCRIPTER OUTPUT: VIDEO SCRIPT COMPILED ---")
    
    # Save to dynamic out_path
    os.makedirs(os.path.dirname(args.out_path), exist_ok=True)
    with open(args.out_path, "w") as f:
        f.write(final_state["final_json_script"])
        
    print(f"Script saved to: {args.out_path}")

