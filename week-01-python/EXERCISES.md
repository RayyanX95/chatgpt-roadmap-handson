# Week 01 · Python for a TypeScript developer

Use the [roadmap](../ROADMAP.md) and work in [tickets-processor](tickets-processor/).

## Current exercise · Cancellation requests

- [ ] Write tests for one English and one Arabic cancellation request using synthetic data. Check the parsed type, ID, language and exact message.
- [ ] Predict what happens if the language field is missing. Compare the English sample in main.py with the fixture in test_sample.py.
- [ ] Run the tests and record the outcome and elapsed time in [notes](NOTES.md).

## Remaining week 01 checks

- [ ] Expand to 10 bilingual tickets. Test malformed JSON, missing fields and invalid values. Explain how the caller detects rejection.
- [ ] Repeat the tests in a clean environment.
- [ ] Sketch the path from an Arabic question to a response and identify two possible failures.
- [ ] Explain one design decision without notes and record the evidence in [progress](../PROGRESS.md).
