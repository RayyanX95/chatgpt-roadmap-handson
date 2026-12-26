# Learning progress

## 2026-12-26 · Week 01 in progress

- Organized the workspace and preserved the existing [ticket processor](week-01-python/tickets-processor/).
- Verified two existing tests with a placeholder API key. The English parser and stubbed reschedule endpoint passed. No live model was tested.
- Concepts to review include Pydantic validation and asynchronous dependency injection. Independent understanding is still unverified.
- The English sample in main.py lacks the required language field. The current English test supplies its own valid input.
- Open question for the parser exercise — should callers receive a validation exception or handle a missing result?
- Next step — [test both cancellation requests](week-01-python/EXERCISES.md). No exercise has been marked complete.

Follow [ROADMAP.md](ROADMAP.md) for sequencing. The requested folder names describe topics. Roadmap weeks 3 and 4 cover prompt failures and evaluation, with embeddings and grounded answers in weeks 6 and 7.

## Repository setup

Created the private [GitHub repository](https://github.com/RayyanX95/chatgpt-roadmap-handson) for the workspace. Exercise status is unchanged.
