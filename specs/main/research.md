# Research: Phase I - In-Memory Python Todo CLI

**Date**: 2025-12-28 | **Feature**: Todo CLI Application

## Overview

Research findings supporting architectural and technology choices for the Phase I Todo CLI implementation.

## Research Findings

### 1. Data Model Choice: `dataclass` vs Pydantic

**Decision**: Use Python `dataclasses` for the Todo model.

**Rationale**:
- **Lightweight**: No external dependency required for Phase I (dataclasses built into Python 3.7+)
- **Sufficient**: Validates types at runtime, provides immutability options, supports default values
- **Simple**: Directly serializable to dict for in-memory storage
- **Phase I appropriate**: Pydantic would add validation overhead without significant benefit for in-memory use case
- **FastAPI ready**: Pydantic can be easily introduced in Phase II when migration occurs

**Alternatives considered**:
- **Pydantic v2**: Powerful validation and serialization, but adds dependency weight; better suited for Phase II FastAPI migration
- **Plain classes**: No automatic `__init__`, `__repr__`, `__eq__`, or `__hash__` methods; more boilerplate
- **NamedTuple**: Immutable by default (problematic for Todo updates), no mutable default fields

---

### 2. CLI Library: `rich` vs `click` vs `argparse`

**Decision**: Use `rich` for formatting with manual menu loop using standard `input()`.

**Rationale**:
- **Rich formatting**: `rich.Table`, `rich.Console`, and `rich.Panel` provide beautiful CLI output
- **Phase I simple menu**: Interactive menu loop is straightforward with standard I/O
- **Constitution alignment**: CLAUDE.md specifically specifies "Use rich for CLI formatting"
- **Low friction**: No learning curve for complex CLI frameworks; direct control over UX
- **FastAPI ready**: The service layer (TodoManager) will be unchanged for Phase II API migration

**Alternatives considered**:
- **Click**: Powerful CLI framework with argument parsing, subcommands; overkill for Phase I interactive menu
- **argparse**: Built-in Python module, but requires manual table formatting and lacks rich styling

---

### 3. Service Layer Design: TodoManager Methods

**Decision**: Implement TodoManager as a class with in-memory `List[Todo]` storage and five core methods.

**Methods**:
- `add_todo(title: str, description: str | None) -> Todo`
- `list_todos() -> List[Todo]`
- `update_todo(id: UUID, title: str | None, description: str | None) -> Todo | None`
- `delete_todo(id: UUID) -> bool`
- `toggle_todo(id: UUID) -> Todo | None`

**Rationale**:
- **CRUD mapping**: Direct 1:1 mapping to specification requirements
- **Error handling**: Returns `None` or `bool` for not-found scenarios, avoiding exceptions for business logic
- **Type hints**: Full type safety for all method signatures
- **Portability**: Pure logic layer with no UI coupling; perfect for Phase II FastAPI migration

**Alternatives considered**:
- **Repository pattern**: Over-engineered for single-file in-memory storage; no database abstraction needed yet
- **Functional approach**: Pure functions could work, but class provides natural state encapsulation

---

### 4. UUID Handling: Validation and Error Messages

**Decision**: Accept UUID as string input, parse with error handling, return clear error messages.

**Rationale**:
- **User-friendly**: Users type string IDs; automatic conversion to `UUID` type
- **Validation**: Catch `ValueError` on invalid UUID format; return descriptive message
- **No crash**: Handle non-existent IDs gracefully per specification
- **Display format**: Show full UUID string (e.g., `550e8400-e29b-41d4-a716-446655440000`) in CLI table

**Alternatives considered**:
- **Integer IDs**: Simpler but less unique; conflicts with specification's UUID requirement
- **Short UUIDs**: Harder to generate collision-free; full UUID is standard

---

### 5. Error Handling Strategy

**Decision**: Return `None` or `bool` for not-found operations; never raise exceptions for business logic.

**Rationale**:
- **Graceful degradation**: CLI continues running even with invalid user input
- **Clear feedback**: Methods return specific indicators (None = not found, False = delete failed)
- **Exception-free**: Reserves exceptions for truly exceptional cases (e.g., system errors)
- **Per specification**: "Handle non-existent IDs gracefully without crashing"

**Error scenarios**:
- Invalid UUID format: Return error message, prompt again
- UUID not found: Return `None` or `False`, display "Todo not found" message
- Empty title: Return error, prompt again

---

### 6. Testing Strategy: pytest with unit tests

**Decision**: Use pytest with separate test files for models and service layer.

**Test coverage**:
- `test_models.py`: Todo model instantiation, field defaults, equality
- `test_service.py`: All TodoManager methods (add, list, update, delete, toggle)
- Edge cases: Empty list, duplicate operations, invalid inputs

**Rationale**:
- **pytest**: Industry standard, fixtures for setup, clear assertion syntax
- **Separation**: Model tests independent of service; service tests use mock Todo objects
- **CI ready**: Easy to integrate into automated workflows

**Alternatives considered**:
- **unittest**: Built-in but more verbose; pytest is more modern and Pythonic

---

### 7. Project Structure and Imports

**Decision**: Single project with `src/` directory containing three modules.

**Modules**:
- `src/models.py`: Todo dataclass definition
- `src/service.py`: TodoManager class
- `src/main.py`: CLI entry point with menu loop

**Import flow**:
```
main.py (CLI)
  └─> service.py (TodoManager)
       └─> models.py (Todo)
```

**Rationale**:
- **Separation of concerns**: View (CLI) → Service (Logic) → Model (Data)
- **FastAPI ready**: `service.py` and `models.py` unchanged for Phase II
- **Clean imports**: No circular dependencies

---

### 8. In-Memory Storage Considerations

**Decision**: Use `List[Todo]` as the storage mechanism in TodoManager.

**Characteristics**:
- **Volatile**: All data lost on application exit (acceptable for Phase I)
- **Fast**: O(n) operations for ID lookup (acceptable for Phase I scale)
- **Simple**: No database setup, dependencies, or configuration

**Phase I constraints acknowledged**:
- Data persistence not required (feature added in Phase II)
- No multi-user concerns
- No concurrent access issues

**Future migration notes**:
- In Phase II, replace `List[Todo]` with database operations
- TodoManager interface remains unchanged (Open/Closed Principle)

---

## Summary of Decisions

| Area | Decision | Key Reason |
|------|----------|------------|
| Data Model | `dataclass` | Lightweight, no dependencies, FastAPI ready |
| CLI Library | `rich` | Constitution requirement, beautiful formatting |
| Service Layer | TodoManager class | CRUD methods, error handling, portable |
| UUID Handling | String input with validation | User-friendly, clear errors |
| Error Handling | Return None/bool | Graceful, no crashes |
| Testing | pytest | Industry standard, clear syntax |
| Structure | src/models, src/service, src/main | Separation of concerns, FastAPI ready |
| Storage | List[Todo] | Simple, fast, Phase I appropriate |

## Conclusion

All research decisions align with the CONSTITUTION.md principles:
- ✓ "No Manual Coding" - AI-generated plan
- ✓ Python 3.13+ compliance
- ✓ uv package manager
- ✓ In-memory storage
- ✓ Separation of concerns (CLI vs Service)
- ✓ Type hints throughout
- ✓ Ready for Phase II FastAPI migration

Phase 0 research complete. Proceeding to Phase 1: Data Model & Contracts.
