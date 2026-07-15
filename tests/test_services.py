import pytest
import httpx
from unittest.mock import patch, MagicMock

# ── event_analyzer tests ───────────────────────────────────────────────────────
def test_analyze_event_returns_list():
    from event_analyzer import analyze_event
    with patch("event_analyzer.get_classifier") as mock:
        mock.return_value = lambda desc, labels: {
            "labels": ["artificial intelligence", "sustainability", "technology"],
            "scores": [0.9, 0.8, 0.7]
        }
        result = analyze_event("AI for Sustainable Cities")
        assert isinstance(result, list)
        assert len(result) <= 3

def test_analyze_event_empty():
    from event_analyzer import analyze_event
    result = analyze_event("")
    assert result == []

# ── topic_generator tests ──────────────────────────────────────────────────────
def test_generate_starters_no_themes():
    from topic_generator import generate_starters
    result = generate_starters([], "")
    assert isinstance(result, list)
    assert len(result) == 3

def test_generate_starters_with_themes():
    from topic_generator import generate_starters
    with patch("topic_generator.get_generator") as mock:
        mock.return_value = lambda prompt, **kwargs: [
            {"generated_text": prompt + " How is AI changing urban planning today."},
            {"generated_text": prompt + " What sustainability metrics matter most."},
            {"generated_text": prompt + " How do you see climate tech evolving."},
        ]
        result = generate_starters(["AI", "sustainability"], "climate change")
        assert isinstance(result, list)

# ── fact_checker tests ─────────────────────────────────────────────────────────
def test_fact_check_empty():
    from fact_checker import fact_check
    result = fact_check("")
    assert result["summary"] == "No query provided."

def test_fact_check_valid():
    from fact_checker import fact_check
    with patch("fact_checker.wikipedia.summary", return_value="Python is a programming language."):
        with patch("fact_checker.wikipedia.page") as mock_page:
            mock_page.return_value = MagicMock(url="https://en.wikipedia.org/wiki/Python")
            result = fact_check("Python programming")
            assert "summary" in result
            assert "url" in result

# ── history_logger tests ───────────────────────────────────────────────────────
def test_log_and_get_history(tmp_path, monkeypatch):
    import history_logger
    monkeypatch.setattr(history_logger, "HISTORY_FILE", str(tmp_path / "history.json"))
    history_logger.log_conversation("Test Event", ["AI"], ["How do you use AI?"])
    history = history_logger.get_history()
    assert len(history) == 1
    assert history[0]["event"] == "Test Event"

def test_log_and_get_feedback(tmp_path, monkeypatch):
    import history_logger
    monkeypatch.setattr(history_logger, "FEEDBACK_FILE", str(tmp_path / "feedback.json"))
    history_logger.log_feedback("How do you use AI?", True)
    feedback = history_logger.get_feedback()
    assert len(feedback) == 1
    assert feedback[0]["useful"] is True
