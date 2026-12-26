# Week 01 notes

## Parsing tickets

A TypeScript type assertion leaves the input unchanged at runtime. Pydantic's model_validate_json reads the JSON and checks the data against the model. What happens when parse_ticket catches a validation error and reaches the end of the function?

## Test log

Run from this directory with a placeholder key because classifier.py currently prints the key on import.

```sh
cd tickets-processor
OPENAI_API_KEY=placeholder .venv/bin/python -m pytest -q
```

| Date | Result | Scope |
| --- | --- | --- |
| 2026-12-26 | 2 passed | Valid English ticket and stubbed reschedule response |

## Next session

- Prediction and actual result for the missing field
- Arabic and English test results and time spent
- One design choice and its trade-off
- Arabic request flow and two possible failures
