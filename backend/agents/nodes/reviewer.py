from langchain_openai import ChatOpenAI
from backend.agents.state import AgentState
from backend.agents.prompts import reviewer_prompt

llm = ChatOpenAI(model="gpt-4o", temperature=0)

def reviewer_node(state: AgentState) -> AgentState:
    chain = reviewer_prompt | llm
    response = chain.invoke({"topic": state["topic"], "research_data": state.get("research_data", "")})
    return {"messages": [response]}
