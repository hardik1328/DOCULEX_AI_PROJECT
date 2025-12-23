from fastapi import APIRouter, HTTPException
from app.services.gemini_service import gemini_service
from app.services.ingestion import ingestion_service
import os

router = APIRouter(prefix="/extract")

@router.post("/")
async def extract_contract_fields(document_id: str):
    file_path = f"./data/uploads/{document_id}.pdf"
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Document not found")
    
    text = ingestion_service.extract_text(file_path)
    fields = await gemini_service.extract_fields(text)
    return fields
