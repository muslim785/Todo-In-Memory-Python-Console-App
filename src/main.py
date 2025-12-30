"""
Main entry point for the console todo application.
"""
import sys
import os
# Add the src directory to the Python path so imports work
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.repositories.task_repository import TaskRepository
from src.services.task_service import TaskService
from src.cli.console_app import ConsoleApp


def main():
    """
    Initialize and run the console todo application.
    """
    # Initialize the repository and service
    repository = TaskRepository()
    service = TaskService(repository)

    # Create and run the console application
    app = ConsoleApp(service)
    app.run()


if __name__ == "__main__":
    main()