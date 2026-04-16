# Autonomous Research Engine Complete Setup

This project is fully initialized and completely configured with a modular backend and a componentized frontend.

## 1. Backend Startup

1. Open a new terminal and navigate to the backend directory:
   ```bash
   cd d:/langchain/backend
   ```
2. Make sure you install the necessary dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your API Keys. The project automatically loads environment variables if they are present:
   ```bash
   $env:OPENAI_API_KEY="your_actual_key"
   $env:TAVILY_API_KEY="your_actual_key"
   ```
4. Start the backend:
   ```bash
   python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```
   *The backend splits Logic into Controllers (`controllers/`), Entrypoints (`routers/`), Models (`schemas/`), and robust LangGraph execution contexts (`agents/`).*

## 2. Frontend Startup

1. Open a new terminal and navigate to the frontend directory:
   ```bash
   cd d:/langchain/frontend
   ```
2. We've automatically installed standard dependencies for you via Vite. If anything is missing, run:
   ```bash
   npm install
   ```
3. Start the Vite React development server:
   ```bash
   npm run dev
   ```
   *The frontend is perfectly structured into multiple UI components inside the `src/components/` folder for maximum standard compliance.*

## Architecture Note:
The code now leverages a multi-agent module pattern (`agents.graph`, `nodes.researcher`, `nodes.reviewer`, `nodes.writer` respectively), and explicitly manages proper multimodel logic isolation using decoupled logic in `prompts.py`.
