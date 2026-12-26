# Applied AI engineering • 18 weeks

**8 hours per week · 144 hours total · First applications in week 8**

Target applied AI, AI product and full-stack AI roles in Riyadh. Use your senior software experience to own the whole feature. Spend your learning time on model behavior, data, measurement and reliability. If a role emphasizes GPU serving or research, budget separate preparation.

## How to run the plan

**Weeks 1–8** · Get a bilingual assistant working and measured. Apply once another person can run it, you can explain a retrieval failure, and your isolation tests pass.

**Weeks 9–16** · Add controlled actions, compare three approaches, train a small network and deploy. Start mock interviews in week 9. Keep applying while you learn.

**Weeks 17–18** · Test whether you can explain attention and solve a new problem independently. These weeks can run alongside interviews.

**Weekly budget** · 2 hours of study including the book, 5 hours of implementation and testing, 1 hour of review or applications. Across 18 weeks that gives 12 hours for the book, 24 for other study, 90 for hands-on work and 18 for review. AWS exam practice comes from the study budget if relevant. An imminent exam may require a lighter project week.

**Around work** · Sunday to Thursday from 6:45 to 7:20 am, use 24 minutes to study and 11 to recall or prepare your next test. Friday, build for two hours. Saturday after the gym, build for three hours and spend five minutes recording the result. Combine morning blocks for interviews as needed.

**If work gets busy** · Drop optional UI polish, MCP implementation and extra reading first. Keep evaluation, tests and the weekly explanation. Carry a failed check forward. If you can pass a check early, move ahead.

## One portfolio project

Build an Arabic and English support assistant for a fictional appointment platform. A customer can ask about policy, look up their booking and request a reschedule. Use synthetic records and invented policies for two companies. Never use employer data. Use Python, FastAPI, pytest, PostgreSQL with pgvector, one model provider and a small Next.js UI. Start with local fixtures. Keep cloud resources temporary and cap requests in the app.

**Data plan** · Use four intents across both languages. Keep a small development set of 40 tickets, 20 reserved final tickets and a separate training set of 60 or more. Group translations and paraphrases in the same split. Keep a separate retrieval benchmark of 20 policy questions. Use synthetic data to learn the process. It cannot establish real customer performance.

## Grokking AI Applications • Andrea De Mauro

Read alongside the project. Cover all eight chapters selectively. The 12 hours include reading, sketches and recall. Programming comes from the five-hour weekly build budget. Each book session replaces other reading that week. Use Langflow and KNIME diagrams to understand data flow, then implement the idea in Python.

**Depth rule** · Close the book and predict a failure. Draw the data flow, run one test and explain the result. If you can do that, move on. If you cannot, revisit the relevant section using the next study block. The times are estimates, not deadlines.

## Phase 1 • Python and measurable AI

- [ ] Phase 1 complete after weeks 1–4

### Week 01 • Python for a TypeScript developer

**Study** · Book 45 min · Other study 75 min · Build 5 h · Review 1 h

- [ ] Parse 10 bilingual tickets into typed objects and reject malformed JSON. Start with one Arabic and one English cancellation request. If you can handle both with tests in 45 minutes, skip CS50P and start the endpoint.

