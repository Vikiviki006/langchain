from typing import Sequence, TypedDict, Annotated
import operator
from langchain_core.messages import BaseMessage

class AgentState(TypedDict):
    topic: str
    messages: Annotated[Sequence[BaseMessage], operator.add]
    research_data: str
    sources: list[str]
    revision_count: int
    final_report: str
