"""
Unit tests for the TodoTask model.
"""
import pytest
from src.models.task import TodoTask, validate_title


class TestTodoTask:
    """Tests for the TodoTask model."""

    def test_create_task_with_valid_data(self):
        """Test creating a task with valid data."""
        task = TodoTask(id=1, title="Test Task", description="Test Description", completed=False)
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is False

    def test_create_task_defaults(self):
        """Test creating a task with default values."""
        task = TodoTask(id=1, title="Test Task")
        assert task.id == 1
        assert task.title == "Test Task"
        assert task.description == ""
        assert task.completed is False

    def test_create_task_invalid_id_negative(self):
        """Test creating a task with negative ID."""
        with pytest.raises(ValueError):
            TodoTask(id=-1, title="Test Task")

    def test_create_task_invalid_id_zero(self):
        """Test creating a task with zero ID."""
        with pytest.raises(ValueError):
            TodoTask(id=0, title="Test Task")

    def test_create_task_invalid_title_empty(self):
        """Test creating a task with empty title."""
        with pytest.raises(ValueError):
            TodoTask(id=1, title="")

    def test_create_task_invalid_title_whitespace_only(self):
        """Test creating a task with whitespace-only title."""
        with pytest.raises(ValueError):
            TodoTask(id=1, title="   ")

    def test_create_task_invalid_completed_type(self):
        """Test creating a task with non-boolean completed status."""
        with pytest.raises(ValueError):
            TodoTask(id=1, title="Test Task", completed="true")


class TestValidateTitle:
    """Tests for the validate_title function."""

    def test_validate_title_valid(self):
        """Test validating a valid title."""
        assert validate_title("Valid Title") is True

    def test_validate_title_empty(self):
        """Test validating an empty title."""
        with pytest.raises(ValueError, match="Title cannot be empty or contain only whitespace"):
            validate_title("")

    def test_validate_title_whitespace_only(self):
        """Test validating a whitespace-only title."""
        with pytest.raises(ValueError, match="Title cannot be empty or contain only whitespace"):
            validate_title("   ")