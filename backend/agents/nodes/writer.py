from langchain_openai import ChatOpenAI
from backend.agents.state import AgentState
from backend.agents.prompts import writer_prompt

llm = ChatOpenAI(model="gpt-4o", temperature=0)

def writer_node(state: AgentState) -> AgentState:
    chain = writer_prompt | llm
    response = chain.invoke({"topic": state["topic"], "research_data": state.get("research_data", "")})
    return {"final_report": response.content}
