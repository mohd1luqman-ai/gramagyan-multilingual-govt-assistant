"""GramaGyan — Bilingual Rural Citizen Advisory & Scheme Retrieval Service."""
import re
from fastapi import FastAPI
from pydantic import BaseModel, Field

SCHEME_KB = [
    {
        "scheme_id": "GG-AGRI-01",
        "title": "PM-KISAN Direct Income Support",
        "keywords": {"pm-kisan", "kisan", "farmer", "installment", "6000", "किसान", "खेती"},
        "summary_en": "This illustrative fixture refers to a farmer income-support programme. Confirm current eligibility, benefit amounts and applications using the official programme portal.",
        "summary_hi": "यह उदाहरण किसान सहायता योजना से संबंधित है। वर्तमान पात्रता और लाभ की जानकारी आधिकारिक पोर्टल से जांचें।",
    },
    {
        "scheme_id": "GG-HEALTH-02",
        "title": "Ayushman Bharat PM-JAY Health Cover",
        "keywords": {"ayushman", "hospital", "health", "insurance", "5 lakh", "आयुष्मान", "अस्पताल"},
        "summary_en": "This illustrative fixture refers to a public hospitalization coverage programme. Confirm coverage and eligibility using the official programme portal.",
        "summary_hi": "यह उदाहरण सार्वजनिक अस्पताल उपचार योजना से संबंधित है। पात्रता और कवरेज आधिकारिक पोर्टल से जांचें।",
    },
]

app = FastAPI(title="GramaGyan Multilingual Citizen Assistant")


class QueryIn(BaseModel):
    query: str = Field(min_length=1,max_length=500)
    language: str = "en"


@app.post("/ask")
def ask_scheme(body: QueryIn):
    tokens = set(re.findall(r"[\w\u0900-\u097F-]+", body.query.lower()))
    best, best_hits = None, 0
    for sc in SCHEME_KB:
        overlap = len(tokens & sc["keywords"]) + sum(1 for k in sc["keywords"] if " " in k and k in body.query.lower())
        if overlap > best_hits:
            best_hits, best = overlap, sc
    if not best or best_hits == 0:
        return {
            "supported": False,
            "citations": [],
            "answer": "No matching illustrative topic. Consult the relevant official programme portal.",
        }
    text = best["summary_hi"] if body.language.lower().startswith("hi") else best["summary_en"]
    return {"supported": True, "citations": [best["scheme_id"]], "title": best["title"], "source_type": "illustrative fixture, not official policy", "answer": f"[{best['scheme_id']}] {text}"}
