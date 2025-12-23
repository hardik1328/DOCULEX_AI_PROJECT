from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List
from app.services.ingestion import ingestion_service
from app.services.rag import rag_service

router = APIRouter(prefix="/ingest")

@router.post("/")
async def ingest_documents(files: List[UploadFile] = File(...)):
    try:
        results = await ingestion_service.save_and_process(files)
        # Add to RAG
        for res in results:
            full_text = ingestion_service.extract_text(f"./data/uploads/{res['document_id']}.pdf") # Simplified path
            rag_service.add_document(res['document_id'], full_text, {"filename": res['filename']})
        
        return {"status": "success", "documents": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
