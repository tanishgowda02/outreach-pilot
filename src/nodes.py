import json
import os
import requests
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from tavily import TavilyClient

from src.schemas import JobSummary, ResumeMatchResult, OutreachCritique
from src.state import AgentState

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.2,
)
tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


def extract_job_node(state: AgentState) -> dict:
    raw_input = state["job_input"].strip()

    # If the user pasted a URL, fetch clean text using Jina Reader
    if raw_input.startswith("http"):
        resp = requests.get(f"https://r.jina.ai/{raw_input}", timeout=20)
        job_text = resp.text[:6000]
    else:
        job_text = raw_input

    structured_llm = llm.with_structured_output(JobSummary)
    summary = structured_llm.invoke(
        f"Extract the company name, role title, required skills, and key engineering "
        f"pain points from this job posting:\n\n{job_text}"
    )

    return {
        "job_text": job_text,
        "company_name": summary.company_name,
        "job_summary": summary.model_dump(),
    }

def research_company_node(state: AgentState) -> dict:
    company = state["company_name"]
    query = f"{company} recent product updates OR engineering news"

    response = tavily.search(query=query, max_results=3)

    news_items = []
    for item in response.get("results", []):
        news_items.append({
            "title": item.get("title", ""),
            "url": item.get("url", ""),
            "content": item.get("content", "")[:400],
        })

    return {"company_news": news_items}

def match_resume_node(state: AgentState) -> dict:
    with open("data/my_resume.json", "r", encoding="utf-8") as f:
        resume_data = json.load(f)

    structured_llm = llm.with_structured_output(ResumeMatchResult)
    result = structured_llm.invoke(
        f"Match the candidate's projects from this resume JSON to the job summary "
        f"and company news. Return only real project names from the resume.\n\n"
        f"Resume:\n{json.dumps(resume_data)}\n\n"
        f"Job Summary:\n{json.dumps(state.get('job_summary', {}))}\n\n"
        f"Company News:\n{json.dumps(state.get('company_news', []))}"
    )

    return {
        "matched_projects": [m.model_dump() for m in result.matches]
    }

def draft_and_critique_node(state: AgentState) -> dict:
    revision = state.get("revision_count", 0)
    prev_feedback = state.get("critique_feedback", "")
    sources = [n.get("url", "") for n in state.get("company_news", []) if n.get("url")]

    draft_prompt = (
        "Write a concise cold outreach email (under 150 words) for an entry-level AI Engineer role.\n"
        "Rules: Use ONLY facts from the provided job summary, company news, and matched projects. "
        "Avoid generic clichés, and cite at least one source URL if available.\n\n"
        f"Job Summary: {json.dumps(state.get('job_summary', {}))}\n"
        f"Company News: {json.dumps(state.get('company_news', []))}\n"
        f"Matched Projects: {json.dumps(state.get('matched_projects', []))}\n"
        f"Sources: {sources}\n"
    )
    if prev_feedback:
        draft_prompt += f"\nPrevious Critique Feedback to fix: {prev_feedback}\n"

    raw_content = llm.invoke(draft_prompt).content
    if isinstance(raw_content, list):
        draft_email = "".join(
            part.get("text", "") if isinstance(part, dict) else str(part)
            for part in raw_content
        ).strip()
    else:
        draft_email = str(raw_content).strip()

    critic_llm = llm.with_structured_output(OutreachCritique)
    critique = critic_llm.invoke(
        "Score this outreach email from 1 to 10 on conciseness (<150 words), no clichés, "
        "and grounding in the given sources. Set passed=True only if score >= 8.\n\n"
        f"Sources: {sources}\nDraft:\n{draft_email}"
    )

    return {
        "draft_email": draft_email,
        "critique_score": critique.score,
        "critique_feedback": critique.feedback,
        "revision_count": revision + 1,
    }