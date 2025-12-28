"""Service layer for Todo business logic."""

from typing import List, Optional
from uuid import UUID

from .models import Todo
from .exceptions import TodoNotFoundError, ValidationError


class TodoManager:
    """Service layer for Todo business logic."""

    def __init__(self) -> None:
        """Initialize an empty in-memory todo list."""
        self._todos: List[Todo] = []

    def add_todo(self, title: str, description: Optional[str] = None) -> Todo:
        """Create and store a new Todo."""
        # Validate input
        if not title or not title.strip():
            raise ValidationError("Title cannot be empty")

        todo = Todo(title=title.strip(), description=description)
        self._todos.append(todo)
        return todo

    def list_todos(self, include_completed: bool = True) -> List[Todo]:
        """Return all todos, optionally filtering by completion status."""
        if include_completed:
            return self._todos.copy()
        return [t for t in self._todos if not t.is_completed]

    def get_todo(self, todo_id: UUID) -> Todo:
        """Retrieve a specific Todo by ID."""
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        raise TodoNotFoundError(f"Todo with ID {todo_id} not found")

    def update_todo(
        self,
        todo_id: UUID,
        title: Optional[str] = None,
        description: Optional[str] = None
    ) -> Todo:
        """Update title or description of an existing Todo."""
        todo = self.get_todo(todo_id)

        if title is not None:
            if not title.strip():
                raise ValidationError("Title cannot be empty")
            todo.title = title.strip()

        if description is not None:
            todo.description = description

        return todo

    def delete_todo(self, todo_id: UUID) -> None:
        """Remove a Todo from the list."""
        original_count = len(self._todos)
        self._todos = [t for t in self._todos if t.id != todo_id]

        if len(self._todos) == original_count:
            raise TodoNotFoundError(f"Todo with ID {todo_id} not found")

    def toggle_todo(self, todo_id: UUID) -> Todo:
        """Flip the completion status of a Todo."""
        todo = self.get_todo(todo_id)
        todo.is_completed = not todo.is_completed
        return todo
