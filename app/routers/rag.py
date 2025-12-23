from fastapi import APIRouter, HTTPException, Body
from app.services.rag import rag_service
from app.services.gemini_service import gemini_service
from sse_starlette.sse import EventSourceResponse
import asyncio

router = APIRouter()

@router.post("/ask")
async def ask_question(question: str = Body(..., embed=True), document_ids: list = Body(None)):
    # Simple RAG: query chroma, then ask gemini
    context_chunks = rag_service.query(question)
    context = "\n---\n".join(context_chunks)
    
    prompt = f"Using the following context, answer the question: {question}\n\nContext:\n{context}"
    response = gemini_service.model.generate_content(prompt)
    
    return {
        "answer": response.text,
        "citations": [{"context_snippet": chunk[:100]} for chunk in context_chunks]
    }

@router.get("/ask/stream")
async def ask_stream(question: str):
    context_chunks = rag_service.query(question)
    context = "\n---\n".join(context_chunks)
    prompt = f"Using the following context, answer the question: {question}\n\nContext:\n{context}"
    
    async def event_generator():
        # Gemini streaming
        response = gemini_service.model.generate_content(prompt, stream=True)
        for chunk in response:
            if chunk.text:
                yield {"data": chunk.text}
                await asyncio.sleep(0.1)
    
    return EventSourceResponse(event_generator())
