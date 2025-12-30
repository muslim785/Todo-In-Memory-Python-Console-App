# Evolution of Todo — Phase 1 (Basic Console Todo System)

A console-based todo application implemented in Python that supports the 5 Basic-Level features: Add Task, View Task List, Update Task, Delete Task, and Mark Task as Complete/Incomplete.

## Features

- Add new tasks with title and optional description
- View all tasks with their completion status
- Update existing task details
- Delete tasks
- Mark tasks as complete or incomplete
- In-memory storage for the duration of the session

## Prerequisites

- Python 3.13 or higher
- UV package manager (for dependency management)

## Installation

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

## Usage

Run the application:

```bash
python src/main.py
```

Or using UV:
```bash
uv run src/main.py
```

The application will present a menu with the following options:
1. Add Task - Create a new todo item
2. View Task List - Display all tasks
3. Update Task - Modify an existing task
4. Delete Task - Remove a task
5. Mark Task Complete/Incomplete - Toggle completion status
6. Exit - Quit the application

## Project Structure

```
src/
├── models/
│   └── task.py          # TodoTask entity definition
├── repositories/
│   └── task_repository.py  # In-memory task storage
├── services/
│   └── task_service.py  # Business logic layer
├── cli/
│   └── console_app.py   # Command-line interface
├── exceptions.py        # Custom exception definitions
└── main.py              # Application entry point
```

## Architecture

The application follows clean architecture principles with clear separation between:
- **Models**: Data structures and validation
- **Repositories**: Data storage and retrieval
- **Services**: Business logic
- **CLI**: User interface

## Testing

To run tests:
```bash
python -m pytest tests/
```

## License

[Specify license if applicable]