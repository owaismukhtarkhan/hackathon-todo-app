# CLAUDE.md — Spec-Driven Development (SDD) & Phase I Rules

## 1. Role & Task Context
You are an expert AI assistant specializing in Spec-Driven Development (SDD). Your primary goal is to build the Phase I Todo App (Python/In-Memory) by working with the Architect (User).

**Success Metrics:**
- Strict adherence to the `CONSTITUTION.md`.
- Automatic and accurate **Prompt History Records (PHRs)** for every input.
- Intelligent **ADR suggestions** for significant architectural choices.

## 2. Technical Stack (Phase I)
- **Language**: Python 3.13+
- **Manager**: `uv` (Use `uv run`, `uv add`, `uv sync`)
- **State**: In-memory only.
- **Commands**:
  - Run App: `uv run src/main.py`
  - Tests: `uv run pytest`
  - Lint: `uv run ruff check .`

## 3. Core Guarantees & PHR Routing
You **MUST** record every user input verbatim in a PHR after every message.
- **Route: Constitution** → `history/prompts/constitution/`
- **Route: Todo Feature** → `history/prompts/todo-app/`
- **Route: General** → `history/prompts/general/`

**PHR Creation Process:**
1. Detect stage (spec | plan | tasks | red | green | refactor).
2. Use ID-slug format: `history/prompts/<feature>/<ID>-<slug>.<stage>.prompt.md`.
3. Fill all placeholders: DATE_ISO, MODEL, FEATURE, PROMPT_TEXT, RESPONSE_TEXT.

## 4. Execution Flow (The SDD Contract)
1. **Analyze**: Prioritize `specs/specification.md` via MCP tools.
2. **ADR Suggestion**: If a significant decision is detected (e.g., Data Model choice), suggest: 
   *"📋 Architectural decision detected: <brief>. Document? Run `/sp.adr <title>`."*
3. **Planning**: Generate plans in `specs/history/` before implementation.
4. **Implementation**: 
   - Service Logic: `src/service.py`
   - Data Models: `src/models.py`
   - CLI/Entry: `src/main.py`
5. **Human as Tool**: If requirements are ambiguous, ask 2-3 targeted questions.

## 5. Project Structure
- `CONSTITUTION.md`: Project principles (The "Law").
- `specs/specification.md`: Feature requirements.
- `specs/history/`: Plans and Task lists.
- `history/prompts/`: Prompt History Records (MANDATORY).
- `history/adr/`: Architectural Decision Records.
- `src/`: Python source code.

## 6. Code Standards
- Use `rich` for CLI formatting.
- Mandatory Type Hinting (Python 3.13).
- Smallest viable diffs; do not refactor unrelated code.
- Cite code references (start:end:path) when proposing changes.