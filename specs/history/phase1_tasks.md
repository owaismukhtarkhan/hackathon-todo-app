# Phase I Task List: Todo Agentic App

**Date**: 2025-12-29
**Based on**: `phase1_plan.md`
**Status**: Pending

---

## Task 1: Initialize Project Structure and Dependencies

**Description**: Set up the base project structure with all required directories and dependencies via `uv`.

**Acceptance Criteria**:
- `src/` directory exists with `__init__.py`
- `tests/` directory exists with `__init__.py`
- `pyproject.toml` is configured with Python 3.13+
- Dependencies are installed: `rich`, `pytest`, `pytest-mock`
- `uv run python --version` reports Python 3.13+
- `uv run pytest --version` succeeds

**Files to Create/Modify**:
- `src/__init__.py`
- `tests/__init__.py`
- `pyproject.toml`

**Dependencies**: None

---

## Task 2: Implement Custom Exception Classes

**Description**: Create the exception hierarchy for error handling in the Todo application.

**Acceptance Criteria**:
- `src/exceptions.py` exists
- `TodoError` base class defined
- `TodoNotFoundError` subclass defined (inherits from `TodoError`)
- `ValidationError` subclass defined (inherits from `TodoError`)
- `DuplicateTodoError` subclass defined (inherits from `TodoError`)
- All exceptions can be imported: `from src.exceptions import *`
- Each exception has a descriptive docstring

**Files to Create**:
- `src/exceptions.py`

**Dependencies**: None

---

## Task 3: Implement Todo Data Model

**Description**: Create the `Todo` dataclass with UUID, title, description, completion status, and timestamp.

**Acceptance Criteria**:
- `src/models.py` exists
- `Todo` dataclass defined with all required fields:
  - `id: UUID` (auto-generated via `uuid4`)
  - `title: str` (required)
  - `description: Optional[str]` (optional, default None)
  - `is_completed: bool` (default False)
  - `created_at: datetime` (auto-generated)
- `__str__()` method returns format: `[✓] title` or `[ ] title`
- `is_valid()` method returns `True` if title is non-empty after stripping
- `Todo()` can be created with minimal args: `Todo(title="Test")`
- All fields have proper type hints
- Model can be imported: `from src.models import Todo`

**Files to Create**:
- `src/models.py`

**Dependencies**: None (but imports from `exceptions.py` for any custom exceptions)

---

## Task 4: Implement TodoManager - Initialization and Add Logic

**Description**: Implement the `TodoManager` service class with `__init__` and `add_todo` methods.

**Acceptance Criteria**:
- `TodoManager` class defined in `src/service.py`
- `__init__()` initializes empty `self._todos: List[Todo]`
- `add_todo(title: str, description: Optional[str] = None) -> Todo` method:
  - Validates title is not empty (raises `ValidationError` if empty)
  - Strips whitespace from title
  - Creates new `Todo` instance
  - Appends to `_todos` list
  - Returns the created `Todo` object
- `TodoManager` can be imported: `from src.service import TodoManager`
- All methods have full type hints

**Files to Create**:
- `src/service.py`

**Dependencies**:
- Task 2 (exceptions)
- Task 3 (models)

---

## Task 5: Implement TodoManager - List and Get Logic

**Description**: Implement `list_todos` and `get_todo` methods for retrieving todos.

**Acceptance Criteria**:
- `list_todos(include_completed: bool = True) -> List[Todo]` method:
  - Returns copy of all todos if `include_completed=True`
  - Returns only incomplete todos if `include_completed=False`
- `get_todo(todo_id: UUID) -> Todo` method:
  - Finds and returns todo by ID
  - Raises `TodoNotFoundError` if ID not found
- Both methods return new lists (copies), not internal references
- Both methods have full type hints

**Files to Modify**:
- `src/service.py`

**Dependencies**:
- Task 4 (TodoManager base)

---

## Task 6: Implement TodoManager - Update Logic

**Description**: Implement `update_todo` method for modifying title and description.

**Acceptance Criteria**:
- `update_todo(todo_id: UUID, title: Optional[str] = None, description: Optional[str] = None) -> Todo` method:
  - Retrieves existing todo via `get_todo`
  - Updates title if provided (validates not empty, strips whitespace)
  - Updates description if provided (allows empty string for None)
  - Raises `ValidationError` if new title is empty
  - Returns the updated `Todo` object
- Supports partial updates (title only, description only, or both)
- Has full type hints

**Files to Modify**:
- `src/service.py`

