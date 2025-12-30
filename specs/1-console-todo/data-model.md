# Data Model: Evolution of Todo — Phase 1 (Basic Console Todo System)

**Feature**: Console Todo Application
**Date**: 2025-12-30
**Plan**: [Implementation Plan](plan.md)

## TodoTask Entity

### Attributes

- **id**: `int` (required, unique, auto-generated)
  - Represents the unique identifier for the task
  - Generated deterministically by the repository
  - Must be unique within a session

- **title**: `str` (required)
  - Represents the task title
  - Cannot be empty or None
  - Validation: Length > 0

- **description**: `str` (optional, default: "")
  - Represents the optional task description
  - Can be empty string if not provided

- **completed**: `bool` (required, default: False)
  - Represents the completion status
  - False = incomplete, True = complete
  - Default value is False (incomplete) when creating new tasks

### Validation Rules

- Title must not be empty (length > 0)
- ID must be unique within the session
- ID must be positive integer

### State Transitions

- `incomplete` → `complete`: When task is marked as complete
- `complete` → `incomplete`: When completed task is marked as incomplete

## Task Repository Interface

### Methods

- **add_task(title: str, description: str = "") -> TodoTask**
  - Creates a new task with unique ID
  - Sets completion status to False by default
  - Returns the created TodoTask object

- **get_all_tasks() -> List[TodoTask]**
  - Returns all tasks in the repository
  - Returns empty list if no tasks exist

- **get_task_by_id(task_id: int) -> Optional[TodoTask]**
  - Returns task with specified ID
  - Returns None if task doesn't exist

- **update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool**
  - Updates task title and/or description
  - Does not change completion status
  - Returns True if update successful, False if task not found

- **delete_task(task_id: int) -> bool**
  - Removes task with specified ID
  - Returns True if deletion successful, False if task not found

- **mark_task_completed(task_id: int, completed: bool) -> bool**
  - Updates the completion status of a task
  - Returns True if update successful, False if task not found

### Constraints

- All operations must be thread-safe in a single-threaded context
- IDs must be deterministic and sequential within a session
- Repository must maintain data integrity