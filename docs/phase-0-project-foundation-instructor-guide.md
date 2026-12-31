# Phase 0 --- Project Foundation

## Instructor Guide and Hands-on Workshop

**Project:** Multi-Agent Orchestration Lab\
**Phase:** 0 --- Project Foundation\
**Primary outcome:** A reproducible Python repository with a working
local environment, baseline configuration, unit tests, quality tooling,
and GitHub Actions CI.

------------------------------------------------------------------------

## 1. Workshop overview

### 1.1 Purpose

Before building agents or orchestration graphs, establish a reliable
engineering foundation. This phase creates the repository structure and
development workflow that later phases will extend.

Participants will learn how to:

-   create and clone a GitHub repository;
-   create and activate a Python virtual environment;
-   define project metadata and dependencies in `pyproject.toml`;
-   organize Python source code and tests;
-   implement a small immutable application configuration object;
-   run formatting, linting, type checking, and unit tests locally;
-   configure GitHub Actions to run the same checks automatically;
-   work with feature branches, commits, pushes, and pull requests;
-   diagnose common GitHub authentication and permission issues.

### 1.2 Suggested duration

**2.5--3.5 hours**, depending on participants' familiarity with Python,
Git, and GitHub.

  Section                                 Suggested time
  ------------------------------------- ----------------
  Repository and Git workflow                     20 min
  Python environment and dependencies             25 min
  Project structure and configuration             30 min
  Tests and quality tooling                       30 min
  GitHub Actions CI                               30 min
  Commit, push, and pull request                  25 min
  Review and discussion                           15 min

### 1.3 Prerequisites

-   Git installed.
-   Python 3.12 available.
-   GitHub account with permission to create or contribute to the
    workshop repository.
-   Terminal and code editor (VS Code recommended).
-   Basic familiarity with Python and command-line commands.

The examples use macOS/Linux shell syntax. Windows users can use
PowerShell with equivalent commands; virtual-environment activation
differs and is shown below.

### 1.4 Definition of done

Phase 0 is complete when:

-   [ ] The repository exists on GitHub.
-   [ ] The project has a documented directory structure.
-   [ ] Python 3.12 virtual environment works locally.
-   [ ] Dependencies can be installed from project metadata.
-   [ ] The application configuration module is in place.
-   [ ] Unit tests pass locally.
-   [ ] Ruff linting and formatting checks pass.
-   [ ] Mypy type checking passes.
-   [ ] GitHub Actions runs the checks successfully.
-   [ ] Changes are submitted through a pull request.
-   [ ] The pull request is reviewed and merged into `main`.
-   [ ] Project documentation reflects the completed phase.

------------------------------------------------------------------------

## 2. Target repository structure

``` text
multi-agent-orchestration-lab/
├── .github/
│   └── workflows/
│       └── ci.yml
├── docs/
│   └── master-plan.md
├── src/
│   └── multi_agent_lab/
│       ├── __init__.py
│       └── config.py
├── tests/
│   └── unit/
│       └── test_config.py
├── .gitignore
└── pyproject.toml
```

### Why this structure?

-   `.github/workflows/` stores GitHub Actions workflow definitions.
-   `docs/` contains project documentation and the master plan.
-   `src/` uses the Python `src` layout, separating installable
    application code from repository-level files.
-   `tests/` contains automated tests. Unit tests are grouped under
    `tests/unit/`.
-   `.gitignore` prevents local and generated files from being
    committed.
-   `pyproject.toml` is the central configuration file for package
    metadata, dependencies, and development tools.

Directories for future phases may be added when needed, for example
`agents/`, `integrations/`, `memory/`, `models/`, `orchestration/`, and
`tools/`. Git tracks files, not empty directories, so empty directories
will not appear in the repository.

------------------------------------------------------------------------

## 3. Create the GitHub repository

### 3.1 Create a repository

On GitHub:

1.  Select **New repository**.
2.  Enter a name, for example `multi-agent-orchestration-lab`.
3.  Add a short description.
4.  Choose public or private visibility according to workshop
    requirements.
