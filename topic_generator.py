from transformers import pipeline

_generator = None

FALLBACK_STARTERS = [
    "What inspired you to work in this field?",
    "What's the most exciting trend you're seeing right now?",
    "How do you see AI changing your industry in the next 5 years?",
    "What project are you most proud of recently?",
    "What challenges are you currently trying to solve?",
]

def get_generator():
    global _generator
    if _generator is None:
        _generator = pipeline("text-generation", model="gpt2", max_new_tokens=40)
    return _generator

def _clean(text, prompt):
    text = text.replace(prompt, "").strip()
    text = text.replace("\n", " ").strip()
    for sep in [".", "?", "!"]:
        idx = text.find(sep)
        if idx > 10:
            return text[:idx + 1].strip()
    if len(text) > 20:
        return text[:100].strip() + "..."
    return ""

def generate_starters(themes: list, interests: str, num: int = 3) -> list:
    if not themes:
        return FALLBACK_STARTERS[:num]

    prompts = [
        f"A thoughtful networking question about {themes[0]} and {interests} is: \"",
        f"At a conference on {', '.join(themes[:2])}, someone asked: \"",
        f"A great icebreaker question about {themes[0]} for professionals is: \"",
    ]

    gen = get_generator()
    starters = []

    for prompt in prompts[:num]:
        try:
            result = gen(prompt, num_return_sequences=1, do_sample=True,
                        temperature=0.85, pad_token_id=50256)
            cleaned = _clean(result[0]["generated_text"], prompt)
            if cleaned and len(cleaned) > 15:
                starters.append(cleaned)
        except Exception:
            continue

    # fill with fallbacks if not enough
    i = 0
    while len(starters) < num and i < len(FALLBACK_STARTERS):
        starters.append(FALLBACK_STARTERS[i])
        i += 1

    return starters[:num]
