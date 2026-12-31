# AGENTS.md

Instructions for AI coding agents working in this repository.

This is a hands-on learning lab for multi-agent systems with LangChain and
LangGraph. [docs/master-plan.md](docs/master-plan.md) is the source of truth for
scope, architecture, roadmap and current status. Read its "Current Project
Status" section before starting work.

## Setup

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Quality checks

Run all of these before committing. CI runs the same commands.

```bash
ruff check .
ruff format --check .
mypy src/
pytest -v --cov=multi_agent_lab --cov-report=term-missing
```

## How to work with the user

The goal is understanding, not only working code.

- Work in small increments, one concept at a time. Avoid large code dumps.
- Explain what a component is for, why the technology is used, and the
  important design decisions.
- Check the result of each step before starting the next.
- When something fails, explain the root cause as well as the fix.
- Stay within the current phase. Do not build later phases early.

## Code rules

- Target Python 3.12. Application code lives in `src/multi_agent_lab/` and must
  pass mypy in strict mode.
- Add tests with every change. Unit tests go in `tests/unit/` and must not call
  external LLM APIs; mock the model instead.
- Keep agent logic independent of any LLM provider. Provider-specific code
  belongs in the provider layer.
- Keep models, agents, orchestration, memory and tools in separate modules, as
  laid out in section 5 of the master plan. Create a directory only when it has
  real content.
- Define graph state with explicit, typed schemas.
- Start with the simplest design. Add an agent only when separating it adds
  value.
- Declare dependencies in `pyproject.toml`.

## Git workflow

- Use the user's personal Gmail GitHub account for this repository, not a work
  account. `gh auth status` lists usernames, not emails: the right account is
  the one that owns this repository, shown in `git remote -v`. If another
  account is active, change it with `gh auth switch --user <repository-owner>`
  and leave it active afterwards.
- Never commit, push or merge directly to `main`.
- Before changing any file, create a branch from an up-to-date `main`, such as
  `feature/llm-provider-layer`.
- Changes reach `main` only through a pull request, after CI passes.
- A human approves every merge.
- Use short prefixed commit messages, such as `feat:`, `fix:`, `docs:`, `test:`
  or `chore:`.

## Security

- This repository is public. Never commit API keys, credentials, `.env` files,
  or personal or client information.
- Read secrets from environment variables. List variable names with placeholder
  values in `.env.example`.
- Ask before taking consequential or irreversible actions.

## Documentation

Update the master plan when a phase is completed or an architectural decision
changes, not after every small change.
