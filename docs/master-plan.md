# Multi-Agent Orchestration Lab
## Master Project Plan

**Version:** 1.0
**Status:** In Progress
**Repository:** https://github.com/epolozyukov/multi-agent-orchestration-lab
**Primary language:** Python 3.12
**Main frameworks:** LangChain + LangGraph

---

## 1. Project Vision

Build a hands-on, production-oriented Multi-Agent AI system to understand and implement modern agentic architectures.

The project is both a learning lab and a practical engineering portfolio.

The main objective is to understand how multiple specialized AI agents can collaborate, share state and memory, use tools, make decisions, execute tasks, and produce reliable results.

The implementation should progressively evolve from a simple Python application into a modular multi-agent platform with automated testing, CI/CD, observability, and evaluation.

### Learning objectives

- Understand the differences between LLM applications, AI agents, and multi-agent systems.
- Master LangChain and LangGraph.
- Design agent orchestration and communication patterns.
- Implement short-term state and long-term memory.
- Integrate multiple LLM providers.
- Implement tool calling and structured outputs.
- Build reliable testing and evaluation strategies.
- Integrate AI into software engineering workflows.
- Understand production deployment and operational concerns.
- Compare LangGraph with Google ADK and other agent frameworks.

---

## 2. Technology Stack

### Core

| Technology | Purpose |
|---|---|
| Python 3.12 | Main programming language |
| LangChain | LLM integrations, prompts, tools and structured output |
| LangGraph | Agent orchestration, state and workflows |
| Pydantic | Data validation and structured schemas |
| Python-dotenv | Environment configuration |

### LLM Providers

| Provider | Purpose |
|---|---|
| Groq | Primary hosted LLM provider |
| Google Gemini | Alternative hosted provider |
| Ollama | Local model execution |

The application should support switching providers without changing agent business logic.

### State and Memory

| Technology | Purpose |
|---|---|
| LangGraph State | Shared state during execution |
| LangGraph Checkpointer | Short-term conversational state and persistence |
| SQLite | Initial local checkpoint persistence |
| PostgreSQL | Future persistent storage |
| pgvector | Optional semantic/long-term memory |

### Engineering and Quality

- Pytest — unit and integration testing.
- Ruff — linting and formatting.
- Mypy — static type checking.
- LangSmith — optional tracing and evaluation.
- GitHub Actions — CI/CD automation.
- Docker — containerization.
- GitHub — source control, issues and pull requests.

---

## 3. Target Architecture

The initial conceptual architecture:

```text
                    USER REQUEST
                         |
                         v
                  SUPERVISOR AGENT
                         |
             +-----------+-----------+
             |           |           |
             v           v           v
         RESEARCHER   PLANNER    SPECIALIST
             |           |           |
             +-----------+-----------+
                         |
                         v
                  EXECUTOR AGENT
                         |
                         v
                   REVIEWER AGENT
                         |
                  +------+------+
                  |             |
                Accept        Revise
                  |             |
                  v             |
                RESULT <--------+
                  |
                  v
                 USER

       Shared State / Memory / Tools
```

### Initial agent responsibilities

**Supervisor Agent**
- Understand user intent.
- Decide which agents should participate.
- Route tasks.
- Monitor execution.
- Aggregate results.

**Researcher Agent**
- Collect information.
- Analyze available context.
- Return structured findings.

**Planner Agent**
- Break complex requests into smaller tasks.
- Define execution steps.
- Identify dependencies.

**Executor Agent**
- Execute assigned tasks.
- Use available tools.
- Return results and execution status.

**Reviewer Agent**
- Validate results.
- Identify missing information.
- Request revisions when necessary.

**Memory Component**
- Maintain conversation context.
- Persist relevant state.
- Retrieve previous information.

These are target responsibilities, not necessarily separate LLM calls in every workflow. Start simple and add agents only when their separation provides value.

---

## 4. Implementation Roadmap

### Phase 0 — Project Foundation

**Goal:** Establish a clean and testable Python project.

Tasks:
- [x] Create GitHub repository.
- [x] Clone repository locally.
- [x] Create bootstrap branch.
- [x] Create initial directory structure.
- [x] Install Python 3.12.
- [x] Configure virtual environment.
- [x] Create pyproject.toml.
- [x] Configure .gitignore.
- [x] Install LangChain and LangGraph.
- [x] Create initial AppConfig.
- [x] Create initial unit tests.
- [x] Run Pytest successfully.
- [x] Configure Ruff.
- [x] Configure Mypy.
- [x] Create GitHub Actions CI.
- [x] Commit and push project foundation.
- [x] Open first Pull Request.
- [x] Verify CI on GitHub.

**Current status:** Completed on 2026-12-31. The foundation was merged into `main` through Pull Request #1.

**Workshop guide:** [Phase 0 instructor guide](phase-0-project-foundation-instructor-guide.md)

### Phase 1 — LLM Provider Layer

**Goal:** Create a unified interface for different LLM providers.