5.  If creating the initial structure locally, create an empty
    repository without an automatically generated README, `.gitignore`,
    or license. This avoids unnecessary initial-history reconciliation.
6.  Create the repository.

Record the repository URL:

``` text
https://github.com/<github-owner>/multi-agent-orchestration-lab.git
```

Replace `<github-owner>` with the actual repository owner.

### 3.2 Clone the repository

``` bash
cd ~/Desktop
git clone https://github.com/<github-owner>/multi-agent-orchestration-lab.git
cd multi-agent-orchestration-lab
```

Check the remote:

``` bash
git remote -v
```

The repository URL should appear for both `fetch` and `push`.

### 3.3 Create a working branch

``` bash
git switch -c bootstrap/project-foundation
```

Verify:

``` bash
git branch --show-current
```

Expected:

``` text
bootstrap/project-foundation
```

**Teaching point:** do not develop directly on `main`. A working branch
isolates changes and allows them to be proposed through a pull request.

------------------------------------------------------------------------

## 4. Set up Python

### 4.1 Verify Python 3.12

``` bash
python3.12 --version
```

Expected output:

``` text
Python 3.12.x
```

If Python 3.12 is not installed on macOS, one possible installation
method is:

``` bash
brew install python@3.12
```

Then verify:

``` bash
which python3.12
```

The environment used to prepare this guide had Python 3.12.16 installed
through Homebrew.

### 4.2 Create a virtual environment

From the repository root:

``` bash
python3.12 -m venv .venv
```

A virtual environment isolates the project's Python packages from
system-level packages and other projects.

### 4.3 Activate the virtual environment

macOS/Linux:

``` bash
source .venv/bin/activate
```

Windows PowerShell:

``` powershell
.\.venv\Scripts\Activate.ps1
```

The terminal prompt should indicate that the virtual environment is
active, commonly with `(.venv)`.

### 4.4 Verify the active interpreter

``` bash
python --version
which python
```

The Python executable should resolve to the repository's `.venv`
directory, for example:

``` text
Python 3.12.x
.../multi-agent-orchestration-lab/.venv/bin/python
```

**Teaching point:** use `python` after activating the environment. This
reduces the risk of installing packages into a different Python
interpreter.

### 4.5 Upgrade pip

``` bash
python -m pip install --upgrade pip
```

Using `python -m pip` ensures pip runs under the currently active
interpreter.

------------------------------------------------------------------------

## 5. Configure project metadata and dependencies

Create `pyproject.toml` in the repository root:

``` toml
[build-system]
requires = ["setuptools>=75"]
build-backend = "setuptools.build_meta"

[project]
name = "multi-agent-orchestration-lab"
version = "0.1.0"
description = "Hands-on multi-agent orchestration learning lab"
requires-python = ">=3.12"
dependencies = [
    "langchain",
    "langgraph",
    "langchain-groq",
    "langchain-google-genai",
    "langchain-ollama",
    "python-dotenv",
]

[project.optional-dependencies]
dev = [
    "pytest",
    "pytest-cov",
    "ruff",
    "mypy",
]

[tool.setuptools.packages.find]
where = ["src"]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["src"]

[tool.ruff]
line-length = 88
target-version = "py312"

[tool.mypy]
python_version = "3.12"
strict = true
```

### 5.1 Understand the sections

  -----------------------------------------------------------------------
  Section                             Purpose
  ----------------------------------- -----------------------------------
  `[build-system]`                    Defines how the Python package is
                                      built.

  `[project]`                         Defines package name, version,
                                      Python requirement, and runtime
                                      dependencies.

  `[project.optional-dependencies]`   Defines optional dependency groups.
                                      The `dev` group contains
                                      development and test tools.

  `[tool.setuptools.packages.find]`   Tells setuptools to find packages
                                      under `src/`.

  `[tool.pytest.ini_options]`         Configures pytest discovery and the
                                      Python import path.

  `[tool.ruff]`                       Configures Ruff's line length and
                                      Python target version.

  `[tool.mypy]`                       Configures Mypy; strict mode
                                      enables a stronger set of type
                                      checks.
  -----------------------------------------------------------------------

