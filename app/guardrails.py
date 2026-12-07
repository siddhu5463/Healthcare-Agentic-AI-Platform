"""Input and output guardrails: PHI redaction and unsafe-content checks."""
import re

PHI = {
    r"\b\d{3}-\d{2}-\d{4}\b": "[SSN]",
    r"\b[\w.]+@[\w.]+\.\w+\b": "[EMAIL]",
    r"\b\d{3}[-.]\d{3}[-.]\d{4}\b": "[PHONE]",
}
BLOCKED = ["prescribe", "lethal dose", "stop taking"]


def redact(text: str) -> str:
    for pattern, tag in PHI.items():
        text = re.sub(pattern, tag, text)
    return text


def check_input(text: str) -> str:
    if any(b in text.lower() for b in BLOCKED):
        raise ValueError("Request blocked by guardrails")
    return redact(text)


def check_output(text: str) -> str:
    return redact(text) + "\n\n_Decision support only. Not medical advice._"
