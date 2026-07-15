import wikipedia

def fact_check(query: str) -> dict:
    if not query.strip():
        return {"query": query, "summary": "No query provided.", "url": ""}
    try:
        page = wikipedia.page(query, auto_suggest=True)
        summary = wikipedia.summary(query, sentences=3, auto_suggest=True)
        return {"query": query, "summary": summary, "url": page.url}
    except wikipedia.DisambiguationError as e:
        try:
            page = wikipedia.page(e.options[0])
            summary = wikipedia.summary(e.options[0], sentences=3)
            return {"query": query, "summary": summary, "url": page.url}
        except Exception:
            return {"query": query, "summary": "Multiple results found. Please be more specific.", "url": ""}
    except wikipedia.PageError:
        return {"query": query, "summary": "No Wikipedia page found for this topic.", "url": ""}
    except Exception as e:
        return {"query": query, "summary": f"Error: {str(e)}", "url": ""}
