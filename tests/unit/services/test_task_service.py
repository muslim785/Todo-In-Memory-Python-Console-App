"""
Unit tests for the TaskService.
"""
import pytest
from src.services.task_service import TaskService
from src.repositories.task_repository import TaskRepository
from src.models.task import TodoTask


class TestTaskService:
    """Tests for the TaskService."""

    def setup_method(self):
        """Set up a fresh service for each test."""
        self.repository = TaskRepository()
        self.service = TaskService(self.repository)

    def test_add_task_creates_task(self):
        """Test adding a task creates it with correct properties."""
        task = self.service.add_task("Test Title", "Test Description")

        assert task.id == 1
        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.completed is False

    def test_get_all_tasks_empty(self):
        """Test getting all tasks from empty repository."""
        tasks = self.service.get_all_tasks()

        assert tasks == []

    def test_get_all_tasks_with_tasks(self):
        """Test getting all tasks from repository with tasks."""
        task1 = self.service.add_task("Task 1")
        task2 = self.service.add_task("Task 2")

        tasks = self.service.get_all_tasks()

        assert len(tasks) == 2
        assert task1 in tasks
        assert task2 in tasks

    def test_get_task_by_id_found(self):
        """Test getting a task by ID when it exists."""
        task = self.service.add_task("Test Task")
        retrieved_task = self.service.get_task_by_id(task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == task.id
        assert retrieved_task.title == task.title

    def test_get_task_by_id_not_found(self):
        """Test getting a task by ID when it doesn't exist."""
        retrieved_task = self.service.get_task_by_id(999)

        assert retrieved_task is None

    def test_update_task_success(self):
        """Test updating task successfully."""
        task = self.service.add_task("Original Title", "Original Description")
        success = self.service.update_task(task.id, title="New Title", description="New Description")

        assert success is True
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"
        assert updated_task.completed is False  # Should remain unchanged

    def test_update_task_not_found(self):
        """Test updating a task that doesn't exist."""
        success = self.service.update_task(999, title="New Title")

        assert success is False

    def test_delete_task_success(self):
        """Test deleting a task successfully."""
        task = self.service.add_task("Test Task")
        success = self.service.delete_task(task.id)

        assert success is True
        assert self.service.get_task_by_id(task.id) is None
        assert len(self.service.get_all_tasks()) == 0

    def test_delete_task_not_found(self):
        """Test deleting a task that doesn't exist."""
        success = self.service.delete_task(999)

        assert success is False

    def test_mark_task_completed_success(self):
        """Test marking a task as completed successfully."""
        task = self.service.add_task("Test Task")
        success = self.service.mark_task_completed(task.id, True)

        assert success is True
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.completed is True

    def test_mark_task_incomplete_success(self):
        """Test marking a task as incomplete successfully."""
        task = self.service.add_task("Test Task")
        # First mark as complete
        self.service.mark_task_completed(task.id, True)
        # Then mark as incomplete
        success = self.service.mark_task_completed(task.id, False)

        assert success is True
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.completed is False

    def test_mark_task_completed_task_not_found(self):
        """Test marking completion status for a task that doesn't exist."""
        success = self.service.mark_task_completed(999, True)

        assert success is False

    def test_toggle_task_completion_from_incomplete_to_complete(self):
        """Test toggling task completion from incomplete to complete."""
        task = self.service.add_task("Test Task")
        # Task starts as incomplete by default
        assert task.completed is False

        success = self.service.toggle_task_completion(task.id)

        assert success is True
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.completed is True

    def test_toggle_task_completion_from_complete_to_incomplete(self):
        """Test toggling task completion from complete to incomplete."""
        task = self.service.add_task("Test Task")
        # Mark as complete first
        self.service.mark_task_completed(task.id, True)
        assert task.completed is True

        success = self.service.toggle_task_completion(task.id)

        assert success is True
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.completed is False

    def test_toggle_task_completion_task_not_found(self):
        """Test toggling completion status for a task that doesn't exist."""
        success = self.service.toggle_task_completion(999)

        assert success is False