import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import get_settings
from app.routers import documents, extraction, rag, audit, admin

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description="Contract Intelligence API with Gemini LLM",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(documents.router, tags=["Documents"])
app.include_router(extraction.router, tags=["Extraction"])
app.include_router(rag.router, tags=["RAG"])
app.include_router(audit.router, tags=["Audit"])
app.include_router(admin.router, tags=["Admin"])

@app.get("/")
async def root():
    return {"message": "Welcome to Doculex AI LLM API"}

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app" if settings.debug else "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )
