from fastapi import FastAPI
from app.api.v1.endpoints import router as api_router

app = FastAPI(
    title="Legal AI Analyzer",
    description="An AI-powered tool to extract entities and analyze clauses in legal documents.",
    version="1.0.0"
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Welcome to the Legal AI Analyzer API. Visit /docs for documentation."}
