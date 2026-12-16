"""Offline, synthetic-fixture retrieval demo for GramaGyan."""
import re
import unicodedata
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

app = FastAPI(title="GramaGyan offline demo")
TOPICS = [
    {"id":"education","aliases":["scholarship","education","student","छात्रवृत्ति","शिक्षा","విద్య","స్కాలర్‌షిప్","padhai"],"answer":"For education support, consult the official education or scholarship portal for the relevant jurisdiction. Check eligibility, required documents and deadlines there."},
    {"id":"agriculture","aliases":["agriculture","farmer","farming","कृषि","किसान","వ్యవసాయం","రైతు","kisan","kheti"],"answer":"For agricultural support, consult the official agriculture department for your location. Confirm scheme eligibility and documentation before applying."},
    {"id":"healthcare","aliases":["healthcare","hospital","health","स्वास्थ्य","अस्पताल","ఆరోగ్యం","ఆసుపత్రి","swasthya"],"answer":"For public healthcare programme information, use the relevant official health department portal. Confirm coverage and enrolment rules directly."},
    {"id":"public-services","aliases":["certificate","document","application","प्रमाणपत्र","दस्तावेज़","పత్రం","దరఖాస్తు","dastavez"],"answer":"For public-service certificates or applications, check the official service portal for the issuing authority, documents and process."}
]
def normalize(value):
    return " ".join(unicodedata.normalize("NFKC",value).casefold().split())

def retrieve(query):
    text=normalize(query)
    if not text:
        return {"supported":False,"answer":"Enter a question.","sources":[]}
    matches=[]
    for topic in TOPICS:
        score=sum(bool(re.search(r"(?<!\w)"+re.escape(normalize(alias))+r"(?!\w)",text)) for alias in topic["aliases"])
        if score: matches.append((score,topic))
    if not matches:
        return {"supported":False,"answer":"No matching demo topic. Please consult an official source.","sources":[]}
    matches.sort(key=lambda item:(-item[0],item[1]["id"]))
    topic=matches[0][1]
    return {"supported":True,"answer":topic["answer"],"sources":[{"id":topic["id"],"label":"Synthetic demo fixture; not official policy"}]}

class Question(BaseModel):
    query: str = Field(min_length=1,max_length=500)

@app.get("/",response_class=HTMLResponse)
def index():
    return Path(__file__).with_name("index.html").read_text(encoding="utf-8")

@app.post("/ask")
def ask(question:Question):
    return retrieve(question.query)

@app.get("/health")
def health():
    return {"status":"ok"}
