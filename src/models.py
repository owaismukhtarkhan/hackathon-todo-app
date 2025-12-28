"""Data models for Todo application."""

from dataclasses import dataclass, field
from datetime import datetime
from uuid import UUID, uuid4
from typing import Optional


@dataclass
class Todo:
    """Represents a single task in the Todo application."""

    title: str
    id: UUID = field(default_factory=uuid4)
    description: Optional[str] = None
    is_completed: bool = False
    created_at: datetime = field(default_factory=datetime.utcnow)

    def __str__(self) -> str:
        """Return a user-friendly string representation."""
        status = "X" if self.is_completed else " "
        return f"[{status}] {self.title}"

    def is_valid(self) -> bool:
        """Validate the Todo object."""
        return bool(self.title.strip())
