# LLM Output Tester

A small Python project to automatically analyze text answers from an LLM.
It checks keywords, answer length, valid JSON and forbidden phrases.It makes use of a 
fake model so tests are fast and repeatable. Tests run with pytest, and a GitHub
Actions workflow runs them on every push.

## Run
    pip install -r requirements.txt
    pytest -v

## Structure
- `src/checker.py`: the check functions and `run_test_case`
- `src/fake_model.py`: a stand-in model with fixed answers
- `tests/test_checker.py`: unit tests (including parametrized tests)
- `.github/workflows/tests.yml`: CI pipeline

## Ideas to extend
- Replace `fake_model` with a real LLM API call
- Add a check for answer similarity or a CSV of test cases