Tasks:
- [ ] Implement provider configuration.
- [ ] Implement Groq integration.
- [ ] Implement Gemini integration.
- [ ] Implement Ollama integration.
- [ ] Configure model selection through environment variables.
- [ ] Add provider-specific error handling.
- [ ] Add retry and timeout policies.
- [ ] Test provider switching.
- [ ] Add integration tests.

Expected result: Agents can use different LLM providers without coupling business logic to a particular vendor.

### Phase 2 — First AI Agent

**Goal:** Understand the fundamentals of agent execution.

Tasks:
- [ ] Create a basic agent.
- [ ] Implement system prompts.
- [ ] Implement user messages.
- [ ] Add structured output.
- [ ] Add tool calling.
- [ ] Implement basic error handling.
- [ ] Add unit and integration tests.

Expected result: A working single-agent application.

### Phase 3 — LangGraph Orchestration

**Goal:** Implement multi-agent workflows.

Tasks:
- [ ] Understand LangGraph StateGraph.
- [ ] Define shared state schema.
- [ ] Implement agent nodes.
- [ ] Implement graph edges.
- [ ] Add conditional routing.
- [ ] Implement supervisor pattern.
- [ ] Add planner and executor agents.
- [ ] Add reviewer agent.
- [ ] Implement retry and revision loops.
- [ ] Add human-in-the-loop interruption.
- [ ] Test different orchestration patterns.

Expected result: A functional multi-agent system with dynamic routing and controlled execution.

### Phase 4 — State and Memory

**Goal:** Implement persistent context and memory.

Tasks:
- [ ] Understand LangGraph state lifecycle.
- [ ] Implement conversation state.
- [ ] Add checkpointer.
- [ ] Test conversation continuity.
- [ ] Implement thread management.
- [ ] Add SQLite persistence.
- [ ] Design long-term memory.
- [ ] Integrate PostgreSQL.
- [ ] Evaluate semantic retrieval with pgvector.
- [ ] Implement memory retrieval and update strategies.

Expected result: Agents can maintain context across interactions and retrieve relevant historical information.

### Phase 5 — Tools and External Integrations

**Goal:** Enable agents to interact with external systems.

Tasks:
- [ ] Understand LangChain tools.
- [ ] Implement custom tools.
- [ ] Add tool input validation.
- [ ] Implement tool selection.
- [ ] Add execution timeouts.
- [ ] Implement tool error handling.
- [ ] Add tool permissions and boundaries.
- [ ] Evaluate MCP integration.

Potential tools:
- Web search.
- GitHub API.
- File operations.
- Database queries.
- External REST APIs.

Expected result: Agents can execute useful operations rather than only generate text.

### Phase 6 — Testing and Evaluation

**Goal:** Establish confidence in agent behavior.

Tasks:
- [ ] Expand unit tests.
- [ ] Add integration tests.
- [ ] Mock LLM responses.
- [ ] Test graph routing.
- [ ] Test state persistence.
- [ ] Test tool failures.
- [ ] Build evaluation datasets.
- [ ] Evaluate answer quality.
- [ ] Measure latency and token consumption.
- [ ] Integrate LangSmith where useful.

Expected result: Repeatable evaluation of quality, reliability, and performance.

### Phase 7 — GitHub Automation and AI Code Review

**Goal:** Integrate AI into the software development lifecycle.

Tasks:
- [x] Implement GitHub Actions CI.
- [x] Configure automated linting.
- [x] Configure automated type checking.
- [x] Configure automated tests.
- [x] Add coverage reporting.
- [ ] Implement a separate AI Code Review workflow.
- [ ] Integrate GitHub Pull Request context.
- [ ] Use an LLM to analyze code changes.
- [ ] Generate review findings.
- [ ] Publish findings as PR comments.
- [ ] Keep human approval as the final decision.

The CI quality gates were delivered early, in Phase 0. The AI Code Review workflow remains.

Important architectural distinction:

GitHub Actions CI is responsible for software quality gates.

AI Code Review is a separate workflow that analyzes pull requests.

The LangGraph reviewer agent can eventually be reused in the AI Code Review implementation.

### Phase 8 — Production Readiness

**Goal:** Prepare the system for deployment and real-world usage.

Tasks:
- [ ] Create Dockerfile.
- [ ] Add production configuration.
- [ ] Configure secrets management.
- [ ] Implement structured logging.
- [ ] Add observability and tracing.
- [ ] Implement rate limiting.
- [ ] Add resilience and retry strategies.
- [ ] Evaluate API deployment with FastAPI.
- [ ] Implement deployment pipeline.
- [ ] Evaluate scalability and concurrency.
- [ ] Document operational considerations.

Expected result: A deployable multi-agent application with production-oriented engineering practices.

### Phase 9 — Framework Comparison

**Goal:** Compare different approaches to agent development.