**Dependencies**:
- Task 5 (get_todo)

---

## Task 7: Implement TodoManager - Delete Logic

**Description**: Implement `delete_todo` method for removing todos from the list.

**Acceptance Criteria**:
- `delete_todo(todo_id: UUID) -> None` method:
  - Removes todo from `_todos` list by ID
  - Raises `TodoNotFoundError` if ID not found (list length unchanged)
  - Returns `None` on success
- Uses list comprehension or filter to remove by ID
- Has full type hints

**Files to Modify**:
- `src/service.py`

**Dependencies**:
- Task 5 (get_todo-like logic)

---

## Task 8: Implement TodoManager - Toggle Logic

**Description**: Implement `toggle_todo` method for flipping completion status.

**Acceptance Criteria**:
- `toggle_todo(todo_id: UUID) -> Todo` method:
  - Retrieves existing todo via `get_todo`
  - Flips `is_completed` boolean value (True→False, False→True)
  - Raises `TodoNotFoundError` if ID not found
  - Returns the updated `Todo` object
- Has full type hints

**Files to Modify**:
- `src/service.py`

**Dependencies**:
- Task 5 (get_todo)

---

## Task 9: Write Unit Tests for Todo Model

**Description**: Create comprehensive unit tests for the `Todo` dataclass.

**Acceptance Criteria**:
- `tests/test_models.py` exists
- Test UUID generation: creates multiple todos, all have unique IDs
- Test default values: `is_completed=False`, `description=None`, `created_at` auto-set
- Test `__str__()` method: returns `[✓] title` when complete, `[ ] title` when not
- Test `is_valid()` method: returns `True` for valid title, `False` for empty/whitespace-only
- Test optional parameters: create with only title, with title + description
- All tests pass when run: `uv run pytest tests/test_models.py -v`
- ≥ 80% code coverage for `models.py`

**Files to Create**:
- `tests/test_models.py`

**Dependencies**:
- Task 3 (models)
- pytest installed

---

## Task 10: Write Unit Tests for TodoManager

**Description**: Create comprehensive unit tests for all `TodoManager` methods.

**Acceptance Criteria**:
- `tests/test_service.py` exists
- Test fixture: fresh `TodoManager` instance for each test
- Test `add_todo`: adds correctly, raises `ValidationError` for empty title
- Test `list_todos`: returns all todos, filters by completion status
- Test `get_todo`: returns correct todo, raises `TodoNotFoundError` for invalid ID
- Test `update_todo`: updates title, updates description, partial updates work
- Test `delete_todo`: removes todo, raises `TodoNotFoundError` for invalid ID
- Test `toggle_todo`: flips `is_completed`, maintains other fields
- All tests pass when run: `uv run pytest tests/test_service.py -v`
- ≥ 80% code coverage for `service.py`

**Files to Create**:
- `tests/test_service.py`

**Dependencies**:
- Task 8 (complete TodoManager)
- pytest installed

---

## Task 11: Implement CLI - Basic Setup and Menu Display

**Description**: Create the `TodoCLI` class with initialization and menu display.

**Acceptance Criteria**:
- `src/main.py` exists
- `TodoCLI` class defined
- `__init__()` creates `TodoManager` and `Console` instances
- `display_menu()` method:
  - Displays Panel with title "Main Menu"
  - Shows all 6 menu options: View, Add, Edit, Toggle, Remove, Exit
  - Uses cyan border style
  - Rich formatting applied (bold, colors)
- `main()` function exists and can be imported
- All imports resolve: `rich.console.Console`, `rich.panel.Panel`
- File can be executed: `uv run python src/main.py` (shows menu or awaits input)

**Files to Create**:
- `src/main.py`

**Dependencies**:
- Task 8 (TodoManager)
- `rich` library

---

## Task 12: Implement CLI - Todo Display

**Description**: Implement `display_todos` method to render todos in a rich table.

**Acceptance Criteria**:
- `display_todos()` method:
  - Calls `self.manager.list_todos()` to get todos
  - Displays "No todos found." message in yellow if list is empty
  - Creates Table with title "Todo List"
  - Table has 4 columns: ID (cyan, width 36), Status (green, width 8), Title (white), Description (dim)
  - Each todo row shows: UUID string, "✓" or " ", title, description or empty string
  - Table renders with rich styling
- Has full type hints
- Method can be called and displays correctly (even with empty list)

**Files to Modify**:
- `src/main.py`

**Dependencies**:
- Task 11 (TodoCLI base)

---

## Task 13: Implement CLI - Add Todo Interactive

