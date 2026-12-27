# Learning progress

## Week 02 · Step 6 · Failure handling

2026-12-27 · Four offline tests passed. A separate mock with output_parsed=None reproduced HTTP 500. The classifier raises ValueError outside the types caught by its OpenAIError handler.

- [ ] 6.1 · Add a regression test for missing parsed output, then return a safe 502. Preserve unknown as a valid classification.
- [ ] 6.2 · Test invalid structured output and handle validation failures.
- [ ] 6.3 · Set a timeout and bound retries. Verify attempt counts and timeout behavior offline.

## Week 02 · Step 5 · Real LLM integration

**6 of 7 verified · 60 minutes planned · Manual run reported, individual outcomes unconfirmed**

Work in [classifier.py](week-01-python/tickets-processor/classifier.py). Keep the existing POST /triage contract and dependency injection. Week 01 checks remain open.

- [x] 5.1 · Environment configured and key logging removed.
- [x] 5.2 · Load the model name and initialize one reusable AsyncOpenAI client (10 min).
- [x] 5.3 · Write your own Arabic and English prompt for cancel, reschedule, policy and unknown (15 min).
- [x] 5.4 · Require structured JSON with a schema limiting intent to the four labels.
- [x] 5.4 · Await one Responses API call per successful classification and return the JSON string with the existing function signature (15 min total for 5.4).
- [ ] 5.5 · Verify all six live cases below (10 min).
- [x] Verified the original response labels and unchanged POST /triage handler against 2378084.

### Setup review

- Verified openai 3.76.1 and python-dotenv 1.2.4 in the project virtual environment. Git ignores the untracked .env file. Both variables have values. After the earlier 401 and 429 errors, the learner reported HTTP 200 for ticket 101 with the expected cancel intent.
- FastAPI lifespan creates the client and the classifier closure captures it. Fixed an incomplete try statement and removed an invalid exception handler. The Pydantic schema uses TicketIntent.
- Previously all four tests passed offline. The client now reads OPENAI_API_KEY instead of using the model ID. The previous 401 was swallowed, passing None to json.loads. OpenAIError maps to HTTP 502 without exposing provider details.
- 2026-12-27 follow-up — all four offline tests passed after removing the required reasoning and confidence fields. Verified both schemas use the original four labels. The field description covers out-of-scope requests and the instructions cover unclear intent. The learner reported running the manual checks.

### Manual checks · 1 of 6 passed on the previous prompt · Current results unconfirmed

[Manual requests](week-01-python/tickets-processor/requests.http) 101–106 follow the table order. Offline validation accepted all six payloads and rejected all three invalid examples. Record any mismatches and confirm all six outcomes before checking off 5.5.

| Message | Language | Expected | Actual |
| --- | --- | --- | --- |
| I want to cancel my appointment | en | cancel | cancel |
| أريد تغيير موعد الحجز | ar | reschedule | — |
| What is your refund policy? | en | policy | — |
| ما هي سياسة الاسترجاع؟ | ar | policy | — |
| Tell me a funny joke | en | unknown | — |
| أريد إلغاء الاشتراك | ar | cancel | — |

## 2026-12-26 · Week 01 in progress

- Organized the workspace and preserved the existing [ticket processor](week-01-python/tickets-processor/).
- Verified two existing tests with a placeholder API key. The English parser and stubbed reschedule endpoint passed. No live model was tested.
- Concepts to review include Pydantic validation and asynchronous dependency injection. Independent understanding is still unverified.
- The English sample in main.py lacks the required language field. The current English test supplies its own valid input.
- Open question for the parser exercise — should callers receive a validation exception or handle a missing result?
- Pending — [test both cancellation requests](week-01-python/EXERCISES.md). No exercise has been marked complete.

Follow [ROADMAP.md](ROADMAP.md) for sequencing. The requested folder names describe topics. Roadmap weeks 3 and 4 cover prompt failures and evaluation, with embeddings and grounded answers in weeks 6 and 7.

## Repository setup

Made the [GitHub repository](https://github.com/RayyanX95/chatgpt-roadmap-handson) public and verified anonymous access. Exercise status is unchanged.

### 2026-12-26 · Pylance import diagnosis

System Python could not find FastAPI. The repository’s new VS Code default points to the ticket processor virtual environment, where FastAPI 0.168.4 and Depends imported successfully. Pylance uses the editor’s selected interpreter, which may override the default. Confirm the warning clears after selecting that environment. Exercise status unchanged.
