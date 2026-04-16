from langchain_core.prompts import ChatPromptTemplate

reviewer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a reviewer. Check if the provided research data comprehensively covers the given topic. Reply strictly with 'COMPLETE' if it is sufficient, or 'INCOMPLETE' if there are significant gaps."),
    ("human", "Topic: {topic}\n\nResearch Data:\n{research_data}")
])

writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert technical writer. Write a comprehensive Markdown report based on the provided research data. Include a clear title, structured headings, and bullet points where applicable. Do not just output the raw data."),
    ("human", "Topic: {topic}\n\nResearch Data:\n{research_data}")
])
