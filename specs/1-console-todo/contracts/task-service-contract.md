# Task Service Contract: Evolution of Todo — Phase 1 (Basic Console Todo System)

**Feature**: Console Todo Application
**Date**: 2025-12-30
**Plan**: [Implementation Plan](../plan.md)

## Task Service Interface

This document defines the contract for the task service layer that implements the business logic for the todo application.

### Service: TaskService

#### Method: add_task

**Purpose**: Create a new todo task

**Input**:
- `title`: string (required) - The task title (must not be empty)
- `description`: string (optional) - The task description

**Output**:
- Success: `TodoTask` object with assigned ID and completion status set to False
- Error: Error message string

**Validation**:
- Title must not be empty
- Title must not exceed 255 characters

#### Method: get_all_tasks

**Purpose**: Retrieve all tasks in the repository

**Input**: None

**Output**:
- Success: List of `TodoTask` objects
- Error: Error message string

#### Method: get_task_by_id

**Purpose**: Retrieve a specific task by its ID

**Input**:
- `task_id`: integer (required) - The unique identifier of the task

**Output**:
- Success: `TodoTask` object or None if not found
- Error: Error message string

#### Method: update_task

**Purpose**: Update the title and/or description of an existing task

**Input**:
- `task_id`: integer (required) - The unique identifier of the task
- `title`: string (optional) - The new title (if provided)
- `description`: string (optional) - The new description (if provided)

**Output**:
- Success: Boolean indicating success (True if updated, False if task not found)
- Error: Error message string

**Constraints**:
- Completion status remains unchanged during update operations
- Task ID cannot be modified

#### Method: delete_task

**Purpose**: Remove a task from the repository

**Input**:
- `task_id`: integer (required) - The unique identifier of the task to delete

**Output**:
- Success: Boolean indicating success (True if deleted, False if task not found)
- Error: Error message string

#### Method: mark_task_completed

**Purpose**: Update the completion status of a task

**Input**:
- `task_id`: integer (required) - The unique identifier of the task
- `completed`: boolean (required) - The new completion status

**Output**:
- Success: Boolean indicating success (True if updated, False if task not found)
- Error: Error message string

## Task Repository Interface

### Method: add_task

**Purpose**: Persist a new task to storage

**Input**: `TodoTask` object (with title, description, completed status)

**Output**:
- Success: The saved `TodoTask` object with assigned ID
- Error: Error message string

### Method: get_all_tasks

**Purpose**: Retrieve all tasks from storage

**Input**: None

**Output**:
- Success: List of all `TodoTask` objects
- Error: Error message string

### Method: get_task_by_id

**Purpose**: Retrieve a specific task from storage by ID

**Input**: `task_id` integer

**Output**:
- Success: `TodoTask` object or None if not found
- Error: Error message string

### Method: update_task

**Purpose**: Update an existing task in storage

**Input**: `TodoTask` object (with updated properties)

**Output**:
- Success: Boolean indicating success
- Error: Error message string

### Method: delete_task

**Purpose**: Remove a task from storage

**Input**: `task_id` integer

**Output**:
- Success: Boolean indicating success
- Error: Error message string

## Error Handling Contract

All service methods must handle errors gracefully and return appropriate error messages for:
- Invalid inputs (e.g., empty title)
- Non-existent task IDs
- Other exceptional conditions