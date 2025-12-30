"""
Unit tests for the ConsoleApp.
"""
from src.cli.console_app import ConsoleApp
from src.services.task_service import TaskService
from src.repositories.task_repository import TaskRepository


class TestConsoleApp:
    """Tests for the ConsoleApp."""

    def setup_method(self):
        """Set up a fresh console app for each test."""
        self.repository = TaskRepository()
        self.service = TaskService(self.repository)
        self.app = ConsoleApp(self.service)

    def test_console_app_initialization(self):
        """Test that the console app initializes correctly with a service."""
        assert self.app.task_service is not None
        assert isinstance(self.app.task_service, TaskService)

    def test_display_menu_runs_without_error(self):
        """Test that the display menu method runs without error."""
        # This test just verifies that the method can be called without crashing
        # We can't easily test the output since it uses print statements
        try:
            self.app.display_menu()
        except Exception as e:
            assert False, f"display_menu() raised an exception: {e}"

    def test_get_user_choice_runs_without_error(self, monkeypatch):
        """Test that get_user_choice method runs without error (with mocked input)."""
        # Mock the input function to return a test value
        monkeypatch.setattr('builtins.input', lambda _: '1')

        try:
            choice = self.app.get_user_choice()
            assert choice == '1'
        except Exception as e:
            assert False, f"get_user_choice() raised an exception: {e}"