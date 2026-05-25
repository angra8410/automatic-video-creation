import os
import json
import argparse
from typing import List, TypedDict
from langgraph.graph import StateGraph, END

# --- Schema Definitions ---
# ... (DistributionState remains same)

class DistributionState(TypedDict):
    video_script: List[dict]
    research_context: str
    yt_metadata: dict
    linkedin_post: str
    x_thread: List[str]

# --- Agent Node Definitions ---

def yt_strategist(state: DistributionState):
    """
    Generates SEO-optimized YouTube titles and descriptions with variety.
    """
    print("--- DISTRIBUTION: GENERATING YOUTUBE METADATA ---")
    import random
    
    tools = [line.replace("## ", "").strip() for line in state["research_context"].split("\n") if line.startswith("## ")]
    tool_list_str = ", ".join(tools[:3]) if tools else "New AI Agents"
    top_tool = tools[0] if tools else "Agentic Workflows"

    archetypes = [
        {
            "titles": [f"Why {top_tool} is the Future of Multi-Agent Systems", f"Deep Dive: {top_tool} Architecture"],
            "desc": f"We're deconstructing {top_tool} to understand the engineering behind the autonomy."
        },
        {
            "titles": [f"Benchmarking {top_tool} vs. The Industry", f"Is {top_tool} Actually Faster?"],
            "desc": f"Hard metrics for {top_tool}. We look at latency and token ROI."
        }
    ]
    
    selected = random.choice(archetypes)

    state["yt_metadata"] = {
        "titles": selected["titles"],
        "description": (
            f"{selected['desc']}\n\n"
            f"Tools Analyzed: {tool_list_str}\n\n"
            "Key Technical Pillars:\n"
            "- Programmatic Research\n"
            "- Multi-Agent Consensus\n"
            "- Logic Trace Auditing\n\n"
            "Source Code: [LINK]"
        )
    }
    return state

def linkedin_authority(state: DistributionState):
    """
    Drafts varied LinkedIn posts using high-authority archetypes.
    """
    print("--- DISTRIBUTION: DRAFTING DYNAMIC LINKEDIN POST ---")
    import random
    
    tools = [line.replace("## ", "").strip() for line in state["research_context"].split("\n") if line.startswith("## ")]
    top_tool = tools[0] if tools else "Agentic Workflows"

    posts = [
        f"Stop chasing 'AI Hacks.' Start building systems.\n\nOur latest scan just identified {top_tool} as a high-signal architectural shift.\n\nKey Insight: Architecture > Prompts.\n\nWatch the teardown below. 👇",
        f"If you aren't benchmarking your agents, you're just guessing.\n\nWe put {top_tool} through our load-test harness. The results reveal exactly where current LLM orchestration breaks.\n\nData-driven breakdown in the video. 👇",
        f"Headless production is here.\n\nWe built a multi-agent swarm that discovered, analyzed, and synthesized this teardown of {top_tool} in 60 seconds.\n\nThe future of work is programmatic. Video execution below. 👇"
    ]

    state["linkedin_post"] = random.choice(posts) + f"\n\n#AIAgents #{top_tool.replace(' ', '')} #SystemArchitecture #Automation"
    return state

def distribution_compiler(state: DistributionState):
    """
    Saves all distribution assets to a JSON file.
    """
    print("--- DISTRIBUTION: COMPILING ASSETS ---")
    return state # Just return the state, we save in __main__

# --- Graph Construction ---

workflow = StateGraph(DistributionState)

workflow.add_node("yt_strategist", yt_strategist)
workflow.add_node("linkedin_authority", linkedin_authority)
workflow.add_node("compiler", distribution_compiler)

workflow.set_entry_point("yt_strategist")
workflow.add_edge("yt_strategist", "linkedin_authority")
workflow.add_edge("linkedin_authority", "compiler")
workflow.add_edge("compiler", END)

app = workflow.compile()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Agentic.Arch Distribution Agent")
    parser.add_argument("--in_research", type=str, default="data/scout_research.json", help="Path to research JSON")
    parser.add_argument("--in_script", type=str, default="data/final_video_script.json", help="Path to script JSON")
    parser.add_argument("--out_path", type=str, default="data/distribution_package.json", help="Path to save distribution package")
    args = parser.parse_args()

    print(f"Agentic.Arch Distribution Agent Initialized. Outputting to: {args.out_path}")
    
    # Load script and research for context
    research_summary = ""
    try:
        with open(args.in_research, "r") as f:
            research_data = json.load(f)
            research_summary = research_data.get("research_summary", "")
            print("Successfully loaded research summary.")
    except Exception as e:
        print(f"Error loading research: {e}")

    script = []
    try:
        with open(args.in_script, "r") as f:
            script = json.load(f)
            print("Successfully loaded script.")
    except Exception as e:
        print(f"Error loading script: {e}")

    initial_state = {
        "video_script": script,
        "research_context": research_summary,
        "yt_metadata": {},
        "linkedin_post": "",
        "x_thread": []
    }
    
    final_state = app.invoke(initial_state)
    
    output = {
        "youtube": final_state["yt_metadata"],
        "linkedin": final_state["linkedin_post"]
    }
    
    os.makedirs(os.path.dirname(args.out_path), exist_ok=True)
    with open(args.out_path, "w") as f:
        json.dump(output, f, indent=2)
        
    print(f"\n✅ Distribution assets generated in: {args.out_path}")

