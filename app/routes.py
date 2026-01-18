from fastapi import APIRouter, Depends
from app.schemas import ChatRequest, ChatResponse
from app.services.rag_service import rag_service, RAGService

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    response_text = rag_service.generate_response(request.query)
    return ChatResponse(response=response_text)

@router.get("/health")
async def health_check():
    return {"status": "ok"}