### 5.2 Install the project and development dependencies

With `.venv` activated:

``` bash
python -m pip install -e ".[dev]"
```

The `-e` option installs the local project in editable mode. Changes to
source files are available without reinstalling the package.

The `.[dev]` expression installs the project plus the optional
development dependencies.

### 5.3 Verify the frameworks

``` bash
python -c "import langchain, langgraph; print('Frameworks installed successfully')"
```

Expected:

``` text
Frameworks installed successfully
```

**Teaching point:** dependency declarations belong in `pyproject.toml`.
Avoid relying on undocumented manual package installations that another
developer or CI runner cannot reproduce.

------------------------------------------------------------------------

## 6. Add `.gitignore`

Create or update `.gitignore`:

``` gitignore
# Python
__pycache__/
*.py[cod]
*.egg-info/

# Virtual environments
.venv/
venv/
env/

# Environment variables and secrets
.env
.env.*
!.env.example

# Testing
.pytest_cache/
.coverage
htmlcov/

# Linters and type checkers
.ruff_cache/
.mypy_cache/
.dmypy.json

# Build artifacts
build/
dist/

# IDE
.vscode/
.idea/

# OS
.DS_Store
```

### Why these entries matter

-   Python bytecode and cache directories are generated locally.
-   Virtual environments are machine-specific and should not be
    committed.
-   `.env` files may contain API keys or other secrets.
-   Test and linter caches are reproducible outputs.
-   Build artifacts can be regenerated.
-   IDE and operating-system files are usually personal rather than
    application source.

The exception `!.env.example` allows a safe example environment file to
be committed. It should contain variable names and placeholder values
only, never real credentials.

**Security reminder:** never commit provider API keys, passwords, access
tokens, or private keys.

------------------------------------------------------------------------

## 7. Create the initial application package

### 7.1 Add `__init__.py`

Create:

``` text
src/multi_agent_lab/__init__.py
```

It can be empty for now. This file marks `multi_agent_lab` as a Python
package.

### 7.2 Add the configuration module

Create `src/multi_agent_lab/config.py`:

``` python
"""Project configuration."""

from dataclasses import dataclass


@dataclass(frozen=True)
class AppConfig:
    """Application configuration."""

    app_name: str = "Multi-Agent Orchestration Lab"
    version: str = "0.1.0"
    default_model_provider: str = "groq"
```

### 7.3 Explain the design

-   `dataclass` generates common class methods, including an
    initializer.
-   `frozen=True` makes instances immutable after creation.
-   Defaults provide a minimal baseline configuration.
-   `default_model_provider` records the initial provider choice. It
    does not yet create a model client or make an API call.

Example:

``` python
from multi_agent_lab.config import AppConfig

config = AppConfig()

print(config.app_name)
print(config.default_model_provider)
```

Expected output:

``` text
Multi-Agent Orchestration Lab
groq
```

**Teaching point:** keep this first configuration intentionally small.
Provider credentials, model parameters, and environment-specific
configuration can be introduced in later phases.

------------------------------------------------------------------------

## 8. Add unit tests

Create `tests/unit/test_config.py`:

``` python
from multi_agent_lab.config import AppConfig


def test_app_config_has_expected_defaults() -> None:
    config = AppConfig()

    assert config.app_name == "Multi-Agent Orchestration Lab"
    assert config.version == "0.1.0"
    assert config.default_model_provider == "groq"


def test_app_config_is_immutable() -> None:
    config = AppConfig()

    try:
        config.version = "0.2.0"
        assert False, "AppConfig should be immutable"
    except AttributeError:
        pass
```

### 8.1 What is being tested?

**Test 1 --- defaults:** confirms that a new `AppConfig` instance
contains the expected default values.

