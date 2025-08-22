from fastapi import APIRouter, HTTPException
from ..models import ChatRequest, ChatResponse
from ..services.faq_service import faq_service
from ..services.llm_service import llm_service

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_with_bot(request: ChatRequest):
    """Chat endpoint that implements RAG pipeline."""
    try:
        # Step 1: Retrieve relevant FAQs using vector search
        relevant_faqs = await faq_service.search_similar_faqs(request.message, limit=3)
        
        # Step 2: Generate response using LLM with retrieved context
        bot_response = await llm_service.generate_response(request.message, relevant_faqs)
        
        # Step 3: Return response with relevant FAQs for transparency
        return ChatResponse(
            response=bot_response,
            relevant_faqs=relevant_faqs,
            confidence=0.8 if relevant_faqs else 0.3
        )
        
    except Exception as e:
        print(f"Error in chat endpoint: {e}")
        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing your request"
        )
