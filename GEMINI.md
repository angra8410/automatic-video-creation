# GEMINI.md - Agentic.Arch Project Mandates

## Brand Identity: Agentic.Arch
- **Persona:** The System Architect. High-authority, technical, blueprint-focused, and operations-oriented.
- **Core Message:** "Engineering the future of autonomous work."
- **Visual Aesthetic:** Dark mode, high-contrast, terminal-centric, architectural diagrams (Mermaid.js/React Flow).
- **Tone:** Professional, direct, concise, and technical. Avoid "hype" and generic AI fluff.

## Strategic Constraints
- **Faceless Content Model:** Focus on technical authority over personal charisma.
- **Unique Mechanism:** The "Live-Fire" Sandbox (real-time execution of agentic workflows).
- **Content Pillars:** The Blueprint (How-to), The Benchmark (Performance), The Use Case (ROI).
- **Target Audience:** B2B Founders, CTOs, Operations Directors, and Technical Builders.

## Automation Principles
- **Dogfooding:** The content production system must be built using the same agentic principles it teaches.
- **Human-in-the-Loop:** Strategic approvals, code reviews, and final "taste" checks remain human-led.
- **Modularity:** All agents must be built as modular LangGraph nodes for easy reconfiguration.
- **Data-Driven:** Every content decision must be backed by "The Scout" agent's market analysis.

## Technical Stack
- **Languages:** Python (Primary), TypeScript/React (for Visuals).
- **Orchestration:** LangGraph, CrewAI.
- **APIs:** OpenAI, Anthropic, ElevenLabs, YouTube Data API, LinkedIn API.
- **Infrastructure:** GitHub Actions for CI/CD content pipelines.

## Repository Structure
- `src/agents/`: Individual LangGraph/CrewAI agent definitions.
- `src/content_engine/`: Scripts for script generation, repurposing, and distribution.
- `docs/brand_guidelines/`: Visual and narrative style guides.
- `research/`: Market data, keyword analysis, and topic briefs.
- `data/`: Temporary storage for agent execution logs and telemetry.
- `scripts/`: Utility scripts for environment setup and maintenance.
