# OutreachPilot

An autonomous, source-grounded AI job research and cold outreach agent built with **LangGraph**, **Gemini**, **Tavily**, and **Streamlit**.

**Live Demo:** https://outreach-pilot.streamlit.app

## Problem Statement

Applying to engineering roles with generic, copy-pasted cold emails gets ignored—and manually researching each company, mapping the right projects from your resume, and keeping the email concise takes too much time per application. On the other hand, asking a raw LLM to "write a cold email" often produces fluffy clichés or hallucinated company details.

## Why I Built It (Design Approach)

Instead of a single prompt, I built **OutreachPilot** as a stateful 4-node agent workflow where each step has a strict contract:
- **Structured Extraction:** Pulls clean role, company, and skill data using Pydantic v2 schemas instead of passing raw text around.
- **Live Grounding:** Searches the web via Tavily so outreach hooks are backed by real, clickable sources.
- **Targeted Matching:** Reads candidate projects from `data/my_resume.json` and maps only the most relevant work to the role.
- **Self-Critique Loop:** Scores the draft on conciseness (<150 words), clichés, and source grounding—looping back to revise if it scores below 8/10.

## Tech Stack

- **Orchestration:** LangGraph (`StateGraph` + conditional revision loop)
- **LLM & Structured Outputs:** Google Gemini (`langchain-google-genai`) + Pydantic v2
- **Web Research:** Tavily API (`tavily-python`)
- **Frontend UI:** Streamlit (custom light-mode "Flight Deck" layout + collapsible JSON state inspector)
- **Runtime:** Python 3.12+

## Architecture

```text
job_input (URL or pasted JD)
        │
        ▼
  [extract_job]  ──► Pydantic JobSummary (company, role, skills, pain points)
        │
        ▼
[research_company] ──► Tavily web search results (titles, snippets, URLs)
        │
        ▼
  [match_resume]   ──► Matches data/my_resume.json projects to role
        │
        ▼
[draft_and_critique] ──► Drafts email + OutreachCritique score (target >= 8/10)
        │
        ├── score < 8 & revisions < max ──► loops back to draft/revise
        ▼
   Final State ──► CLI (app.py) or Flight Deck UI (streamlit_app.py)
```

## Project Structure

```text
outreach_pilot/
├── app.py               # CLI entry point
├── streamlit_app.py       # Flight Deck Streamlit UI + JSON state inspector
├── requirements.txt       # Python dependencies for deployment
├── data/
│   └── my_resume.json     # Candidate projects & background
└── src/
    ├── graph.py           # LangGraph workflow & conditional critique edge
    ├── nodes.py           # 4 pipeline nodes + Gemini list-content normalization
    ├── schemas.py         # Pydantic v2 contracts
    └── state.py           # AgentState TypedDict
```

## Local Setup

1. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Add API keys to `.env` (never commit `.env`):
   ```env
   GEMINI_API_KEY=your_gemini_key
   TAVILY_API_KEY=your_tavily_key
   ```
4. Run locally:
   ```bash
   python3 app.py                  # CLI run
   streamlit run streamlit_app.py  # Web UI
   ```

## Test Results (Observed Runs)

- **CLI smoke test (Acme AI):** Completed all 4 nodes; matched `CiteGuard` and `OutreachPilot`; scored **9/10** in **1** revision.
- **UI URL test (Naukri link):** Completed end-to-end (**9/10**, **2** revisions, **114/150** words), though company extraction defaulted to `Naukri` due to job-board wrapper text.
- **UI pasted-JD test (Pragyan AI):** Extracted **Pragyan Ai** accurately; scored **9/10** in **1** revision (**136/150** words) with clickable source links and JSON state inspection.

## Known Caveats & Next Steps

- **No programmatic grounding/length guard yet:** Prompts and the critic enforce conciseness and citations rather than deterministic URL-allowlist or word-count assertions.
- **Scraped job boards can be noisy:** Pasting the JD is currently more reliable than URL scraping on wrapped job portals.
- **Draft placeholders:** Sign-offs may still emit `[Your Name]` / `[Your Contact Information]` until profile injection is added.
- **Planned:** Multi-resume profile switching and automated evals (`evals/`).