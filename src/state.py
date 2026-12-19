from typing import TypedDict


class AgentState(TypedDict, total=False):
    job_input: str
    job_text: str
    company_name: str
    job_summary: dict
    company_news: list[dict]
    matched_projects: list[dict]
    draft_email: str
    critique_score: int
    critique_feedback: str
    revision_count: int