**Description**: Implement `add_todo_interactive` method for creating todos via prompts.

**Acceptance Criteria**:
- `add_todo_interactive()` method:
  - Prompts user for "Title" (required)
  - Prompts user for "Description (optional)" with default empty string
  - Calls `self.manager.add_todo(title, description)`
  - Prints success message in green: "✓ Todo created: {title}"
  - Catches `TodoError` and prints error message in red: "Error: {message}"
- Handles empty description correctly (converts to `None`)
- Has full type hints
- Method can be called, prompts work, success/error messages display correctly

**Files to Modify**:
- `src/main.py`

**Dependencies**:
- Task 12 (display_todos - for consistency)
- `rich.prompt.Prompt`

---

## Task 14: Implement CLI - Edit Todo Interactive

**Description**: Implement `edit_todo_interactive` method for updating todos.

**Acceptance Criteria**:
- `edit_todo_interactive()` method:
  - Calls `self.display_todos()` to show current list
  - Prompts for "Enter Todo ID" (allows empty string to cancel)
  - Parses input as UUID (validates format, catches `ValueError`)
  - Prompts for "New Title (leave unchanged)" (empty → no change)
  - Prompts for "New Description (leave unchanged)" (empty → no change)
  - Calls `self.manager.update_todo(uuid_value, title, description)`
  - Prints "No changes made." in yellow if both fields empty
  - Prints success message in green: "✓ Todo updated: {title}"
  - Catches `ValueError` for invalid UUID, prints "Invalid UUID format." in red
  - Catches `TodoError`, prints "Error: {message}" in red
- Has full type hints
- Works with valid UUID, invalid UUID, and cancellation

**Files to Modify**:
- `src/main.py`

**Dependencies**:
- Task 12 (display_todos)
- Task 13 (pattern for prompts)
- `uuid` module

---

## Task 15: Implement CLI - Toggle Todo Interactive

**Description**: Implement `toggle_todo_interactive` method for toggling completion status.

**Acceptance Criteria**:
- `toggle_todo_interactive()` method:
  - Calls `self.display_todos()` to show current list
  - Prompts for "Enter Todo ID" (allows empty string to cancel)
  - Parses input as UUID (validates format, catches `ValueError`)
  - Calls `self.manager.toggle_todo(uuid_value)`
  - Prints success message in green: "✓ Todo marked as {complete/incomplete}: {title}"
  - Catches `ValueError` for invalid UUID, prints "Invalid UUID format." in red
  - Catches `TodoError`, prints "Error: {message}" in red
- Has full type hints
- Works with valid UUID, invalid UUID, and cancellation

**Files to Modify**:
- `src/main.py`

**Dependencies**:
- Task 12 (display_todos)
- Task 14 (pattern for UUID prompts)

---

## Task 16: Implement CLI - Delete Todo Interactive

**Description**: Implement `delete_todo_interactive` method for deleting todos.

**Acceptance Criteria**:
- `delete_todo_interactive()` method:
  - Calls `self.display_todos()` to show current list
  - Prompts for "Enter Todo ID" (allows empty string to cancel)
  - Parses input as UUID (validates format, catches `ValueError`)
  - Retrieves todo via `self.manager.get_todo(uuid_value)` to show title in confirmation
  - Uses `Confirm.ask(f"Delete '{todo.title}'?")` for confirmation
  - If cancelled, prints "Cancelled." in yellow and returns
  - If confirmed, calls `self.manager.delete_todo(uuid_value)`
  - Prints success message in green: "✓ Todo deleted: {title}"
  - Catches `ValueError` for invalid UUID, prints "Invalid UUID format." in red
  - Catches `TodoError`, prints "Error: {message}" in red
- Has full type hints
- Works with valid UUID, invalid UUID, cancellation, and confirmation

**Files to Modify**:
- `src/main.py`

**Dependencies**:
- Task 12 (display_todos)
- Task 15 (pattern for UUID operations)
- `rich.prompt.Confirm`

---

## Task 17: Implement CLI - Main Loop and Entry Point

**Description**: Implement `run()` method for main application loop and finalize `main()` entry point.

**Acceptance Criteria**:
- `run()` method:
  - Prints welcome message in bold green: "Welcome to Todo Agentic App!"
  - Enters `while True` loop
  - Calls `self.display_menu()` each iteration
  - Prompts user for choice with allowed options: ["1", "2", "3", "4", "5", "6"]
  - Maps choices to methods:
    - "1" → clear screen, `display_todos()`
    - "2" → clear screen, `add_todo_interactive()`
    - "3" → clear screen, `edit_todo_interactive()`
    - "4" → clear screen, `toggle_todo_interactive()`
    - "5" → clear screen, `delete_todo_interactive()`
    - "6" → print "Goodbye!" in bold green, break loop
  - After each action (except exit), prompts "Press Enter to continue" and clears screen
