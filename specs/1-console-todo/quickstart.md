# Quickstart Guide: Evolution of Todo — Phase 1 (Basic Console Todo System)

**Feature**: Console Todo Application
**Date**: 2025-12-30
**Plan**: [Implementation Plan](plan.md)

## Getting Started

This guide provides instructions for setting up and running the console-based todo application.

### Prerequisites

- Python 3.13 or higher
- UV package manager (for dependency management as specified in constitution)

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Install dependencies using UV:
   ```bash
   uv sync
   ```

   Or if starting fresh:
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   uv pip install --requirement requirements.txt
   ```

### Running the Application

Execute the main application file:

```bash
python src/main.py
```

Or using UV:
```bash
uv run src/main.py
```

### Using the Application

Once the application starts, you'll see a menu with the following options:

1. **Add Task** - Create a new todo item
   - Enter title (required)
   - Optionally enter description

2. **View Task List** - Display all tasks
   - Shows ID, title, description, and completion status

3. **Update Task** - Modify an existing task
   - Enter task ID
   - Optionally update title or description

4. **Delete Task** - Remove a task
   - Enter task ID to delete

5. **Mark Task Complete/Incomplete** - Toggle completion status
   - Enter task ID
   - Specify whether to mark as complete or incomplete

6. **Exit** - Quit the application

### Example Usage

```
Todo Application
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit

Enter your choice: 1
Enter task title: Buy groceries
Enter task description (optional): Milk, bread, eggs
Task added successfully with ID: 1

Enter your choice: 2
ID: 1, Title: Buy groceries, Description: Milk, bread, eggs, Status: Incomplete
```

### Development

To run tests:
```bash
python -m pytest tests/
```

To run with debugging:
```bash
python -m pdb src/main.py
```