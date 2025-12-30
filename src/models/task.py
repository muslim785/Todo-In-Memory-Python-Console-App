"""
TodoTask model representing a single todo item.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class TodoTask:
    """
    Represents a single todo item with attributes: unique ID, title (required),
    description (optional), and completion status (default: incomplete).
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __post_init__(self):
        """Validate the TodoTask after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Title cannot be empty or contain only whitespace")
        if not isinstance(self.id, int) or self.id <= 0:
            raise ValueError("ID must be a positive integer")
        if not isinstance(self.completed, bool):
            raise ValueError("Completed status must be a boolean")


def validate_title(title: str) -> bool:
    """
    Validate that the title is not empty.

    Args:
        title: The title to validate

    Returns:
        True if valid, raises ValueError if invalid
    """
    if not title or not title.strip():
        raise ValueError("Title cannot be empty or contain only whitespace")
    return True