**Test 2 --- immutability:** confirms that assigning a new value to a
frozen dataclass field raises `AttributeError`.

The tests are intentionally simple. The goal is to establish a working
test setup and a first example of automated verification, not to build
application functionality.

### 8.2 Run tests

``` bash
pytest -v
```

Expected result:

``` text
2 passed
```

### 8.3 Run tests with coverage

``` bash
pytest -v --cov=multi_agent_lab --cov-report=term-missing
```

The initial configuration module may show 100% coverage because it is
very small. This is not evidence of broad application quality: coverage
is meaningful only in the context of the amount and importance of code
being tested.

------------------------------------------------------------------------

## 9. Run local quality checks

Run each command from the repository root with `.venv` activated.

### 9.1 Ruff linting

``` bash
ruff check .
```

Ruff checks code for a range of common errors and style issues.

### 9.2 Ruff formatting check

``` bash
ruff format --check .
```

This verifies that files conform to Ruff's formatting rules. It does not
modify files.

To apply formatting:

``` bash
ruff format .
```

Then run the check again.

### 9.3 Mypy type checking

``` bash
mypy src/
```

Mypy checks type consistency in source code. The project configuration
enables strict mode.

### 9.4 Run the full local quality sequence

``` bash
ruff check .
ruff format --check .
mypy src/
pytest -v --cov=multi_agent_lab --cov-report=term-missing
```

All commands should pass before the changes are committed.

**Workshop discussion:** local checks provide fast feedback. CI repeats
these checks in a clean hosted environment so the result does not depend
only on one developer's machine.

------------------------------------------------------------------------

## 10. Configure GitHub Actions CI

Create `.github/workflows/ci.yml`:

``` yaml
name: CI

on:
  push:
    branches:
      - main
      - "bootstrap/**"
      - "feature/**"
  pull_request:
    branches:
      - main

permissions:
  contents: read

jobs:
  quality-checks:
    name: Python Quality Checks
    runs-on: ubuntu-latest

    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          python -m pip install -e ".[dev]"

      - name: Lint with Ruff
        run: ruff check .

      - name: Check formatting
        run: ruff format --check .

      - name: Type check with Mypy
        run: mypy src/

      - name: Run tests
        run: pytest -v --cov=multi_agent_lab --cov-report=term-missing
```

### 10.1 Understand the workflow

  -----------------------------------------------------------------------
  Element                             Meaning
  ----------------------------------- -----------------------------------
  `name: CI`                          Name displayed in GitHub Actions.

  `on.push`                           Runs when changes are pushed to the
                                      listed branches.

  `on.pull_request`                   Runs for pull requests targeting
                                      `main`.

  `permissions.contents: read`        Grants the workflow read-only
                                      repository content access.

  `runs-on: ubuntu-latest`            Uses a hosted Ubuntu runner.

  `actions/checkout`                  Checks out repository code.

  `actions/setup-python`              Configures Python 3.12.

  `cache: pip`                        Enables dependency caching for pip.

  Install step                        Installs the project and
                                      development dependencies.

  Ruff steps                          Check linting and formatting.

  Mypy step                           Checks source-code types.

  Pytest step                         Runs automated tests and reports
                                      coverage.
  -----------------------------------------------------------------------

### 10.2 Why run checks in CI?

A developer's local environment may contain cached dependencies,
untracked files, or configuration that is not present on another
machine. CI verifies the repository in a clean runner.

CI is not a replacement for local testing. It is an additional quality
gate shared by the team.

### 10.3 GitHub Actions and LangGraph are different

GitHub Actions is a CI automation service. It runs repository workflows
such as tests and linting.

LangGraph will be used in later phases to orchestrate application agents
and their state transitions. The two systems have different purposes.

------------------------------------------------------------------------

## 11. Review changes before committing

### 11.1 Check repository status

``` bash
git status --short
```

Review the files listed. Make sure `.env`, `.venv`, credentials, and
generated files are not included.

