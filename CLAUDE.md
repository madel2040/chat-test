# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Setup

Dependencies are pinned in `requirements.txt` and are not vendored. Create a virtualenv before doing anything else:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

The repo has no `.gitignore`. `.venv/` self-ignores (Python's `venv` writes one inside it), but `__pycache__/` and `.DS_Store` do not — they show up as untracked. Avoid `git add -A`.

## Running

```bash
.venv/bin/python agent.py                          # uses the default prompt
.venv/bin/python agent.py "What is 12 times 7?"    # argv is joined into the prompt
.venv/bin/python test.py                           # prints a hello line
```

`agent.py` exits early unless `OPENAI_API_KEY` is set in the environment.

## Architecture

`agent.py` is the whole application — a single-turn LangChain agent, invoked once per process and printing the final message.

The request path is: argv → `AgentRequest` (Pydantic) → `create_agent(...).invoke(...)` → print `result["messages"][-1].text`.

Two details worth knowing before editing:

- **Validation happens before the API key check.** `AgentRequest` normalizes the prompt (strips whitespace via a `mode="before"` validator) and bounds it to 1–2000 chars. A `ValidationError` is converted to a `SystemExit` with a readable message, so a bad prompt fails without ever reaching OpenAI.
- **Tools are plain functions.** `multiply` is passed directly to `create_agent`'s `tools=[...]`; its docstring and type hints are what the model sees. New tools follow the same pattern — no decorator or registry.

## Testing

`test.py` is a smoke test in name only: it prints a string and asserts nothing. There is no test runner configured and no test framework in `requirements.txt`. Treat "the tests pass" as meaning nothing about `agent.py`'s correctness, and prefer exercising the agent directly when verifying changes.

## Known issue

`agent.py` requests the model `openai:gpt-5.4-mini`, which does not appear to be a real OpenAI model ID (the family is `gpt-5` / `gpt-5-mini`). This has not been confirmed against the live API. Expect a model-not-found error at invoke time until it is corrected.