- `main()` function:
  - Creates `TodoCLI` instance
  - Calls `cli.run()`
- File ends with `if __name__ == "__main__": main()`
- Application runs via `uv run python src/main.py` and interactive menu works
- All 6 menu options function correctly
- Exit option cleanly terminates application

**Files to Modify**:
- `src/main.py`

**Dependencies**:
- Task 16 (all interactive methods)
- `rich.console.Console.clear()`

---

## Task 18: Write Integration Tests for CLI

**Description**: Create integration tests for the CLI flow using mocking.

**Acceptance Criteria**:
- `tests/test_cli.py` exists
- Test `TodoCLI` initialization
- Test `display_menu()` (mock Console, verify Panel creation)
- Test `display_todos()` with empty list and populated list (mock Console/Table)
- Test `add_todo_interactive()`:
  - Mock Prompt.ask to return title and description
  - Verify TodoManager.add_todo called with correct args
  - Test error path with ValidationError
- Test `edit_todo_interactive()`:
  - Mock display_todos, Prompt.ask
  - Verify UUID parsing and update_todo call
- Test error handling in CLI (invalid UUID, not found)
- All tests pass: `uv run pytest tests/test_cli.py -v`
- ≥ 60% code coverage for `main.py`

**Files to Create**:
- `tests/test_cli.py`

**Dependencies**:
- Task 17 (complete CLI)
- pytest-mock

---

## Task 19: Full Integration Testing and Manual Verification

**Description**: Run all tests and manually verify the complete application functionality.

**Acceptance Criteria**:
- All tests pass: `uv run pytest -v`
- Overall code coverage ≥ 80%
- Manual verification of all 5 features:
  - [ ] Add a todo (with and without description)
  - [ ] List all todos (empty list, 1 todo, multiple todos)
  - [ ] Edit a todo (title only, description only, both)
  - [ ] Toggle completion status (incomplete → complete, complete → incomplete)
  - [ ] Delete a todo (with confirmation, cancelled, confirmed)
- Manual verification of error handling:
  - [ ] Empty title on add → error
  - [ ] Invalid UUID format → error
  - [ ] Non-existent UUID → error
- Application starts via `uv run src/main.py` and exits cleanly via option 6
- All UI elements render correctly (menu, table, messages, colors)

**Files to Verify**:
- All source files: `src/*.py`
- All test files: `tests/*.py`
- `pyproject.toml`

**Dependencies**:
- Task 18 (all code and tests complete)

---

## Task 20: Create README Documentation

**Description**: Write comprehensive README.md with setup and usage instructions.

**Acceptance Criteria**:
- `README.md` exists in project root
- Includes:
  - Project title and brief description
  - Technology stack (Python 3.13+, rich, pytest)
  - Installation instructions (`uv sync`)
  - Running the app (`uv run src/main.py`)
  - Running tests (`uv run pytest`)
  - Linting (`uv run ruff check .`)
  - Menu options summary
  - Phase I scope (in-memory, no persistence)
- Proper markdown formatting
- No placeholders or "TODO" comments

**Files to Create**:
- `README.md`

**Dependencies**:
- Task 19 (application verified working)

---

## Summary

**Total Tasks**: 20
**Estimated Effort**: ~3-4 hours

**Execution Order**:
1. Infrastructure: Tasks 1-2
2. Data Model: Task 3
3. Service Layer: Tasks 4-8
4. Service Tests: Tasks 9-10
5. CLI Layer: Tasks 11-17
6. CLI Tests: Task 18
7. Integration & Docs: Tasks 19-20

**Blocked By**:
- Task 4 depends on Tasks 2-3
- Task 5 depends on Task 4
- Tasks 6-8 depend on Task 5
- Task 9 depends on Task 3
- Task 10 depends on Task 8
- Task 11 depends on Task 8
- Tasks 12-17 depend sequentially
- Task 18 depends on Task 17
- Tasks 19-20 depend on Task 18

**Success Criteria**:
- All 20 tasks complete
- All tests passing (≥ 80% coverage)
- Application runs via `uv run src/main.py`
- All 5 features (Add, List, Update, Delete, Toggle) working
- README complete and accurate