### 11.2 Inspect the diff

``` bash
git diff
```

For files already staged:

``` bash
git diff --cached
```

### 11.3 Stage the project files

For the initial foundation change:

``` bash
git add .gitignore .github docs pyproject.toml src tests
```

Stage files deliberately rather than blindly adding secrets or local
artifacts.

### 11.4 Check whitespace errors

``` bash
git diff --cached --check
```

Resolve any reported whitespace issues before committing.

### 11.5 Commit the changes

``` bash
git commit -m "chore: establish project foundation and CI pipeline"
```

A commit records a snapshot of staged changes in local Git history. It
does **not** automatically upload changes to GitHub.

### 11.6 Verify the commit

``` bash
git log -1 --oneline
git status
```

The commit now exists locally. The working tree should be clean if all
intended changes were committed.

------------------------------------------------------------------------

## 12. Push the branch to GitHub

### 12.1 Push the working branch

``` bash
git push -u origin bootstrap/project-foundation
```

The `-u` option sets the upstream tracking branch. Later pushes can
usually use:

``` bash
git push
```

### 12.2 Understand authentication and permissions

A successful local commit does not guarantee GitHub will accept a push.
GitHub must authenticate the user and confirm that the account has write
permission to the repository.

A `403` error commonly indicates that the authenticated account does not
have permission to write to the target repository.

The machine may have multiple GitHub accounts authenticated through
GitHub CLI (`gh`). The active account may differ from the account that
owns or has write access to the repository.

Check the active account:

``` bash
gh auth status
```

Switch to the account that has write access:

``` bash
gh auth switch --user <github-owner>
```

Then retry:

``` bash
git push -u origin bootstrap/project-foundation
```

If you temporarily switched accounts, switch back when finished:

``` bash
gh auth switch --user <previous-account>
```

**Important:** switching the GitHub CLI account can affect other `gh`
and HTTPS Git operations on the machine while that account is active.

Never paste access tokens, passwords, or private keys into workshop
notes, chat, or source files.

### 12.3 Verify the remote branch

After a successful push:

``` bash
git branch -vv
git ls-remote --heads origin bootstrap/project-foundation
```

You should also be able to see `bootstrap/project-foundation` in the
repository's GitHub branch list.

------------------------------------------------------------------------

## 13. Create a pull request

Once the branch is pushed:

1.  Open the repository on GitHub.
2.  Select **Pull requests**.
3.  Select **New pull request**.
4.  Set the base branch to `main`.
5.  Set the compare branch to `bootstrap/project-foundation`.
6.  Review the changed files and commit.
7.  Create the pull request.

Suggested title:

``` text
chore: establish project foundation and CI pipeline
```

Suggested description:

``` markdown
## Summary

- Established the Python 3.12 project structure.
- Added LangChain and LangGraph dependencies.
- Added the initial application configuration.
- Added unit tests for configuration defaults and immutability.
- Configured Ruff, Mypy, and Pytest.
- Added a GitHub Actions CI pipeline.
- Added the project master plan.

## Validation

- `ruff check .`
- `ruff format --check .`
- `mypy src/`
- `pytest -v --cov=multi_agent_lab --cov-report=term-missing`
```

### 13.1 Review the pull request

Before merging, confirm:

-   the base branch is `main`;
-   the source branch is `bootstrap/project-foundation`;
-   the intended files are included;
-   no secrets or local environment files are present;
-   CI checks have completed successfully;
-   GitHub reports no merge conflicts.

A pull request is a proposal to merge one branch into another. It
creates a review point and makes CI results visible before integration.

### 13.2 Merge the pull request

After review and successful checks, merge the PR using the repository's
agreed merge strategy.

For this workshop, a regular **Create a merge commit** strategy is
useful because it preserves the pull-request merge as a visible point in
Git history. A team may choose squash merge or rebase merge instead;
consistency is more important than treating one strategy as universally
correct.

After merging:

