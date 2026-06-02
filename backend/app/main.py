from fastapi import FastAPI
from app.routes.recommendations import router as recommendations_router

app = FastAPI(
    title="Agri Intelligence System API",
    version="0.1.0"
)

app.include_router(recommendations_router)

@app.get("/health")
def health_check():
    return {"status": "ok"}
