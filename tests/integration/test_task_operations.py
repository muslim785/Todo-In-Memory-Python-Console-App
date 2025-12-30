"""
Integration tests for task operations.
"""
from src.repositories.task_repository import TaskRepository
from src.services.task_service import TaskService


class TestTaskIntegration:
    """Integration tests for task operations across repository and service layers."""

    def setup_method(self):
        """Set up fresh repository and service for each test."""
        self.repository = TaskRepository()
        self.service = TaskService(self.repository)

    def test_full_task_lifecycle(self):
        """Test the complete lifecycle of a task: add, view, update, mark complete, delete."""
        # Add a task
        task = self.service.add_task("Test Task", "Test Description")
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is False

        # Verify it's in the list
        tasks = self.service.get_all_tasks()
        assert len(tasks) == 1
        assert tasks[0].id == task.id

        # Update the task
        success = self.service.update_task(task.id, title="Updated Task", description="Updated Description")
        assert success is True

        # Verify the update
        updated_task = self.service.get_task_by_id(task.id)
        assert updated_task.title == "Updated Task"
        assert updated_task.description == "Updated Description"
        assert updated_task.completed is False

        # Mark as complete
        success = self.service.mark_task_completed(task.id, True)
        assert success is True

        # Verify completion status
        completed_task = self.service.get_task_by_id(task.id)
        assert completed_task.completed is True

        # Delete the task
        success = self.service.delete_task(task.id)
        assert success is True

        # Verify it's gone
        tasks = self.service.get_all_tasks()
        assert len(tasks) == 0
        assert self.service.get_task_by_id(task.id) is None

    def test_multiple_tasks_operations(self):
        """Test operations with multiple tasks."""
        # Add multiple tasks
        task1 = self.service.add_task("Task 1", "Description 1")
        task2 = self.service.add_task("Task 2", "Description 2")
        task3 = self.service.add_task("Task 3", "Description 3")

        # Verify all tasks exist
        tasks = self.service.get_all_tasks()
        assert len(tasks) == 3

        # Update one task
        success = self.service.update_task(task2.id, title="Updated Task 2")
        assert success is True

        # Verify the update
        updated_task = self.service.get_task_by_id(task2.id)
        assert updated_task.title == "Updated Task 2"

        # Mark one task as complete
        success = self.service.mark_task_completed(task1.id, True)
        assert success is True

        # Verify completion status
        completed_task = self.service.get_task_by_id(task1.id)
        assert completed_task.completed is True

        # Delete one task
        success = self.service.delete_task(task3.id)
        assert success is True

        # Verify remaining tasks
        tasks = self.service.get_all_tasks()
        assert len(tasks) == 2
        task_ids = [t.id for t in tasks]
        assert task1.id in task_ids
        assert task2.id in task_ids
        assert task3.id not in task_ids

    def test_task_not_found_scenarios(self):
        """Test operations on non-existent tasks."""
        # Try to get a non-existent task
        task = self.service.get_task_by_id(999)
        assert task is None

        # Try to update a non-existent task
        success = self.service.update_task(999, title="New Title")
        assert success is False

        # Try to delete a non-existent task
        success = self.service.delete_task(999)
        assert success is False

        # Try to mark completion for a non-existent task
        success = self.service.mark_task_completed(999, True)
        assert success is False

        # Try to toggle completion for a non-existent task
        success = self.service.toggle_task_completion(999)
        assert success is False

    def test_task_validation_integration(self):
        """Test validation integration between service and repository."""
        # Try to add a task with empty title - should raise an error
        try:
            self.service.add_task("", "Description")
            assert False, "Expected ValueError for empty title"
        except ValueError:
            pass  # Expected

        # Verify no tasks were added
        tasks = self.service.get_all_tasks()
        assert len(tasks) == 0

        # Add a valid task
        task = self.service.add_task("Valid Task", "Valid Description")
        assert task is not None

        # Try to update with empty title - should raise an error
        try:
            self.service.update_task(task.id, title="")
            assert False, "Expected ValueError for empty title"
        except ValueError:
            pass  # Expected

        # Verify the original task is unchanged
        original_task = self.service.get_task_by_id(task.id)
        assert original_task.title == "Valid Task"