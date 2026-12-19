import json
import os
import requests
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from tavily import TavilyClient

from src.schemas import JobSummary, ResumeMatchResult, OutreachCritique
from src.state import AgentState

load_dotenv()

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.2)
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