**[CS50P](https://cs50.harvard.edu/python/)**

📝 **How to use this resource**

- ✅ Select exceptions, libraries and unit tests.
- ❌ Skip the certificate and familiar control flow.
- 🎯 Write tests for missing fields and invalid values. Run them from a clean environment.

**[Grokking AI Applications · Chapter 1 · 45 min](https://livebook.manning.com/book/grokking-ai-applications/chapter-1)**

📝 **How to use this resource**

- ✅ Read the conceptual introduction. Separate model behavior from application logic.
- ❌ Defer architecture details.
- [ ] 🎯 Draw the path from an Arabic question to a response and mark two failure points.

- [ ] Week 01 complete • Save the result and explain one decision without notes.

### Week 02 • First model integration

**Study** · Book 45 min · Other study 75 min · Build 5 h · Review 1 h

- [ ] Build POST /triage with a fixed intent schema and one model call. Mock it in CI.

**[FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/)**

📝 **How to use this resource**

- ✅ Read request bodies, response models, async handlers and testing.
- ❌ Skip frontend and database tutorials.
- 🎯 Demonstrate valid output, malformed output and a timeout with bounded retries.

**[Grokking AI Applications · Chapter 2 · 45 min](https://livebook.manning.com/book/grokking-ai-applications/chapter-2)**

📝 **How to use this resource**

- ✅ Trace the support assistant example and identify inputs, model calls and outputs.
- ❌ Skip Langflow installation.
- [ ] 🎯 Map each block to your API and identify what the server validates.

- [ ] Week 02 complete • Save the result and explain one decision without notes.

### Week 03 • How LLMs fail

**Study** · Book 90 min · Other study 30 min · Build 5 h · Review 1 h

- [ ] Compare two prompts on 10 Arabic and 10 English tickets. Record tokens, latency and wrong answers.

**[Karpathy • Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g)**

📝 **How to use this resource**

- ✅ Spend 30 minutes on the training and inference segments. Explain context limits.
- ❌ Defer training your own model.
- 🎯 Show one confident mistake and explain why valid JSON still failed.

**[Grokking AI Applications · Chapter 3 · 90 min](https://livebook.manning.com/book/grokking-ai-applications/chapter-3)**

📝 **How to use this resource**

- ✅ Read the prompt design sections closely. Change only the examples in one prompt.
- ❌ Skip repetitive editor instructions.
- [ ] 🎯 Predict which mistake the examples should fix. Test the prediction in both languages.

- [ ] Week 03 complete • Save the result and explain one decision without notes.

### Week 04 • Evaluation before more features

**Study** · Book 30 min · Other study 90 min · Build 5 h · Review 1 h

- [ ] Expand the 20 examples to 40 development cases. Create 20 separate held-out cases, balanced by language. Set their expected intents now and seal them until week 15.

**[Hamel Husain • Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/)**

📝 **How to use this resource**

- ✅ Read the error analysis and evaluation examples.
- ❌ Defer automated judging.
- 🎯 Run one command on the 40 development tickets. Report counts by language and intent and preserve three failures.

**[Grokking AI Applications · Chapter 3 · 30 min](https://livebook.manning.com/book/grokking-ai-applications/chapter-3)**

📝 **How to use this resource**

- ✅ Revisit your weakest prompt example after reviewing failures.
- ❌ Avoid changing several variables at once.
- [ ] 🎯 Save a failing case and explain whether its cause is ambiguity or a prompt defect.

- [ ] Week 04 complete • Save the result and explain one decision without notes.

## Phase 2 • Search and a working demonstration

- [ ] Phase 2 complete after weeks 5–8

### Week 05 • Statistics and a baseline

**Study** · Book 0 min · Other study 120 min · Build 5 h · Review 1 h

- [ ] Write a keyword baseline. Compare it with your model on the same 40 cases. Calculate precision and recall for rescheduling. Compare the same scores by language. Explain sampling bias and why a single error moves a small sample noticeably.

**[Google ML Crash Course](https://developers.google.com/machine-learning/crash-course)**

📝 **How to use this resource**

- ✅ Select logistic regression, decision thresholds and precision versus recall. Compute both conditional probabilities by hand.
- ❌ Defer advanced modules.
- 🎯 Explain the cost of a false positive. Report raw counts alongside percentages for small groups.

- [ ] Week 05 complete • Save the result and explain one decision without notes.

### Week 06 • Search before generation

**Study** · Book 90 min · Other study 30 min · Build 5 h · Review 1 h

- [ ] Write 12 short policies across two tenants. Link 20 development questions to their correct sections. Compare keyword and vector search. Compute cosine similarity for two short vectors by hand. Explain the effect of normalization.

**[pgvector](https://github.com/pgvector/pgvector)**

📝 **How to use this resource**

- ✅ Read vector storage, distance and nearest-neighbor queries.
- ❌ Skip approximate indexes for this small dataset.
- 🎯 Count how often the correct section appears in the top three, by language. Explain two misses.

**[Grokking AI Applications · Chapter 4 · 90 min](https://livebook.manning.com/book/grokking-ai-applications/chapter-4)**

📝 **How to use this resource**

- ✅ Study 4.1 and trace ingestion and retrieval in 4.2. Work through one chunk by hand.
- ❌ Skip visual editor setup.
- [ ] 🎯 Explain why the nearest chunk might answer the wrong policy question.

- [ ] Week 06 complete • Save the result and explain one decision without notes.

### Week 07 • Grounded bilingual answers

**Study** · Book 60 min · Other study 60 min · Build 5 h · Review 1 h

- [ ] Generate answers with section IDs. Separate tenants before retrieval. Add questions that the policies cannot answer.

**[LlamaIndex](https://docs.llamaindex.ai/)**

📝 **How to use this resource**

- ✅ Use the retrieval overview only if you need a second explanation after chapter 4.
- ❌ Keep your existing stack. Skip framework migration.
- 🎯 Review each citation manually. Record retrieval misses separately from unsupported answers. Test cross-tenant queries.

**[Grokking AI Applications · Chapter 4 · 60 min](https://livebook.manning.com/book/grokking-ai-applications/chapter-4)**

📝 **How to use this resource**

- ✅ Study 4.3–4.5. Compare the code path with your retrieval function.
- ❌ Skip framework migration.
- [ ] 🎯 Demonstrate correct retrieval followed by an unsupported answer.

- [ ] Week 07 complete • Save the result and explain one decision without notes.

### Week 08 • First public demonstration

**Study** · Book 0 min · Other study 120 min · Build 5 h · Review 1 h

- [ ] Package the API and database. Record a 90-second demo showing an Arabic answer, an English answer and an appropriate refusal. Use the API interface if time is tight.

**[Docker Python guide](https://docs.docker.com/guides/python/)**

📝 **How to use this resource**

- ✅ Use the containerization and testing examples as a reference.
- ❌ Skip Docker basics you know.
- 🎯 Verify a clean start from the README. Publish results and limitations. Apply to two relevant roles once the demo and isolation checks pass.

- [ ] Week 08 complete • Save the result and explain one decision without notes.

## Phase 3 • Controlled actions and model training

- [ ] Phase 3 complete after weeks 9–12

### Week 09 • Tool calling and workflow design

**Study** · Book 90 min · Other study 30 min · Build 5 h · Review 1 h

- [ ] Add a read-only booking lookup. Resolve identity on the server. Reject unauthorized bookings.

**[Anthropic • Building effective agents](https://www.anthropic.com/research/building-effective-agents)**

📝 **How to use this resource**

- ✅ Read the routing and tool design sections. Spend the review hour explaining your architecture aloud.
- ❌ Defer multi-agent orchestration.
- 🎯 Show success, missing record, wrong owner and tool timeout. Explain which steps should stay deterministic.

**[Grokking AI Applications · Chapter 5 · 90 min](https://livebook.manning.com/book/grokking-ai-applications/chapter-5)**

📝 **How to use this resource**

- ✅ Study 5.1–5.2 and 5.5–5.7. Trace a tool choice and the returned result.
- ❌ Skim the travel example.
- [ ] 🎯 Explain why a valid tool argument still requires an ownership check.

- [ ] Week 09 complete • Save the result and explain one decision without notes.

### Week 10 • Safe actions and optional MCP

**Study** · Book 60 min · Other study 60 min · Build 5 h · Review 1 h

- [ ] Add a simulated reschedule with explicit confirmation and an idempotency key. Bind approval to the exact booking and slot.

**[Model Context Protocol](https://modelcontextprotocol.io/docs/learn/architecture)**

📝 **How to use this resource**

- ✅ Read clients, servers and tools. Expose lookup through MCP only if time remains.
- ❌ Skip building a second client.
- 🎯 Test cancellation, changed slot, repeat requests and attempted instructions inside retrieved text. Verify the database state.

**[Grokking AI Applications · Chapter 5 · 60 min](https://livebook.manning.com/book/grokking-ai-applications/chapter-5)**

📝 **How to use this resource**

- ✅ Revisit tool execution. Trace retries when a booking change succeeds but the response is lost.
- ❌ Skip extra integrations.
- [ ] 🎯 Show how duplicate submissions produce one change.

- [ ] Week 10 complete • Save the result and explain one decision without notes.

### Week 11 • Classical ML experiment

**Study** · Book 60 min · Other study 60 min · Build 5 h · Review 1 h

- [ ] Write a separate small training set of at least 60 tickets. Keep paraphrase families together and separate from evaluation. Fit preprocessing on training data only. Use a training-only validation split for tuning. Inspect the top weighted words and explain one surprising feature.

**[scikit-learn • Text classification example](https://scikit-learn.org/stable/auto_examples/text/plot_document_classification_20newsgroups.html)**

📝 **How to use this resource**

- ✅ Study TF-IDF and classification pipelines. Use a logistic regression classifier.
- ❌ Skip exhaustive tuning.
- 🎯 Compare rules, classifier and LLM on the development set. Explain sample bias, overfitting and when the cheaper model wins.

**[Grokking AI Applications · Chapter 6 · 60 min](https://livebook.manning.com/book/grokking-ai-applications/chapter-6)**

📝 **How to use this resource**

- ✅ Read 6.1–6.2 and 6.5. Compare routing, fixed sequences and agent decisions.
- ❌ Skip the multi-agent tutorial.
- [ ] 🎯 Justify which requests should bypass an LLM using your baseline results.

- [ ] Week 11 complete • Save the result and explain one decision without notes.

### Week 12 • Train a small neural network

**Study** · Book 0 min · Other study 120 min · Build 5 h · Review 1 h

- [ ] Reuse the training split. Fit a small PyTorch network on the same training-only TF-IDF features. Run a forward pass, cross-entropy loss, backward pass and optimizer step. Plot training and validation loss.

**[PyTorch • Optimization](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html)**

📝 **How to use this resource**

- ✅ Run the training loop. Inspect a gradient and a weight before and after one update. Double the learning rate and compare.
- ❌ Skip GPU setup. Tiny data is sufficient to observe training dynamics.
- 🎯 Explain loss, gradients and overfitting from your curves. Compare against week 11 and defend keeping the simpler model if it wins.

- [ ] Week 12 complete • Save the result and explain one decision without notes.

## Phase 4 • Deployment and interviews

- [ ] Phase 4 complete after weeks 13–16

### Week 13 • AWS deployment

**Study** · Book 105 min · Other study 15 min · Build 5 h · Review 1 h

- [ ] Deploy a temporary authenticated demo on AWS using a familiar container host. Use a restricted role, secrets, request limits and a cost alert.

**[Amazon Bedrock guide](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html)**

📝 **How to use this resource**

- ✅ Spend 15 minutes checking permissions and inference for your deployment. Reuse your existing provider if appropriate.
- ❌ Avoid a second model provider if your first already works.
- 🎯 Run a smoke test, inspect logs for sensitive content and demonstrate teardown. Keep a recording for interviews.

**[Grokking AI Applications · Chapter 8 · 105 min](https://livebook.manning.com/book/grokking-ai-applications/chapter-8)**

📝 **How to use this resource**

- ✅ Read 8.1–8.2 and 8.4–8.6. Map serving, orchestration and recovery to AWS.
- ❌ Skim the travel app tutorial.
- [ ] 🎯 Explain a rollback and demonstrate how to stop the deployment.

- [ ] Week 13 complete • Save the result and explain one decision without notes.

### Week 14 • Measure operating costs

**Study** · Book 45 min · Other study 75 min · Build 5 h · Review 1 h

- [ ] Replay the same development traffic before and after one change, such as caching policy embeddings. Track p50, p95, token use and estimated cost per successful task.

**[Amazon CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html)**

📝 **How to use this resource**

- ✅ Use logs and metrics for latency, errors and call counts.
- ❌ Skip custom dashboard design.
- 🎯 Report sample size, model version and quality changes. Explain invalidation on policy updates and isolation between tenants.

**[Grokking AI Applications · Chapter 7 · 45 min](https://livebook.manning.com/book/grokking-ai-applications/chapter-7)**

📝 **How to use this resource**

- ✅ Return to 7.2–7.3 for batch data flow and code. Trace one record through a batch.
- ❌ Skip KNIME installation.
- [ ] 🎯 Explain how policy updates invalidate cached embeddings for only the correct tenant.

- [ ] Week 14 complete • Save the result and explain one decision without notes.

### Week 15 • Release evaluation

**Study** · Book 0 min · Other study 120 min · Build 5 h · Review 1 h

- [ ] Freeze the version. Add expected sources and actions to the 20 sealed cases before scoring. Run the workflow once. Assess intent on every case, citations on policy cases and state changes on action cases. Keep safety tests separate.

**[Google ML Crash Course • Generalization](https://developers.google.com/machine-learning/crash-course/overfitting)**

📝 **How to use this resource**

- ✅ Review splits, leakage and overfitting.
- ❌ Skip new model experiments this week.
- 🎯 Explain why one mistake changes the overall score by five percentage points. Publish exact counts, language gaps, citation errors and failures. Block release on any unauthorized action or data leak. Use fresh cases after tuning.

- [ ] Week 15 complete • Save the result and explain one decision without notes.

### Week 16 • Interview and application sprint

**Study** · Book 0 min · Other study 120 min · Build 5 h · Review 1 h

- [ ] Draw the architecture from memory. Practice a Python exercise, a design interview and a five-minute failure analysis.

**[AWS MLA-C02 exam guide](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-02/machine-learning-engineer-associate-02.html)**

📝 **How to use this resource**

- ✅ Use the domains as system design prompts. Explain choices and alternatives.
- ❌ Skip new certifications until you identify a hiring gap.
- 🎯 Publish a case study and two measured CV bullets. Apply to three targeted roles and record feedback.

- [ ] Week 16 complete • Save the result and explain one decision without notes.

## Phase 5 • Independent engineering

- [ ] Phase 5 complete after weeks 17–18

### Week 17 • Attention from first principles

**Study** · Book 0 min · Other study 120 min · Build 5 h · Review 1 h

- [ ] Build single-head attention for three tokens in PyTorch. Compute scaled query-key scores, apply a causal mask, normalize with softmax and multiply by values. Perturb the last token.

**[The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)**

📝 **How to use this resource**

- ✅ Trace the dimensions through one head. Compare a masked decoder with an encoder.
- ❌ Skip training a complete transformer.
- 🎯 Verify masked future tokens have zero weight and the first output stays unchanged. Explain how attention inside a model differs from document retrieval.

- [ ] Week 17 complete • Save the result and explain one decision without notes.

### Week 18 • Transfer test and hiring decision

**Study** · Book 0 min · Other study 120 min · Build 5 h · Review 1 h

- [ ] Start a fresh repo. In two hours, build a bilingual bug-report router for a new domain without a tutorial. Use 12 new examples, a rule baseline and one alternative. Spend the remaining build time testing invalid input, measuring errors and fixing one weakness.

**[Google ML Crash Course • Classification](https://developers.google.com/machine-learning/crash-course/classification)**

📝 **How to use this resource**

- ✅ After the timed exercise, review the metric you chose. Explain the impact of missed urgent bugs.
- ❌ Skip new tools and framework changes.
- 🎯 Give a ten-minute walkthrough without notes. Explain your baseline, an error, cost, privacy and what you would measure with real users. Repeat any failed skill on a new example.

- [ ] Week 18 complete • Save the result and explain one decision without notes.

## Interview readiness

- [ ] Implement a typed API with tests and explain async failure handling without a tutorial.
- [ ] Trace one Arabic question from retrieval through evidence, authorization and response.
- [ ] Explain a wrong answer using logs and show a regression test for it.
- [ ] Defend the simplest architecture using measured quality, latency and cost.
- [ ] Show a rejected unauthorized action and prove that no record changed.

**CV template** · Built a bilingual support system evaluated on [N] cases. Changed [component], moving [metric] from [A] to [B] on [split], with [trade-off]. Fill in measured results only.

**Next specialization** · If interviews require model training, spend another 6–8 weeks on PyTorch training loops, fine-tuning a small classifier and experiment tracking. For product roles, use interview feedback to choose the next improvement.
