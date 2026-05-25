# Video #1 Blueprint: The Autonomous Research Department (Ep. 1)

## Meta Data
- **Working Title:** Building the Scout: An AI Agent that Out-Researches a Junior Analyst.
- **Core Concept:** Deploying a multi-agent system to monitor GitHub and Arxiv for asymmetric technical opportunities.
- **Unique Mechanism:** Live-Fire Sandbox showing the agent's reasoning traces in real-time.
- **Primary KPI:** Lead Magnet Opt-ins (Blueprint + Code).

## Technical Architecture (The Blueprint)
```mermaid
graph TD
    A[Start: Scout Agent] --> B{Source Monitor}
    B -->|API: GitHub| C[Trending Repos]
    B -->|API: Arxiv| D[New Papers]
    C --> E[Relevance Filter]
    D --> E
    E -->|High Signal| F[Deep Analysis Agent]
    F --> G[Technical Brief Generation]
    G --> H[End: Slack/Discord Webhook]
```

## Script Outline (Retention-Optimized)

### 0:00 - 0:30 | The "Live-Fire" Hook
- **Visual:** Terminal scroll of the Scout Agent finding a hidden gem on GitHub.
- **Audio:** "In the next 15 minutes, I'm going to show you how to build a system that finds technical Alpha before the market even knows it exists. No manual scrolling, no noise. Just pure, autonomous research."

### 0:30 - 3:00 | The Architecture Breakdown
- **Visual:** Dark-mode Mermaid diagram.
- **Audio:** "We aren't just building a scraper. We're building a multi-agent swarm. One node to monitor, one node to filter, and one node to synthesize. Here is the blueprint."

### 3:00 - 10:00 | The Build (Component 1 & 2)
- **Visual:** VS Code + Live Terminal.
- **Audio:** "We're using LangGraph for state management. Why? Because research isn't linear. It's iterative. Let's write the first node: The Source Monitor."

### 10:00 - 15:00 | The Pivot: Handling Noise
- **Visual:** Agent getting stuck on a generic "AI news" repo and filtering it out.
- **Audio:** "This is where most systems fail. They get flooded with junk. Here is how we use an LLM-based 'Relevance Filter' to protect our attention—and our token budget."

### 15:00 - 18:00 | The Live-Fire Run
- **Visual:** Sped-up execution. Watch the agent find 3 high-value papers and draft a brief.
- **Audio:** "Watch this. It's parsing 40 pages of research and extracting the only 3 things a CTO needs to know. Total cost? $0.12. Time saved? 4 hours."

### 18:00 - 20:00 | The CTA
- **Visual:** Link to the GitHub Repo.
- **Audio:** "The code for this entire build is in the repo below. In the next episode, we're giving this agent 'Hands' to actually execute on the research. Subscribe to build the full department."

## Visual Assets Needed
1.  **Code-Pans:** Programmatic zooms on the LangGraph state definition.
2.  **Logic-Gifs:** Animated arrows moving through the Mermaid diagram.
3.  **Terminal-Overlay:** Real-time token counter and agent status labels.
