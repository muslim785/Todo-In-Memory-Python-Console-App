"""
Custom exceptions for the todo application.
"""


class TaskNotFoundError(Exception):
    """Raised when a task with a specific ID is not found."""
    pass


class InvalidTaskError(Exception):
    """Raised when a task has invalid properties."""
    pass


class InvalidInputError(Exception):
    """Raised when invalid input is provided to a service method."""
    pass