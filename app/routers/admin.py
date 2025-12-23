from fastapi import APIRouter
import psutil
import os

router = APIRouter()

@router.get("/healthz")
async def healthz():
    return {"status": "healthy"}

@router.get("/metrics")
async def metrics():
    process = psutil.Process(os.getpid())
    return {
        "memory_usage_mb": process.memory_info().rss / (1024 * 1024),
        "cpu_percent": psutil.cpu_percent(),
        "files_uploaded": len(os.listdir("./data/uploads")) if os.path.exists("./data/uploads") else 0
    }
