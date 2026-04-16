import os

def create_files(base_dir, file_dict):
    for rel_path, content in file_dict.items():
        path = os.path.join(base_dir, rel_path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content.strip() + "\n")

backend_files = {
    "__init__.py": "",
    "main.py": """
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.routers import research

app = FastAPI(title="Autonomous Research Engine", version="2.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(research.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
""",
    "schemas/__init__.py": "",
    "schemas/research.py": """
from pydantic import BaseModel

class ResearchRequest(BaseModel):
    topic: str

class ResearchResponse(BaseModel):
    report: str
    sources: list[str]
""",
    "routers/__init__.py": "",
    "routers/research.py": """
from fastapi import APIRouter
from backend.schemas.research import ResearchRequest, ResearchResponse
from backend.controllers.research import generate_research_report

router = APIRouter(prefix="/api/research", tags=["research"])

@router.post("/", response_model=ResearchResponse)
async def research_endpoint(request: ResearchRequest):
    return generate_research_report(request)
""",
    "controllers/__init__.py": "",
    "controllers/research.py": """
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
""",
    "agents/__init__.py": "",
    "agents/state.py": """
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
""",
    "agents/prompts.py": """
from langchain_core.prompts import ChatPromptTemplate

reviewer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a reviewer. Check if the provided research data comprehensively covers the given topic. Reply strictly with 'COMPLETE' if it is sufficient, or 'INCOMPLETE' if there are significant gaps."),
    ("human", "Topic: {topic}\\n\\nResearch Data:\\n{research_data}")
])

writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert technical writer. Write a comprehensive Markdown report based on the provided research data. Include a clear title, structured headings, and bullet points where applicable. Do not just output the raw data."),
    ("human", "Topic: {topic}\\n\\nResearch Data:\\n{research_data}")
])
""",
    "agents/graph.py": """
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
""",
    "agents/nodes/__init__.py": "",
    "agents/nodes/researcher.py": """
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
                    
        combined_data = state.get("research_data", "") + "\\n\\n" + "\\n".join(new_data)
        
        return {
            "research_data": combined_data.strip(),
            "sources": new_sources,
            "revision_count": revision_count + 1
        }
    except Exception as e:
        return {
            "research_data": state.get("research_data", "") + f"\\nError during search: {e}",
            "revision_count": revision_count + 1
        }
""",
    "agents/nodes/reviewer.py": """
from langchain_openai import ChatOpenAI
from backend.agents.state import AgentState
from backend.agents.prompts import reviewer_prompt

llm = ChatOpenAI(model="gpt-4o", temperature=0)

def reviewer_node(state: AgentState) -> AgentState:
    chain = reviewer_prompt | llm
    response = chain.invoke({"topic": state["topic"], "research_data": state.get("research_data", "")})
    return {"messages": [response]}
""",
    "agents/nodes/writer.py": """
from langchain_openai import ChatOpenAI
from backend.agents.state import AgentState
from backend.agents.prompts import writer_prompt

llm = ChatOpenAI(model="gpt-4o", temperature=0)

def writer_node(state: AgentState) -> AgentState:
    chain = writer_prompt | llm
    response = chain.invoke({"topic": state["topic"], "research_data": state.get("research_data", "")})
    return {"final_report": response.content}
"""
}

