# Devin Test Playground

This repository is designed to test various capabilities of [Devin AI](https://devin.ai).

## Project Structure

```
devin-test-playground/
├── src/                    # Python source code
│   ├── calculator.py       # Calculator with known bugs
│   ├── string_utils.py     # String utility functions
│   └── data_processor.py   # Data processing utilities
├── tests/                  # Unit tests
│   ├── test_calculator.py
│   ├── test_string_utils.py
│   └── test_data_processor.py
├── frontend/               # Simple web frontend
│   ├── index.html
│   ├── style.css
│   └── app.js
├── .github/workflows/      # CI/CD configuration
│   └── ci.yml
└── pyproject.toml          # Project configuration
```

## Setup

```bash
pip install -e ".[dev]"
```

## Run Tests

```bash
pytest
```

## Lint

```bash
flake8 src/ tests/
```

## Test Tasks for Devin

Here are some tasks you can ask Devin to do:

### Bug Fixing
- [ ] Fix the division bug in `calculator.py`
- [ ] Fix the edge case in `string_utils.py`

### Feature Addition
- [ ] Add a `power` method to the Calculator class
- [ ] Add a `word_count` function to `string_utils.py`
- [ ] Add CSV export support to `data_processor.py`

### Refactoring
- [ ] Refactor `data_processor.py` to use dataclasses
- [ ] Add type hints throughout the codebase

### Frontend
- [ ] Add dark mode toggle to the frontend
- [ ] Make the frontend responsive

### CI/CD
- [ ] Add a code coverage step to the CI pipeline
- [ ] Add a build step for the frontend

### Code Review
- [ ] Review and improve error handling across the project
- [ ] Add docstrings to all public functions
