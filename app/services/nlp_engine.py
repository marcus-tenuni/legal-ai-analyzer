import spacy
from typing import List, Dict, Any
import re

class LegalNLPEngine:
    def __init__(self):
        # Load the small English model for efficiency
        self.nlp = spacy.load("en_core_web_sm")
        
        # Define common legal clause patterns (simplified for demonstration)
        self.clause_patterns = {
            "termination": r"(?i)termination|terminate|notice period|cancel",
            "indemnification": r"(?i)indemnify|indemnification|hold harmless|liability",
            "governing_law": r"(?i)governing law|jurisdiction|applicable law|courts of",
            "confidentiality": r"(?i)confidential|non-disclosure|proprietary information",
            "payment_terms": r"(?i)payment|invoice|fees|billing|remuneration"
        }

    def analyze_text(self, text: str) -> Dict[str, Any]:
        doc = self.nlp(text)
        
        # 1. Extract Entities
        entities = []
        for ent in doc.ents:
            entities.append({
                "text": ent.text,
                "label": ent.label_,
                "start": ent.start_char,
                "end": ent.end_char
            })

        # 2. Identify Clauses
        clauses_found = {}
        sentences = [sent.text for sent in doc.sents]
        
        for clause_type, pattern in self.clause_patterns.items():
            matches = []
            for sent in sentences:
                if re.search(pattern, sent):
                    matches.append(sent.strip())
            if matches:
                clauses_found[clause_type] = matches

        # 3. Basic Risk Assessment (Demonstration logic)
        risks = []
        if "indemnification" in clauses_found:
            risks.append({
                "level": "Medium",
                "message": "Indemnification clause detected. Review for liability limits."
            })
        if "termination" in clauses_found:
            risks.append({
                "level": "Low",
                "message": "Termination clause detected. Verify notice periods."
            })

        return {
            "entities": entities,
            "clauses": clauses_found,
            "risks": risks,
            "summary": {
                "total_entities": len(entities),
                "clauses_identified": list(clauses_found.keys())
            }
        }

# Singleton instance
nlp_engine = LegalNLPEngine()
