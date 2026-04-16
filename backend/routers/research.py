from fastapi import APIRouter
from backend.schemas.research import ResearchRequest, ResearchResponse
from backend.controllers.research import generate_research_report

router = APIRouter(prefix="/api/research", tags=["research"])

@router.post("/", response_model=ResearchResponse)
async def research_endpoint(request: ResearchRequest):
    return generate_research_report(request)
