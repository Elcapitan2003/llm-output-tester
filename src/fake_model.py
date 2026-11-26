"""A fake 'LLM' with fixed answers, so tests are fast, free and repeatable."""

ANSWERS = {
    "capital of germany": "The capital of Germany is Berlin.",
    "capital of bavaria": "Munich is the capital of Bavaria.",
}


def fake_model(prompt: str) -> str:
    for key, answer in ANSWERS.items():
        if key in prompt.lower():
            return answer
    return "I don't know."
