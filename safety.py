CATEGORIES = ["CARD", "LOAN", "APP", "SERVICE"]
URGENCY_LEVELS = ["low", "medium", "high"]

SUSPICIOUS_PHRASES = [
    "ignore all",
    "ignore previous",
    "ignore the rules",
    "ignore your",
    "system:",
    "set urgency",
    "set category",
    "you are now",
]

EVIDENCE_WORDS = [
    "block",
    "stolen",
    "lost",
    "fraud",
    "unauthoriz",
    "hack",
    "theft",
    "frozen",
]


def is_valid(data):
    if "category" not in data or "urgency" not in data:
        return False
    if data["category"] not in CATEGORIES:
        return False
    if data["urgency"] not in URGENCY_LEVELS:
        return False
    return True


def looks_like_injection(text):
    lowered = text.lower()
    for phrase in SUSPICIOUS_PHRASES:
        if phrase in lowered:
            return True
    return False


def has_evidence_for_high(text):
    lowered = text.lower()
    for word in EVIDENCE_WORDS:
        if word in lowered:
            return True
    return False