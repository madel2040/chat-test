# CLAUDE.md

Guidance for AI assistants (and humans) working in this repository.

## What this is

A minimal command-line AI agent built on [LangChain](https://python.langchain.com/).
`agent.py` wires an OpenAI-backed agent to a single example tool (`multiply`),
validates the incoming prompt with Pydantic, and prints the model's final reply.
The repo is intentionally tiny — treat it as a starting scaffold, not a large
application.

## Layout

```
agent.py           # Main entry point: prompt validation + LangChain agent
test.py            # Standalone smoke test ("Hello from chat-test!")
requirements.txt   # Pinned runtime dependencies
```

There are no packages, sub-modules, or build system — everything lives at the
repo root.

## Running

```bash
pip install -r requirements.txt
export OPENAI_API_KEY=sk-...            # required; agent.py exits without it
python agent.py "What is 12 multiplied by 7?"
```

- The prompt is taken from CLI args joined by spaces; with no args it defaults
  to `"What is 12 multiplied by 7?"`.
- `python test.py` runs the smoke test and prints a greeting. There is no test
  framework (pytest, etc.) configured.

## Key conventions

- **Type hints everywhere.** Every function is fully annotated, including
  `-> None` returns. Match this style in new code.
- **Prompt validation via Pydantic.** User input is wrapped in the
  `AgentRequest` model (`prompt`: 1–2000 chars, stripped before validation).
  Add new input constraints as validators on this model rather than ad-hoc
  checks.
- **Fail fast with `SystemExit`.** Missing config (e.g. `OPENAI_API_KEY`) and
  invalid input raise `SystemExit` with a clear message instead of tracebacks.
- **Tools are plain functions with docstrings.** `multiply` shows the pattern:
  a typed function whose docstring describes it for the model. Register new
  tools by adding them to the `tools=[...]` list in `create_agent`.
- **Dependencies are pinned.** `requirements.txt` uses exact `==` versions.
  Keep versions pinned when adding or upgrading dependencies.
- **Model id lives inline.** The model is currently `openai:gpt-5.4-mini` in
  `create_agent`. Change it there if a different model is needed.

## Git workflow

- Default branch is `main`.
- Commit messages are short and imperative (e.g. "Add Pydantic prompt
  validation", "Add agent dependencies"), each describing one focused change.
- Keep changes small and self-contained, mirroring the existing history.

## Notes for future changes

- No linter, formatter, or CI is configured yet. If you add one, document the
  commands here.
- No `.gitignore` exists; add one before introducing virtualenvs, caches, or
  secrets to the tree.
- Never commit API keys — `OPENAI_API_KEY` is read from the environment by
  design.
