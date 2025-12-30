"""
Console application for the todo system.
"""
from typing import Optional
from src.services.task_service import TaskService
from src.models.task import TodoTask


class ConsoleApp:
    """
    Command-line interface for the todo application.
    Handles user input and displays results.
    """

    def __init__(self, task_service: TaskService):
        """
        Initialize the console application with a task service.

        Args:
            task_service: The service to handle task operations
        """
        self.task_service = task_service

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*40)
        print("Todo Application")
        print("="*40)
        print("1. Add Task")
        print("2. View Task List")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")
        print("-"*40)

    def get_user_choice(self) -> str:
        """
        Get the user's menu choice.

        Returns:
            The user's choice as a string
        """
        try:
            choice = input("Enter your choice (1-6): ").strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            print("\nExiting application...")
            return "6"

    def add_task(self):
        """Handle adding a new task."""
        print("\n--- Add Task ---")
        try:
            title = input("Enter task title: ").strip()
            if not title:
                print("Error: Title cannot be empty.")
                return

            description = input("Enter task description (optional): ").strip()

            task = self.task_service.add_task(title, description)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def view_task_list(self):
        """Handle viewing the task list."""
        print("\n--- View Task List ---")
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        print(f"Found {len(tasks)} task(s):")
        for task in tasks:
            status = "Complete" if task.completed else "Incomplete"
            print(f"ID: {task.id}, Title: {task.title}, Description: {task.description or 'None'}, Status: {status}")

    def update_task(self):
        """Handle updating an existing task."""
        print("\n--- Update Task ---")
        try:
            task_id_str = input("Enter task ID to update: ").strip()
            if not task_id_str.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_str)
            task = self.task_service.get_task_by_id(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            print(f"Current task: {task.title} - {task.description}")
            new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep current): ").strip()
            new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep current): ").strip()

            # Use None to indicate no change, or the new value if provided
            title_update = new_title if new_title else None
            description_update = new_description if new_description else None

            # Only update if at least one field is being changed
            if title_update is not None or description_update is not None:
                success = self.task_service.update_task(task_id, title_update, description_update)
                if success:
                    print("Task updated successfully.")
                else:
                    print("Error: Failed to update task.")
            else:
                print("No changes made to the task.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def delete_task(self):
        """Handle deleting a task."""
        print("\n--- Delete Task ---")
        try:
            task_id_str = input("Enter task ID to delete: ").strip()
            if not task_id_str.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_str)
            task = self.task_service.get_task_by_id(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            confirm = input(f"Are you sure you want to delete task '{task.title}'? (y/N): ").strip().lower()
            if confirm in ['y', 'yes']:
                success = self.task_service.delete_task(task_id)
                if success:
                    print("Task deleted successfully.")
                else:
                    print("Error: Failed to delete task.")
            else:
                print("Task deletion cancelled.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def mark_task_completion(self):
        """Handle marking a task as complete or incomplete."""
        print("\n--- Mark Task Complete/Incomplete ---")
        try:
            task_id_str = input("Enter task ID: ").strip()
            if not task_id_str.isdigit():
                print("Error: Task ID must be a number.")
                return

            task_id = int(task_id_str)
            task = self.task_service.get_task_by_id(task_id)
            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            current_status = "Complete" if task.completed else "Incomplete"
            new_status = input(f"Task is currently {current_status}. Mark as (c)omplete or (i)ncomplete? ").strip().lower()

            if new_status in ['c', 'complete']:
                success = self.task_service.mark_task_completed(task_id, True)
                if success:
                    print("Task marked as complete.")
                else:
                    print("Error: Failed to update task status.")
            elif new_status in ['i', 'incomplete']:
                success = self.task_service.mark_task_completed(task_id, False)
                if success:
                    print("Task marked as incomplete.")
                else:
                    print("Error: Failed to update task status.")
            else:
                print("Invalid input. Please enter 'c' for complete or 'i' for incomplete.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo Application!")
        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_task_list()
            elif choice == "3":
                self.update_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.mark_task_completion()
            elif choice == "6":
                print("Thank you for using the Todo Application. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")

            # Pause to let user see the result before showing menu again
            input("\nPress Enter to continue...")