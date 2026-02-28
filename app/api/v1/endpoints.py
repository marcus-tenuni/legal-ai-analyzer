from fastapi import APIRouter, UploadFile, File, HTTPException
from app.services.nlp_engine import nlp_engine
from typing import Dict, Any

router = APIRouter()

@router.post("/analyze")
async def analyze_document(file: UploadFile = File(...)) -> Dict[str, Any]:
    if not file.filename.endswith(('.txt', '.md')):
        raise HTTPException(status_code=400, detail="Only .txt and .md files are supported for now.")
    
    try:
        content = await file.read()
        text = content.decode("utf-8")
        analysis = nlp_engine.analyze_text(text)
        return {
            "filename": file.filename,
            "analysis": analysis
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing document: {str(e)}")

@router.get("/health")
async def health_check():
    return {"status": "healthy", "engine": "spacy_en_core_web_sm"}
