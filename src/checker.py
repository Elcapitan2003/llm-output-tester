"""Small checks for validating the output of an LLM (or any text-producing function)."""
import json


def contains_keywords(text: str, keywords: list[str]) -> bool:
    """True if every keyword appears in the text (case-insensitive)."""
    lowered = text.lower()
    return all(k.lower() in lowered for k in keywords)


def within_length(text: str, max_words: int) -> bool:
    """True if the text has at most max_words words."""
    return len(text.split()) <= max_words


def is_valid_json(text: str, required_keys: list[str] | None = None) -> bool:
    """True if the text is valid JSON and (optionally) has all required keys."""
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return False
    if required_keys is None:
        return True
    return isinstance(data, dict) and all(k in data for k in required_keys)


def contains_no_forbidden(text: str, forbidden: list[str]) -> bool:
    """True if none of the forbidden phrases appear (case-insensitive)."""
    lowered = text.lower()
    return not any(f.lower() in lowered for f in forbidden)


def run_test_case(model, prompt: str, *, keywords=None, max_words=None, forbidden=None) -> dict:
    """Call `model(prompt)` and run the chosen checks. Returns a result per check."""
    output = model(prompt)
    results = {}
    if keywords is not None:
        results["keywords"] = contains_keywords(output, keywords)
    if max_words is not None:
        results["length"] = within_length(output, max_words)
    if forbidden is not None:
        results["forbidden"] = contains_no_forbidden(output, forbidden)
    results["passed"] = all(results.values())
    return results


def starts_with_capital(text: str) -> bool:
    """True if the text starts with an uppercase letter."""
    return text[:1].isupper()


