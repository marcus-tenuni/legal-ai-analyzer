# Legal AI Analyzer ⚖️🤖

An AI-powered tool designed to streamline legal document review by automatically extracting entities and identifying key clauses using Natural Language Processing (NLP).

## 🚀 Features

- **Entity Extraction**: Automatically identifies parties (organizations, persons), dates, and monetary values.
- **Clause Classification**: Detects critical legal clauses such as:
  - Termination
  - Indemnification
  - Governing Law
  - Confidentiality
  - Payment Terms
- **Risk Assessment**: Provides a preliminary risk level based on detected clauses.
- **FastAPI Backend**: High-performance, asynchronous API for document processing.

## 🛠️ Tech Stack

- **Language**: Python 3.11
- **Framework**: FastAPI
- **NLP Engine**: SpaCy (en_core_web_sm)
- **Validation**: Pydantic

## 📦 Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/legal-ai-analyzer.git
   cd legal-ai-analyzer
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   python -m spacy download en_core_web_sm
   ```

3. Run the application:
   ```bash
   uvicorn app.main:app --reload
   ```

## 📖 API Usage

### Analyze a Document
**Endpoint**: `POST /api/v1/analyze`
**Payload**: Multipart form-data with a `.txt` or `.md` file.

**Example Response**:
```json
{
  "filename": "contract.txt",
  "analysis": {
    "entities": [...],
    "clauses": {
      "termination": ["This agreement may be terminated by either party..."],
      "indemnification": ["The Contractor shall indemnify and hold harmless..."]
    },
    "risks": [
      { "level": "Medium", "message": "Indemnification clause detected." }
    ]
  }
}
```

## 📄 License
MIT License
