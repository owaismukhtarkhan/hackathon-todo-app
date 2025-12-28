"""Custom exception hierarchy for Todo application."""


class TodoError(Exception):
    """Base exception for Todo application errors."""


class TodoNotFoundError(TodoError):
    """Raised when a Todo ID does not exist."""


class ValidationError(TodoError):
    """Raised when user input is invalid."""


class DuplicateTodoError(TodoError):
    """Raised when attempting to create a duplicate Todo."""
