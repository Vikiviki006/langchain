from backend.agents.graph import create_research_graph
from backend.schemas.research import ResearchRequest, ResearchResponse

def generate_research_report(request: ResearchRequest) -> ResearchResponse:
    app_graph = create_research_graph()
    initial_state = {
        "topic": request.topic,
        "messages": [],
        "research_data": "",
        "sources": [],
        "revision_count": 0,
        "final_report": ""
    }
    
    result_state = app_graph.invoke(initial_state)
    
    return ResearchResponse(
        report=result_state.get("final_report", "Report generation failed or returned empty."),
        sources=list(result_state.get("sources", []))
    )