1.  Confirm the PR is marked **Merged**.
2.  Confirm the changes are present on `main`.
3.  Confirm the CI run for the updated `main` branch succeeds.
4.  Optionally delete the completed working branch on GitHub.

------------------------------------------------------------------------

## 14. Update the project documentation

The project uses `docs/master-plan.md` as its main roadmap and status
document.

After Phase 0 is merged:

1.  Update the Phase 0 status to complete.
2.  Record the repository foundation and CI setup.
3.  Record the validation results.
4.  Update the current project status and next phase.
5.  Commit and merge the documentation update if it is made after the
    initial PR.

The master plan should be updated at meaningful milestones, not after
every small command.

**Source of truth:** the version in the GitHub repository is
authoritative. A copy attached to a ChatGPT Project or another workspace
does not automatically synchronize with GitHub; refresh those copies
manually when needed.

------------------------------------------------------------------------

## 15. Troubleshooting guide

### Problem: `python3.12: command not found`

Python 3.12 is not available on the current PATH.

-   Verify installation.
-   Check `which python3.12`.
-   If using Homebrew on macOS, check the Homebrew installation and
    shell PATH.
-   Reopen the terminal after changing shell configuration.

### Problem: the wrong Python interpreter is active

Check:

``` bash
python --version
which python
```

Activate the repository environment again:

``` bash
source .venv/bin/activate
```

If the project directory was moved after the virtual environment was
created, recreate it from the new location:

