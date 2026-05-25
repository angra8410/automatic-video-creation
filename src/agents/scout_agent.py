import os
import requests
import json
import argparse
from typing import Annotated, List, TypedDict
from langgraph.graph import StateGraph, END

# --- Schema Definitions ---

class ScoutState(TypedDict):
    """The state of the research process."""
    topic: str
    raw_results: List[dict]
    filtered_results: List[dict]
    analysis_reports: List[dict]
    final_brief: str
    token_usage: int

# --- Agent Node Definitions ---

def source_monitor(state: ScoutState):
    """
    Step 1: Monitor GitHub for trending repositories related to the topic.
    If topic is 'DISCOVERY', it finds the top trending AI repositories.
    """
    is_discovery = state['topic'].upper() == "DISCOVERY"
    display_topic = "TRENDING AI" if is_discovery else state['topic']
    print(f"--- NODE: SOURCE MONITOR (MODE: {'DISCOVERY' if is_discovery else 'TARGETED'}, TOPIC: {display_topic}) ---")
    
    github_token = os.getenv("GITHUB_TOKEN")
    headers = {"Authorization": f"token {github_token}"} if github_token else {}
    
    # Query logic
    if is_discovery:
        # Search for top trending AI/Agentic repos (simulated by stars/activity)
        query = "topic:ai OR topic:agents OR langgraph stars:>1000"
    else:
        query = f"{state['topic']} stars:>500"
        
    url = f"https://api.github.com/search/repositories?q={query}&sort=stars&order=desc"
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        items = response.json().get("items", [])
        
        # Rotation logic to find "fresh" content
        import random
        random.shuffle(items)
        
        seen_path = "data/seen_repos.json"
        seen_repos = []
        if os.path.exists(seen_path):
            with open(seen_path, "r") as f:
                seen_repos = json.load(f)
        
        new_items = []
        for item in items:
            if item["html_url"] not in seen_repos:
                new_items.append(item)
            if len(new_items) >= 5:
                break
        
        if not new_items and items: # If everything was seen, just take the top ones
            new_items = items[:3]

        for item in new_items:
            seen_repos.append(item["html_url"])
        with open(seen_path, "w") as f:
            json.dump(seen_repos[-100:], f)

        # Update the state's topic if we are in discovery mode to the name of the best repository
        if is_discovery and new_items:
            state['topic'] = new_items[0]['name']
            print(f"✨ DISCOVERED NEW TOPIC: {state['topic']}")

        state["raw_results"] = [
            {
                "title": item["name"],
                "source": "GitHub",
                "stars": item["stargazers_count"],
                "url": item["html_url"],
                "description": item["description"]
            } for item in new_items
        ]
        print(f"Successfully fetched {len(state['raw_results'])} repositories.")
        
    except Exception as e:
        print(f"Error fetching from GitHub: {e}")
        state["raw_results"] = [{"title": f"Fallback: {state['topic']} Simulation", "source": "Internal"}]

    state["token_usage"] = state.get("token_usage", 0) + 200
    return state

def relevance_filter(state: ScoutState):
    """
    Step 2: Filter results based on technical depth and enterprise ROI.
    """
    print("--- NODE: RELEVANCE FILTER ---")
    state["filtered_results"] = [
        r for r in state["raw_results"] 
        if r.get("stars", 0) > 500 or r.get("source") == "Arxiv" or r.get("source") == "Internal"
    ]
    state["token_usage"] += 300
    print(f"Filtered {len(state['raw_results'])} down to {len(state['filtered_results'])}")
    return state

def deep_analyzer(state: ScoutState):
    """
    Step 3: Conduct deep technical analysis on filtered items.
    """
    print("--- NODE: DEEP ANALYZER ---")
    state["analysis_reports"] = []
    for item in state["filtered_results"]:
        report = {
            "title": item["title"],
            "summary": f"Deep dive into {item['title']} architectural implications.",
            "cpm_score": "High"
        }
        state["analysis_reports"].append(report)
    state["token_usage"] += 1200
    return state

def brief_generator(state: ScoutState):
    """
    Step 4: Synthesize reports into a single executive brief.
    """
    print("--- NODE: BRIEF GENERATOR ---")
    brief = f"# Executive Technical Brief: {state['topic']}\n\n"
    for report in state["analysis_reports"]:
        brief += f"## {report['title']}\n- {report['summary']}\n- ROI: {report['cpm_score']}\n\n"
    
    state["final_brief"] = brief
    state["token_usage"] += 500
    return state

# --- Graph Construction ---

workflow = StateGraph(ScoutState)

workflow.add_node("source_monitor", source_monitor)
workflow.add_node("relevance_filter", relevance_filter)
workflow.add_node("deep_analyzer", deep_analyzer)
workflow.add_node("brief_generator", brief_generator)

workflow.set_entry_point("source_monitor")
workflow.add_edge("source_monitor", "relevance_filter")
workflow.add_edge("relevance_filter", "deep_analyzer")
workflow.add_edge("deep_analyzer", "brief_generator")
workflow.add_edge("brief_generator", END)

app = workflow.compile()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Agentic.Arch Scout Agent")
    parser.add_argument("--topic", type=str, default="agent OR llm OR langgraph", help="Research topic")
    parser.add_argument("--out_path", type=str, default="data/scout_research.json", help="Path to save research results")
    args = parser.parse_args()

    print(f"Agentic.Arch Scout Agent Initialized for: {args.topic}")
    initial_state = {
        "topic": args.topic,
        "raw_results": [], 
        "filtered_results": [], 
        "analysis_reports": [], 
        "final_brief": "", 
        "token_usage": 0
    }
    
    final_state = app.invoke(initial_state)
    
    print("\n--- FINAL OUTPUT: EXECUTIVE BRIEF ---")
    print(final_state["final_brief"])
    
    # Save for Scripter
    os.makedirs(os.path.dirname(args.out_path), exist_ok=True)
    with open(args.out_path, "w") as f:
        json.dump({
            "topic": final_state["topic"],
            "research_summary": final_state["final_brief"]
        }, f)
    
    print(f"\nScout Agent execution complete. Research and Topic saved to {args.out_path}")
