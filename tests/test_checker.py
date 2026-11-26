import pytest

from src.checker import (
    contains_keywords, contains_no_forbidden, is_valid_json, run_test_case,starts_with_capital, within_length,
)
from src.fake_model import fake_model


def test_keywords_found():
    assert contains_keywords("The capital is Berlin", ["berlin"])


def test_keywords_missing():
    assert not contains_keywords("The capital is Berlin", ["munich"])


@pytest.mark.parametrize("text, limit, expected", [
    ("one two three", 3, True),
    ("one two three four", 3, False),
    ("", 0, True),
])
def test_within_length(text, limit, expected):
    assert within_length(text, limit) is expected


@pytest.mark.parametrize("text, keys, expected", [
    ('{"answer": "Berlin"}', ["answer"], True),
    ('{"answer": "Berlin"}', ["answer", "source"], False),
    ("not json", None, False),
    ("[1, 2]", ["answer"], False),
])
def test_is_valid_json(text, keys, expected):
    assert is_valid_json(text, keys) is expected


def test_forbidden_phrase_detected():
    assert not contains_no_forbidden("As an AI I cannot help", ["as an ai"])


def test_full_case_passes():
    result = run_test_case(fake_model, "What is the capital of Germany?",
                           keywords=["Berlin"], max_words=10, forbidden=["I don't know"])
    assert result["passed"]


def test_full_case_fails_on_unknown_question():
    result = run_test_case(fake_model, "What is the capital of Mars?", keywords=["Olympus"])
    assert not result["passed"]


def test_starts_with_capital_true():
    assert starts_with_capital("Berlin is the capital.")


def test_starts_with_capital_false():
    assert not starts_with_capital("berlin is the capital.")

