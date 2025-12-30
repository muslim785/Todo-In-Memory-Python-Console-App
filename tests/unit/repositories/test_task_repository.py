"""
Unit tests for the TaskRepository.
"""
import pytest
from src.repositories.task_repository import TaskRepository
from src.models.task import TodoTask


class TestTaskRepository:
    """Tests for the TaskRepository."""

    def setup_method(self):
        """Set up a fresh repository for each test."""
        self.repository = TaskRepository()

    def test_add_task_creates_task_with_correct_properties(self):
        """Test adding a task creates it with correct properties."""
        task = self.repository.add_task("Test Title", "Test Description")

        assert task.id == 1
        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.completed is False

    def test_add_task_sets_default_description(self):
        """Test adding a task with no description sets empty string."""
        task = self.repository.add_task("Test Title")

        assert task.description == ""

    def test_add_task_sets_default_completion_status(self):
        """Test adding a task sets completion status to False."""
        task = self.repository.add_task("Test Title")

        assert task.completed is False

    def test_add_task_generates_unique_sequential_ids(self):
        """Test adding multiple tasks generates unique sequential IDs."""
        task1 = self.repository.add_task("Task 1")
        task2 = self.repository.add_task("Task 2")
        task3 = self.repository.add_task("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_get_all_tasks_empty_repository(self):
        """Test getting all tasks from empty repository."""
        tasks = self.repository.get_all_tasks()

        assert tasks == []

    def test_get_all_tasks_with_tasks(self):
        """Test getting all tasks from repository with tasks."""
        task1 = self.repository.add_task("Task 1")
        task2 = self.repository.add_task("Task 2")

        tasks = self.repository.get_all_tasks()

        assert len(tasks) == 2
        assert task1 in tasks
        assert task2 in tasks

    def test_get_task_by_id_found(self):
        """Test getting a task by ID when it exists."""
        task = self.repository.add_task("Test Task")
        retrieved_task = self.repository.get_task_by_id(task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == task.id
        assert retrieved_task.title == task.title

    def test_get_task_by_id_not_found(self):
        """Test getting a task by ID when it doesn't exist."""
        retrieved_task = self.repository.get_task_by_id(999)

        assert retrieved_task is None

    def test_update_task_title_success(self):
        """Test updating task title successfully."""
        task = self.repository.add_task("Original Title", "Original Description")
        success = self.repository.update_task(task.id, title="New Title")

        assert success is True
        updated_task = self.repository.get_task_by_id(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"  # Should remain unchanged
        assert updated_task.completed is False  # Should remain unchanged

    def test_update_task_description_success(self):
        """Test updating task description successfully."""
        task = self.repository.add_task("Original Title", "Original Description")
        success = self.repository.update_task(task.id, description="New Description")

        assert success is True
        updated_task = self.repository.get_task_by_id(task.id)
        assert updated_task.description == "New Description"
        assert updated_task.title == "Original Title"  # Should remain unchanged
        assert updated_task.completed is False  # Should remain unchanged

    def test_update_task_both_fields_success(self):
        """Test updating both title and description successfully."""
        task = self.repository.add_task("Original Title", "Original Description")
        success = self.repository.update_task(task.id, title="New Title", description="New Description")

        assert success is True
        updated_task = self.repository.get_task_by_id(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"
        assert updated_task.completed is False  # Should remain unchanged

    def test_update_task_not_found(self):
        """Test updating a task that doesn't exist."""
        success = self.repository.update_task(999, title="New Title")

        assert success is False

    def test_update_task_empty_title_fails(self):
        """Test updating task with empty title fails."""
        task = self.repository.add_task("Original Title")
        with pytest.raises(ValueError, match="Title cannot be empty or contain only whitespace"):
            self.repository.update_task(task.id, title="")

    def test_delete_task_success(self):
        """Test deleting a task successfully."""
        task = self.repository.add_task("Test Task")
        success = self.repository.delete_task(task.id)

        assert success is True
        assert self.repository.get_task_by_id(task.id) is None
        assert len(self.repository.get_all_tasks()) == 0

    def test_delete_task_not_found(self):
        """Test deleting a task that doesn't exist."""
        success = self.repository.delete_task(999)

        assert success is False

    def test_mark_task_completed_success(self):
        """Test marking a task as completed successfully."""
        task = self.repository.add_task("Test Task")
        success = self.repository.mark_task_completed(task.id, True)

        assert success is True
        updated_task = self.repository.get_task_by_id(task.id)
        assert updated_task.completed is True

    def test_mark_task_incomplete_success(self):
        """Test marking a task as incomplete successfully."""
        task = self.repository.add_task("Test Task")
        # First mark as complete
        self.repository.mark_task_completed(task.id, True)
        # Then mark as incomplete
        success = self.repository.mark_task_completed(task.id, False)

        assert success is True
        updated_task = self.repository.get_task_by_id(task.id)
        assert updated_task.completed is False

    def test_mark_task_completed_task_not_found(self):
        """Test marking completion status for a task that doesn't exist."""
        success = self.repository.mark_task_completed(999, True)

        assert success is False