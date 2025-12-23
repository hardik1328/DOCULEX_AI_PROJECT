import chromadb
from chromadb.utils import embedding_functions
from app.core.config import get_settings
from typing import List, Dict
import os

settings = get_settings()

class RAGService:
    def __init__(self):
        os.makedirs(settings.chroma_dir, exist_ok=True)
        self.client = chromadb.PersistentClient(path=settings.chroma_dir)
        # Using default embedding function (sentence-transformers)
        self.collection = self.client.get_or_create_collection(name="contracts")

    def add_document(self, doc_id: str, text: str, metadata: Dict):
        # Chunk text (simple approach for now)
        chunks = [text[i:i+1000] for i in range(0, len(text), 800)]
        ids = [f"{doc_id}_{i}" for i in range(len(chunks))]
        metadatas = [metadata for _ in range(len(chunks))]
        
        self.collection.add(
            documents=chunks,
            metadatas=metadatas,
            ids=ids
        )

    def query(self, question: str, n_results: int = 5) -> List[str]:
        results = self.collection.query(
            query_texts=[question],
            n_results=n_results
        )
        return results['documents'][0]

rag_service = RAGService()
