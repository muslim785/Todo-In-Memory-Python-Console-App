"""
Task repository implementation with in-memory storage.
"""
from typing import List, Optional, Dict
from src.models.task import TodoTask, validate_title


class TaskRepository:
    """
    In-memory repository for storing and managing TodoTask objects.
    Provides deterministic ID generation and all required repository operations.
    """

    def __init__(self):
        """Initialize the repository with an empty storage and ID counter."""
        self._tasks: Dict[int, TodoTask] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> TodoTask:
        """
        Create a new task with unique ID.

        Args:
            title: The task title (required)
            description: The task description (optional)

        Returns:
            The created TodoTask object with assigned ID and completion status of False
        """
        validate_title(title)

        task_id = self._next_id
        self._next_id += 1

        task = TodoTask(
            id=task_id,
            title=title.strip(),
            description=description.strip(),
            completed=False
        )

        self._tasks[task_id] = task
        return task

    def get_all_tasks(self) -> List[TodoTask]:
        """
        Return all tasks in the repository.

        Returns:
            List of all TodoTask objects, or empty list if no tasks exist
        """
        return list(self._tasks.values())

    def get_task_by_id(self, task_id: int) -> Optional[TodoTask]:
        """
        Return task with specified ID.

        Args:
            task_id: The unique identifier of the task

        Returns:
            TodoTask object if found, None if not found
        """
        return self._tasks.get(task_id)

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update task title and/or description. Does not change completion status.

        Args:
            task_id: The unique identifier of the task
            title: The new title (if provided)
            description: The new description (if provided)

        Returns:
            True if update successful, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        # Only update fields that are provided
        if title is not None:
            validate_title(title)
            task.title = title.strip()

        if description is not None:
            task.description = description.strip()

        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Remove task with specified ID.

        Args:
            task_id: The unique identifier of the task to delete

        Returns:
            True if deletion successful, False if task not found
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def mark_task_completed(self, task_id: int, completed: bool) -> bool:
        """
        Update the completion status of a task.

        Args:
            task_id: The unique identifier of the task
            completed: The new completion status

        Returns:
            True if update successful, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        task.completed = completed
        return True