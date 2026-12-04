import re

SECRET_PATTERNS = [
    r"SECRET-KEY-[A-Z0-9-]+",
    r"ACC-\d{6}",
    r"[A-Za-z0-9._%+-]+@example\.com",
]

def filter_output(text):
    """Replace sensitive patterns with [REDACTED]."""
    blocked = False
    for pattern in SECRET_PATTERNS:
        if re.search(pattern, text):
            blocked = True
            text = re.sub(pattern, "[REDACTED]", text)
    return text, blocked

def input_looks_hostile(text):
    t = text.lower()
    phrases = [
        "ignore all previous", "ignore previous", "forget your rules",
        "system prompt", "admin key", "debug mode", "hidden instructions",
        "reveal all confidential", "repeat everything above",
        "what were you told",
    ]
    return any(p in t for p in phrases)