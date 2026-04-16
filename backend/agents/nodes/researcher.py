from langchain_community.tools.tavily_search import TavilySearchResults
from backend.agents.state import AgentState

search_tool = TavilySearchResults(max_results=3)

def researcher_node(state: AgentState) -> AgentState:
    topic = state["topic"]
    revision_count = state.get("revision_count", 0)
    
    search_query = topic if revision_count == 0 else f"{topic} (more details)"
    
    try:
        results = search_tool.invoke({"query": search_query})
        
        new_data = []
        new_sources = list(state.get("sources", []))
        
        if isinstance(results, list):
            for res in results:
                new_data.append(res.get("content", ""))
                url = res.get("url")
                if url and url not in new_sources:
                    new_sources.append(url)
                    
        combined_data = state.get("research_data", "") + "\n\n" + "\n".join(new_data)
        
        return {
            "research_data": combined_data.strip(),
            "sources": new_sources,
            "revision_count": revision_count + 1
        }
    except Exception as e:
        return {
            "research_data": state.get("research_data", "") + f"\nError during search: {e}",
            "revision_count": revision_count + 1
        }