frontend_files = {
    "tailwind.config.js": """
/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {},
  },
  plugins: [
    require('@tailwindcss/typography'),
  ],
}
""",
    "postcss.config.js": """
export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}
""",
    "src/index.css": """
@tailwind base;
@tailwind components;
@tailwind utilities;

body {
  @apply bg-neutral-950 text-neutral-100;
}
""",
    "src/App.jsx": """
import React, { useState } from 'react';
import axios from 'axios';
import SearchBar from './components/SearchBar';
import ProgressIndicator from './components/ProgressIndicator';
import ResearchResult from './components/ResearchResult';

function App() {
  const [topic, setTopic] = useState('');
  const [isProcessing, setIsProcessing] = useState(false);
  const [report, setReport] = useState(null);
  const [sources, setSources] = useState([]);
  const [progressStatus, setProgressStatus] = useState('');

  const progressMessages = [
    'Researcher is gathering data from the web...',
    'Reviewer is verifying the extracted information...',
    'Reviewer detected gaps, Researcher is doing a deep dive...',
    'Reviewer is finalizing verification...',
    'Writer is compiling the final markdown report...'
  ];

  const handleSearch = async (e) => {
    e.preventDefault();
    if (!topic.trim()) return;

    setIsProcessing(true);
    setReport(null);
    setSources([]);
    setProgressStatus(progressMessages[0]);

    let step = 0;
    const progressInterval = setInterval(() => {
      step++;
      if (step < progressMessages.length) {
        setProgressStatus(progressMessages[step]);
      }
    }, 10000);

    try {
      const response = await axios.post('http://localhost:8000/api/research/', { topic });
      setReport(response.data.report);
      setSources(response.data.sources);
    } catch (error) {
      console.error('Error fetching research:', error);
      setReport('An error occurred while generating the report. Please ensure the backend is running and valid API keys are provided.');
    } finally {
      clearInterval(progressInterval);
      setIsProcessing(false);
      setProgressStatus('');
    }
  };

  return (
    <div className="min-h-screen p-8 font-sans transition-colors duration-300">
      <div className="max-w-4xl mx-auto space-y-8">
        
        <div className="text-center space-y-4 pt-12 pb-8">
          <h1 className="text-4xl md:text-5xl font-extrabold tracking-tight bg-gradient-to-r from-blue-400 via-indigo-400 to-purple-500 bg-clip-text text-transparent drop-shadow-sm">
            Autonomous Research Engine
          </h1>
          <p className="text-neutral-400 text-lg md:text-xl max-w-2xl mx-auto font-light">
            Enter a topic, and our multi-agent system will gather, review, and synthesize a comprehensive report for you.
          </p>
        </div>

        <SearchBar 
          topic={topic} 
          setTopic={setTopic} 
          isProcessing={isProcessing} 
          handleSearch={handleSearch} 
        />

        {isProcessing && <ProgressIndicator progressStatus={progressStatus} />}

        {report && !isProcessing && (
          <ResearchResult report={report} sources={sources} />
        )}
      </div>
    </div>
  );
}

export default App;
""",
    "src/components/SearchBar.jsx": """
import React from 'react';
import { Search } from 'lucide-react';

const SearchBar = ({ topic, setTopic, isProcessing, handleSearch }) => {
  return (
    <form onSubmit={handleSearch} className="relative group max-w-3xl mx-auto">
      <div className="absolute inset-y-0 left-0 pl-5 flex items-center pointer-events-none">
        <Search className="h-6 w-6 text-neutral-500 group-focus-within:text-indigo-400 transition-colors duration-300" />
      </div>
      <input
        type="text"
        className="w-full bg-neutral-900/80 backdrop-blur-sm border border-neutral-800 focus:border-indigo-500/50 rounded-2xl py-5 pl-14 pr-36 text-white placeholder-neutral-500 shadow-2xl focus:ring-4 focus:ring-indigo-500/10 focus:outline-none transition-all duration-300 text-lg"
        placeholder="E.g., The latest advancements in Solid State Batteries..."
        value={topic}
        onChange={(e) => setTopic(e.target.value)}
        disabled={isProcessing}
      />
      <button
        type="submit"
        disabled={isProcessing || !topic.trim()}
        className="absolute right-3 top-3 bottom-3 bg-indigo-600 hover:bg-indigo-500 text-white px-6 rounded-xl font-medium transition-all duration-300 disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2 shadow-lg shadow-indigo-500/20"
      >
        {isProcessing ? 'Processing...' : 'Research'}
      </button>
    </form>
  );
};

export default SearchBar;
""",
    "src/components/ProgressIndicator.jsx": """
import React from 'react';
import { Loader2 } from 'lucide-react';

const ProgressIndicator = ({ progressStatus }) => {
  return (
    <div className="max-w-3xl mx-auto bg-neutral-900/50 rounded-2xl p-10 flex flex-col items-center justify-center space-y-6 shadow-2xl border border-neutral-800/50 backdrop-blur-sm animate-pulse">
      <div className="relative">
        <div className="absolute -inset-1 bg-gradient-to-r from-blue-500 to-indigo-500 rounded-full blur opacity-40 animate-spin"></div>
        <Loader2 className="relative h-12 w-12 text-indigo-400 animate-spin" />
      </div>
      <div className="text-2xl font-semibold text-neutral-200 tracking-tight">Agents at Work</div>
      <div className="flex items-center gap-3 bg-neutral-950/50 px-6 py-3 rounded-full border border-neutral-800">
        <span className="relative flex h-3 w-3">
          <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-indigo-400 opacity-75"></span>
          <span className="relative inline-flex rounded-full h-3 w-3 bg-indigo-500"></span>
        </span>
        <p className="text-neutral-300 font-medium">{progressStatus}</p>
      </div>
    </div>
  );
};

export default ProgressIndicator;
""",
    "src/components/ResearchResult.jsx": """
import React from 'react';
import ReactMarkdown from 'react-markdown';
import { FileText, Link as LinkIcon, CheckCircle2 } from 'lucide-react';

const ResearchResult = ({ report, sources }) => {
  return (
    <div className="max-w-4xl mx-auto space-y-8 animate-in slide-in-from-bottom-8 fade-in duration-1000 fill-mode-both">
      <div className="bg-neutral-900/80 backdrop-blur-md border border-neutral-800 rounded-2xl p-8 md:p-12 shadow-2xl overflow-hidden relative">
        <div className="absolute top-0 left-0 w-full h-1 bg-gradient-to-r from-blue-500 via-indigo-500 to-purple-500"></div>
        <div className="flex items-center gap-4 mb-8 pb-8 border-b border-neutral-800">
          <div className="p-3 bg-indigo-500/10 rounded-xl">
            <FileText className="h-7 w-7 text-indigo-400" />
          </div>
          <h2 className="text-3xl font-bold tracking-tight text-white">Research Report</h2>
        </div>
        <div className="prose prose-invert prose-indigo prose-lg max-w-none text-neutral-300 prose-headings:text-white prose-a:text-indigo-400 hover:prose-a:text-indigo-300 prose-strong:text-white prose-code:text-indigo-300">
          <ReactMarkdown>{report}</ReactMarkdown>
        </div>
      </div>

      {sources && sources.length > 0 && (
        <div className="bg-neutral-900/80 backdrop-blur-md border border-neutral-800 rounded-2xl p-8 md:p-12 shadow-2xl">
          <div className="flex items-center gap-4 mb-8 pb-8 border-b border-neutral-800">
            <div className="p-3 bg-purple-500/10 rounded-xl">
              <LinkIcon className="h-7 w-7 text-purple-400" />
            </div>
            <h2 className="text-2xl font-bold tracking-tight text-white">Verified Sources</h2>
          </div>
          <ul className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {sources.map((url, idx) => (
              <li key={idx} className="group h-full">
                <a 
                  href={url} 
                  target="_blank" 
                  rel="noopener noreferrer"
                  className="flex items-start gap-4 p-5 rounded-xl bg-neutral-950/50 border border-neutral-800 hover:border-indigo-500/50 hover:bg-neutral-900 transition-all duration-300 h-full shadow-sm hover:shadow-indigo-500/10"
                >
                  <CheckCircle2 className="h-6 w-6 text-emerald-500 shrink-0 mt-0.5" />
                  <span className="text-neutral-400 group-hover:text-indigo-300 transition-colors break-all leading-relaxed">
                    {url}
                  </span>
                </a>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

export default ResearchResult;
"""
}

create_files("d:/langchain/backend", backend_files)
create_files("d:/langchain/frontend", frontend_files)
print("Files created successfully.")