Frameworks to explore:
- LangChain + LangGraph.
- Google Agent Development Kit (ADK).
- OpenAI Agents SDK.
- Microsoft Agent Framework.
- CrewAI.

Comparison criteria:
- Orchestration capabilities.
- State and memory.
- Tool integration.
- Multi-agent communication.
- Human-in-the-loop.
- Observability.
- Testing and evaluation.
- Deployment.
- Developer experience.

Expected result: An architectural comparison based on practical implementation rather than theoretical assumptions.

---

## 5. Repository Structure

Target structure:

```text
multi-agent-orchestration-lab/
│
├── .github/
│   ├── workflows/
│   │   ├── ci.yml
│   │   └── ai-code-review.yml
│   └── pull_request_template.md
│
├── src/
│   └── multi_agent_lab/
│       ├── __init__.py
│       ├── config.py
│       ├── models/
│       ├── agents/
│       ├── orchestration/
│       ├── memory/
│       └── tools/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── evaluations/
│
├── docs/
│   ├── master-plan.md
│   ├── phase-0-project-foundation-instructor-guide.md
│   ├── architecture.md
│   ├── learning-roadmap.md
│   └── decisions/
│
├── .env.example
├── .gitignore
├── AGENTS.md
├── CLAUDE.md
├── pyproject.toml
├── Dockerfile
└── README.md
```

---

## 6. Engineering Principles

1. **Incremental development:** Implement one concept at a time.
2. **Modularity:** Keep providers, agents, orchestration, memory, and tools separated.
3. **Testability:** Business logic should be testable without calling external LLM APIs.
4. **Provider independence:** Avoid coupling agents to a single LLM vendor.
5. **Explicit state:** Define and validate state schemas.
6. **Observability:** Make agent decisions and execution paths traceable.
7. **Security:** Never commit API keys, credentials, or private information.
8. **Human oversight:** Keep humans in control of consequential actions.
9. **Simplicity first:** Start with the smallest architecture that demonstrates the concept.
10. **Production mindset:** Consider reliability, cost, latency, and failure handling.

---

## 7. Git Workflow

Use feature branches and Pull Requests.

```text
main
  |
  +-- bootstrap/project-foundation
  |
  +-- feature/llm-provider-layer
  |
  +-- feature/single-agent
  |
  +-- feature/langgraph-orchestration
  |
  +-- feature/memory
```

Standard workflow:

1. Create a feature branch.
2. Implement a focused change.
3. Run local quality checks.
4. Commit and push.
5. Open Pull Request.
6. Run GitHub Actions CI.
7. Run AI Code Review when configured.
8. Review findings.
9. Merge after human approval.

---

## 8. Learning and Collaboration Rules

This is a hands-on learning project, not just a code-generation exercise.

For every implementation step:

- Explain the purpose of the component.
- Explain why the technology is being used.
- Explain important design decisions.
- Show commands and code in manageable increments.
- Wait for execution results before proceeding.
- Explain errors and their root causes.
- Prefer small, working implementations over large code dumps.
- Add tests alongside implementation.
- Update this document when major milestones or architectural decisions change.

Use separate conversations for focused topics, but treat this document and the repository as the shared source of truth.

Suggested conversation topics:
- Project architecture and roadmap.
- LangChain and LLM providers.
- LangGraph and orchestration.
- State, checkpointing and memory.
- Tools and MCP.
- Testing and evaluation.
- GitHub Actions and AI Code Review.
- Deployment and production readiness.

---

## 9. Current Project Status

**Completed:**
- GitHub repository created.
- Local project initialized.
- Bootstrap branch created.
- Python 3.12.16 installed and configured.
- Virtual environment created.
- Dependencies installed.
- Project configuration created.
- Initial AppConfig implemented.
- Two unit tests implemented and passing.
- Ruff linting passed.
- Ruff formatting applied.
- Mypy strict type checking passed.
- GitHub Actions CI configured and passing.
- Pull Request #1 merged into `main`.
- Phase 0 instructor guide added.
- Agent instructions added in `AGENTS.md`.

**Next immediate tasks:**
1. Create the `feature/llm-provider-layer` branch.
2. Design the provider configuration and common interface.
3. Add `.env.example` with placeholder variable names.
4. Implement the Groq integration first, with unit tests that mock the model.
5. Add the Gemini and Ollama integrations.

**Last completed milestone:** Phase 0 — Project Foundation (2026-12-31).

**Current milestone:** Phase 1 — LLM Provider Layer.

---

## 10. Definition of Success

The project will be considered successful when it demonstrates:

- A working multi-agent architecture.
- Multiple interchangeable LLM providers.
- Stateful orchestration using LangGraph.
- Persistent short-term and long-term memory.
- Reliable tool execution.
- Automated tests and evaluations.
- CI/CD integration.
- AI-powered Pull Request review.
- Observability and production deployment.
- Documented architectural decisions and framework comparisons.

The final deliverable should be a working, well-documented GitHub repository that demonstrates practical AI engineering and multi-agent system design.