``` bash
deactivate
rm -rf .venv
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

Only remove `.venv` after confirming it is the project's virtual
environment. Do not remove source files or repository data.

### Problem: `ModuleNotFoundError: No module named 'multi_agent_lab'`

Confirm that:

-   `.venv` is active;
-   the project is installed in editable mode;
-   `pyproject.toml` has the `src` package discovery configuration;
-   the package path and `__init__.py` exist.

Reinstall:

``` bash
python -m pip install -e ".[dev]"
```

### Problem: Ruff, Mypy, or Pytest is not found

The development dependencies may not be installed in the active
environment.

``` bash
python -m pip install -e ".[dev]"
```

Then verify:

``` bash
ruff --version
mypy --version
pytest --version
```

### Problem: `git diff --cached --check` reports whitespace

Inspect the indicated file and line. Remove unintended trailing spaces,
stage the corrected file again, and rerun:

``` bash
git add <file>
git diff --cached --check
```

### Problem: Git push returns `403`

This is generally an authentication or repository-permission issue, not
a Python or CI issue.

Check:

``` bash
gh auth status
git remote -v
```

Confirm that the authenticated GitHub account has write access to the
repository. If multiple accounts are configured, switch to the correct
account with `gh auth switch`.

Do not create another commit merely because a push failed. A failed push
does not remove the existing local commit.

### Problem: CI fails although local checks pass

Open the failed workflow run and inspect the first failing step.

Compare:

-   Python version;
-   dependency installation;
-   commands executed locally versus in CI;
-   files committed to Git;
-   environment variables or secrets required by the code.

Do not assume that a green local run means the CI configuration is
correct. CI verifies the repository independently.

### Problem: Git does not show an empty directory

This is expected. Git tracks files, not empty directories. Add a
meaningful file when the directory is needed.

------------------------------------------------------------------------

## 16. Instructor-led walkthrough

A suggested way to teach the phase is to ask participants to predict the
result before executing each command.

  -----------------------------------------------------------------------
  Exercise                            Ask participants
  ----------------------------------- -----------------------------------
  Clone repository                    What does `origin` represent?

  Create a branch                     Why not commit directly to `main`?

  Create `.venv`                      Why isolate dependencies?

  Install `.[dev]`                    What is the difference between
                                      runtime and development
                                      dependencies?

  Add `config.py`                     What does `frozen=True` change?

  Add unit tests                      What behavior does each test
                                      verify?

  Run Ruff                            What is linting versus formatting?

  Run Mypy                            What kinds of issues can type
                                      checking catch?

  Run CI                              Why repeat local checks on a clean
                                      runner?

  Commit                              What is stored in a commit?

  Push                                Why can a local commit exist when
                                      GitHub has no corresponding branch?

  Open a PR                           What are base and compare branches?

  Merge                               What changes after the PR is
                                      merged?
  -----------------------------------------------------------------------

### Suggested live demonstration

1.  Show the initial repository and explain the target structure.
2.  Create and activate `.venv`.
3.  Install dependencies from `pyproject.toml`.
4.  Run the initial tests and quality checks.
5.  Introduce a deliberate formatting or lint issue and show how Ruff
    detects it.
6.  Fix the issue and rerun the checks.
7.  Commit and push a clean branch.
8.  Open the PR and inspect CI.
9.  Review the changed files and merge only after checks pass.

For a group workshop, participants can work in pairs: one person drives
the terminal, while the other explains the expected effect of each
command.

------------------------------------------------------------------------

## 17. Knowledge check

Use these questions at the end of the session.

1.  What problem does a Python virtual environment solve?
2.  Why is the `src` layout useful?
3.  What is the difference between a runtime dependency and a
    development dependency?
4.  What does `frozen=True` do in the configuration dataclass?
5.  What is the difference between linting and formatting?
6.  What does Mypy check?
7.  Why should CI run tests in a clean environment?
8.  What is the difference between `git commit` and `git push`?
9.  What do the base and compare branches mean in a pull request?
10. What should you investigate first when a push returns HTTP 403?

### Suggested answers

1.  It isolates project dependencies from the system Python and other
    projects.
2.  It separates installable application code from repository-level
    files and reduces accidental import behavior from the repository
    root.
3.  Runtime dependencies are needed by the application; development
    dependencies support testing, linting, formatting, and type
    checking.
4.  It prevents fields from being reassigned after the dataclass
    instance is created.
5.  Linting identifies code issues; formatting applies or verifies
    consistent code layout.
6.  It checks type consistency and reports potential type-related
    errors.
7.  It verifies that the committed project can be installed and checked
    without relying on one developer's local state.
8.  `git commit` records changes in local history; `git push` sends
    commits to a remote repository.
9.  The base is the destination branch; the compare branch contains the
    proposed changes.
10. Check which GitHub account is authenticated and whether it has write
    permission to the target repository.

------------------------------------------------------------------------

## 18. Phase 0 completion checklist

-   [ ] GitHub repository created.
-   [ ] Repository cloned locally.
-   [ ] `bootstrap/project-foundation` branch created.
-   [ ] Python 3.12 verified.
-   [ ] `.venv` created and activated.
-   [ ] Project dependencies declared in `pyproject.toml`.
-   [ ] Project and development dependencies installed.
-   [ ] `.gitignore` configured.
-   [ ] `src/multi_agent_lab` package created.
-   [ ] `AppConfig` implemented.
-   [ ] Unit tests added.
-   [ ] Ruff linting passes.
-   [ ] Ruff formatting check passes.
-   [ ] Mypy passes.
-   [ ] Pytest passes.
-   [ ] GitHub Actions workflow added.
-   [ ] Local changes committed.
-   [ ] Branch pushed to GitHub.
-   [ ] Pull request created.
-   [ ] CI checks pass on the pull request.
-   [ ] Pull request reviewed and merged.
-   [ ] `docs/master-plan.md` updated.

------------------------------------------------------------------------

## 19. What comes next?

Phase 0 intentionally does not implement an agent, call an LLM, or
orchestrate multiple agents.

The next phase, **Phase 1 --- LLM Provider Layer**, can build on this
foundation by introducing a consistent interface for model providers
such as Groq, Gemini, and Ollama. The repository, environment,
dependencies, tests, and CI established here provide the engineering
baseline for that work.

**Key takeaway:** the purpose of Phase 0 is not to build AI
functionality. It is to make future AI engineering work reproducible,
testable, reviewable, and safe to collaborate on.
