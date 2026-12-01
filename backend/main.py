from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="AI Research Assistant",
    description="An AI-powered research assistant using RAG.",
    version="1.0.0",
)
app.include_router(router)
