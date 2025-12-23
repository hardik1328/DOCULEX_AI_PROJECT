import os
import uuid
from typing import List, Dict
from fastapi import UploadFile
from pypdf import PdfReader
from app.core.config import get_settings

settings = get_settings()

class IngestionService:
    def __init__(self):
        os.makedirs(settings.upload_dir, exist_ok=True)

    async def save_and_process(self, files: List[UploadFile]) -> List[Dict]:
        results = []
        for file in files:
            doc_id = str(uuid.uuid4())
            file_extension = os.path.splitext(file.filename)[1]
            safe_filename = f"{doc_id}{file_extension}"
            file_path = os.path.join(settings.upload_dir, safe_filename)
            
            with open(file_path, "wb") as f:
                content = await file.read()
                f.write(content)
            
            # Extract text
            text = self.extract_text(file_path)
            
            results.append({
                "document_id": doc_id,
                "filename": file.filename,
                "text_preview": text[:200] if text else "No text extracted",
                "char_count": len(text) if text else 0
            })
            
            # TODO: Store metadata in DB if needed
            # For now, we'll store text in a simple way or just pass to RAG
            
        return results

    def extract_text(self, file_path: str) -> str:
        text = ""
        try:
            reader = PdfReader(file_path)
            for page in reader.pages:
                text += page.extract_text() + "\n"
        except Exception as e:
            print(f"Error extracting text from {file_path}: {e}")
        return text

ingestion_service = IngestionService()
