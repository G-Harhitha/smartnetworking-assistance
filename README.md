# 🤝 SmartBridge Networking Assistant

An AI-powered web application that generates smart, tailored conversation starters for networking events using DistilBERT and GPT-2.

## Features
- 🏷️ Theme extraction from event descriptions using DistilBERT (zero-shot classification)
- 💡 Conversation starter generation using GPT-2
- 🔍 Fact-checking via Wikipedia API
- 📜 Conversation history and feedback logging
- 🖥️ Interactive Streamlit frontend
- ⚡ FastAPI backend with Swagger UI

## Project Structure
```
SmartBridge_Networking_Assistant/
├── app.py                  # Streamlit frontend
├── main.py                 # FastAPI backend
├── event_analyzer.py       # DistilBERT theme extraction
├── topic_generator.py      # GPT-2 conversation generation
├── fact_checker.py         # Wikipedia fact checking
├── history_logger.py       # JSON data persistence
├── requirements.txt
├── history.json            # auto-created
├── feedback.json           # auto-created
└── tests/
    └── test_services.py    # pytest unit tests
```

## Setup

```bash
pip install -r requirements.txt
```

## Run

### 1. Start FastAPI backend
```bash
uvicorn main:app --reload --port 8000
```

### 2. Start Streamlit frontend (new terminal)
```bash
streamlit run app.py
```

- Streamlit UI: **http://localhost:8501**
- FastAPI Swagger UI: **http://localhost:8000/docs**

## Run Tests

```bash
pytest tests/ -v
```

## Example Usage

1. Go to **Generate Starters** tab
2. Enter event: `AI for Sustainable Cities`
3. Enter interests: `climate change, urban planning`
4. Click **Generate Conversation Starters**
5. Rate starters with 👍 or 👎
