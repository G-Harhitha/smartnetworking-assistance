from transformers import pipeline

_classifier = None

CANDIDATE_LABELS = [
    "technology", "sustainability", "healthcare", "finance", "education",
    "artificial intelligence", "blockchain", "climate change", "urban planning",
    "data science", "cybersecurity", "entrepreneurship", "leadership"
]

def get_classifier():
    global _classifier
    if _classifier is None:
        _classifier = pipeline("zero-shot-classification", model="typeform/distilbert-base-uncased-mnli")
    return _classifier

def analyze_event(description: str, top_n: int = 3):
    if not description.strip():
        return []
    result = get_classifier()(description, CANDIDATE_LABELS)
    return result["labels"][:top_n]
