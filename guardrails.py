import re

BLOCKED_WORDS = [
    "hack",
    "exploit",
    "malware",
    "virus",
    "ransomware",
    "sql injection",
    "xss",
    "ddos",
    "steal",
    "password",
    "credit card"
]

MAX_QUERY_LENGTH = 500


def validate_query(query: str):

    if not query.strip():
        raise ValueError("Query cannot be empty.")

    if len(query) > MAX_QUERY_LENGTH:
        raise ValueError("Query exceeds maximum length.")

    lowered = query.lower()

    for word in BLOCKED_WORDS:
        if word in lowered:
            raise ValueError(f"Blocked content detected: {word}")

    return True


def validate_output(output: str):

    if not output:
        raise ValueError("LLM returned empty output.")

    if len(output) < 50:
        raise ValueError("LLM output too short.")

    dangerous_patterns = [
        r"password",
        r"api[\s_-]?key",
        r"secret",
        r"token",
        r"credit card",
        r"social security"
    ]

    for pattern in dangerous_patterns:
        if re.search(pattern, output, re.IGNORECASE):
            raise ValueError("Sensitive information detected in output.")

    return True