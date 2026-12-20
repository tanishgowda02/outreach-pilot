from langgraph.graph import END, START, StateGraph

from src.nodes import (
    draft_and_critique_node,
    extract_job_node,
    match_resume_node,
    research_company_node,
)
from src.state import AgentState


def should_revise(state: AgentState) -> str:
    if state.get("critique_score", 0) < 8 and state.get("revision_count", 0) < 2:
        return "revise"
    return "done"


builder = StateGraph(AgentState)

builder.add_node("extract_job", extract_job_node)
builder.add_node("research_company", research_company_node)
builder.add_node("match_resume", match_resume_node)
builder.add_node("draft_and_critique", draft_and_critique_node)

builder.add_edge(START, "extract_job")
builder.add_edge("extract_job", "research_company")
builder.add_edge("research_company", "match_resume")
builder.add_edge("match_resume", "draft_and_critique")

builder.add_conditional_edges(
    "draft_and_critique",
    should_revise,
    {
        "revise": "draft_and_critique",
        "done": END,
    },
)

app_graph = builder.compile()