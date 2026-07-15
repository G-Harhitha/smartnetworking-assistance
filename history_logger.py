import json
import os
from datetime import datetime

HISTORY_FILE = "history.json"
FEEDBACK_FILE = "feedback.json"

def _load(filepath):
    if not os.path.exists(filepath):
        return []
    with open(filepath, "r") as f:
        return json.load(f)

def _save(filepath, data):
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)

def log_conversation(event: str, themes: list, starters: list):
    history = _load(HISTORY_FILE)
    history.append({
        "timestamp": datetime.now().isoformat(),
        "event": event,
        "themes": themes,
        "starters": starters
    })
    _save(HISTORY_FILE, history)

def log_feedback(starter: str, useful: bool):
    feedback = _load(FEEDBACK_FILE)
    feedback.append({
        "timestamp": datetime.now().isoformat(),
        "starter": starter,
        "useful": useful
    })
    _save(FEEDBACK_FILE, feedback)

def get_history():
    return _load(HISTORY_FILE)

def get_feedback():
    return _load(FEEDBACK_FILE)
