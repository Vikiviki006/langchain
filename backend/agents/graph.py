from langgraph.graph import StateGraph, END
from backend.agents.state import AgentState
from backend.agents.nodes.researcher import researcher_node
from backend.agents.nodes.reviewer import reviewer_node
from backend.agents.nodes.writer import writer_node
from typing import Literal

def reviewer_router(state: AgentState) -> Literal["researcher", "writer"]:
    messages = state.get("messages", [])
    if messages:
        last_message = messages[-1].content.strip().upper()
        if "COMPLETE" in last_message:
            return "writer"
        
    if state.get("revision_count", 0) >= 3:
        return "writer"
    return "researcher"

def create_research_graph():
    workflow = StateGraph(AgentState)
    workflow.add_node("researcher", researcher_node)
    workflow.add_node("reviewer", reviewer_node)
    workflow.add_node("writer", writer_node)

    workflow.set_entry_point("researcher")

    workflow.add_edge("researcher", "reviewer")
    workflow.add_conditional_edges(
        "reviewer",
        reviewer_router,
        {
            "researcher": "researcher",
            "writer": "writer"
        }
    )
    workflow.add_edge("writer", END)

    return workflow.compile()
