"""
Task service implementing business logic for todo operations.
"""
from typing import List, Optional
from src.models.task import TodoTask
from src.repositories.task_repository import TaskRepository


class TaskService:
    """
    Service layer that validates inputs, coordinates repository operations,
    and enforces task update and completion rules.
    """

    def __init__(self, repository: TaskRepository):
        """
        Initialize the service with a repository.

        Args:
            repository: The task repository to use for data operations
        """
        self.repository = repository

    def add_task(self, title: str, description: str = "") -> TodoTask:
        """
        Add a new task with validation.

        Args:
            title: The task title (required)
            description: The task description (optional)

        Returns:
            The created TodoTask object

        Raises:
            ValueError: If the title is invalid
        """
        # The repository will handle validation
        return self.repository.add_task(title, description)

    def get_all_tasks(self) -> List[TodoTask]:
        """
        Retrieve all tasks.

        Returns:
            List of all TodoTask objects
        """
        return self.repository.get_all_tasks()

    def get_task_by_id(self, task_id: int) -> Optional[TodoTask]:
        """
        Retrieve a task by its ID.

        Args:
            task_id: The unique identifier of the task

        Returns:
            TodoTask object if found, None if not found
        """
        return self.repository.get_task_by_id(task_id)

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update task details. Maintains completion status unless explicitly toggled.

        Args:
            task_id: The unique identifier of the task
            title: The new title (if provided)
            description: The new description (if provided)

        Returns:
            True if update successful, False if task not found
        """
        return self.repository.update_task(task_id, title, description)

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by ID.

        Args:
            task_id: The unique identifier of the task to delete

        Returns:
            True if deletion successful, False if task not found
        """
        return self.repository.delete_task(task_id)

    def mark_task_completed(self, task_id: int, completed: bool) -> bool:
        """
        Update the completion status of a task.

        Args:
            task_id: The unique identifier of the task
            completed: The new completion status

        Returns:
            True if update successful, False if task not found
        """
        return self.repository.mark_task_completed(task_id, completed)

    def toggle_task_completion(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.

        Args:
            task_id: The unique identifier of the task

        Returns:
            True if toggle successful, False if task not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        return self.mark_task_completed(task_id, not task.completed)