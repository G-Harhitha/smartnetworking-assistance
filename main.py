from fastapi import FastAPI
from pydantic import BaseModel
from event_analyzer import analyze_event
from topic_generator import generate_starters
from fact_checker import fact_check
from history_logger import log_conversation, log_feedback, get_history, get_feedback

app = FastAPI(title="SmartBridge Networking Assistant")

@app.on_event("startup")
async def startup_event():
    from event_analyzer import get_classifier
    from topic_generator import get_generator
    get_classifier()
    get_generator()

class EventRequest(BaseModel):
    description: str
    interests: str = ""

class ConversationRequest(BaseModel):
    description: str
    interests: str = ""

class FeedbackRequest(BaseModel):
    starter: str
    useful: bool

class FactRequest(BaseModel):
    query: str

@app.post("/analyze-event")
def analyze(req: EventRequest):
    themes = analyze_event(req.description)
    return {"themes": themes}

@app.post("/generate-conversation")
def generate(req: ConversationRequest):
    themes = analyze_event(req.description)
    starters = generate_starters(themes, req.interests)
    log_conversation(req.description, themes, starters)
    return {"themes": themes, "starters": starters}

@app.post("/fact-check")
def check_fact(req: FactRequest):
    return fact_check(req.query)

@app.post("/feedback")
def feedback(req: FeedbackRequest):
    log_feedback(req.starter, req.useful)
    return {"status": "recorded"}

@app.get("/history")
def history():
    return get_history()

@app.get("/feedback-log")
def feedback_log():
    return get_feedback()
