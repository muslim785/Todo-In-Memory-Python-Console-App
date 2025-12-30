---
description: "Task list for Evolution of Todo — Phase 1 (Basic Console Todo System)"
---

# Tasks: Evolution of Todo — Phase 1 (Basic Console Todo System)

**Input**: Design documents from `/specs/1-console-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/
- [x] T002 Initialize Python 3.13 project with basic dependencies
- [x] T003 [P] Create src/models/ directory structure
- [x] T004 [P] Create src/repositories/ directory structure
- [x] T005 [P] Create src/services/ directory structure
- [x] T006 [P] Create src/cli/ directory structure
- [x] T007 [P] Create tests/unit/ directory structure
- [x] T008 [P] Create tests/integration/ directory structure
- [x] T009 [P] Create tests/contract/ directory structure
- [x] T010 Create requirements.txt with project dependencies

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Foundational tasks for the console todo application:

- [x] T011 Create TodoTask model in src/models/task.py
- [x] T012 Create TaskRepository interface in src/repositories/task_repository.py
- [x] T013 Implement in-memory TaskRepository in src/repositories/task_repository.py
- [x] T014 Create TaskService in src/services/task_service.py
- [x] T015 Set up error handling framework in src/exceptions.py
- [x] T016 Create application entry point in src/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Todo Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their todo list with a title, optional description, and default incomplete status

**Independent Test**: Run the console application, enter the add task command, provide task details, and verify the task appears in the list with a unique ID and completion status of incomplete

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T017 [P] [US1] Unit test for TodoTask model validation in tests/unit/models/test_task.py
- [x] T018 [P] [US1] Unit test for TaskRepository add_task method in tests/unit/repositories/test_task_repository.py
- [x] T019 [P] [US1] Unit test for TaskService add_task method in tests/unit/services/test_task_service.py

### Implementation for User Story 1

- [x] T020 [P] [US1] Implement TodoTask model with validation in src/models/task.py
- [x] T021 [US1] Implement add_task method in src/repositories/task_repository.py
- [x] T022 [US1] Implement add_task method in src/services/task_service.py
- [x] T023 [US1] Create CLI command for adding tasks in src/cli/console_app.py
- [x] T024 [US1] Integrate add task functionality with main application in src/main.py
- [x] T025 [US1] Add input validation for empty titles in src/services/task_service.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Todo List (Priority: P1)

**Goal**: Enable users to view all tasks in their todo list with ID, title, description, and completion status

**Independent Test**: Add tasks and then view the complete list to verify all tasks are displayed correctly with their ID, title, description and completion status

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T026 [P] [US2] Unit test for get_all_tasks method in tests/unit/repositories/test_task_repository.py
- [x] T027 [P] [US2] Unit test for TaskService get_all_tasks method in tests/unit/services/test_task_service.py
- [x] T028 [P] [US2] Integration test for viewing task list in tests/integration/test_task_operations.py

### Implementation for User Story 2

- [x] T029 [P] [US2] Implement get_all_tasks method in src/repositories/task_repository.py
- [x] T030 [US2] Implement get_all_tasks method in src/services/task_service.py
- [x] T031 [US2] Create CLI command for viewing tasks in src/cli/console_app.py
- [x] T032 [US2] Format task display with clear status indicators in src/cli/console_app.py
- [x] T033 [US2] Handle empty task list scenario in src/cli/console_app.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P1)

**Goal**: Enable users to mark tasks as complete or incomplete by toggling their completion status

**Independent Test**: Mark tasks as complete/incomplete and verify the status updates correctly without affecting other tasks

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T034 [P] [US3] Unit test for mark_task_completed method in tests/unit/repositories/test_task_repository.py
- [x] T035 [P] [US3] Unit test for TaskService mark_task_completed method in tests/unit/services/test_task_service.py
- [x] T036 [P] [US3] Integration test for marking tasks complete/incomplete in tests/integration/test_task_operations.py

### Implementation for User Story 3

- [x] T037 [P] [US3] Implement mark_task_completed method in src/repositories/task_repository.py
- [x] T038 [US3] Implement mark_task_completed method in src/services/task_service.py
- [x] T039 [US3] Create CLI command for marking tasks complete/incomplete in src/cli/console_app.py
- [x] T040 [US3] Handle invalid task ID gracefully in src/services/task_service.py
- [x] T041 [US3] Validate task exists before marking completion in src/services/task_service.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Task Details (Priority: P2)

**Goal**: Enable users to update the title and description of existing tasks while preserving completion status

**Independent Test**: Update task details and verify the changes are preserved while completion status remains unchanged

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [x] T042 [P] [US4] Unit test for update_task method in tests/unit/repositories/test_task_repository.py
- [x] T043 [P] [US4] Unit test for TaskService update_task method in tests/unit/services/test_task_service.py
- [x] T044 [P] [US4] Integration test for updating task details in tests/integration/test_task_operations.py

### Implementation for User Story 4

- [x] T045 [P] [US4] Implement update_task method in src/repositories/task_repository.py
- [x] T046 [US4] Implement update_task method in src/services/task_service.py
- [x] T047 [US4] Create CLI command for updating tasks in src/cli/console_app.py
- [x] T048 [US4] Preserve completion status during updates in src/services/task_service.py
- [x] T049 [US4] Handle invalid task ID gracefully in src/services/task_service.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P2)

**Goal**: Enable users to remove tasks from their todo list by ID

**Independent Test**: Delete a task and verify it no longer appears in the list while other tasks remain unaffected

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [x] T050 [P] [US5] Unit test for delete_task method in tests/unit/repositories/test_task_repository.py
- [x] T051 [P] [US5] Unit test for TaskService delete_task method in tests/unit/services/test_task_service.py
- [x] T052 [P] [US5] Integration test for deleting tasks in tests/integration/test_task_operations.py

### Implementation for User Story 5

- [x] T053 [P] [US5] Implement delete_task method in src/repositories/task_repository.py
- [x] T054 [US5] Implement delete_task method in src/services/task_service.py
- [x] T055 [US5] Create CLI command for deleting tasks in src/cli/console_app.py
- [x] T056 [US5] Handle invalid task ID gracefully in src/services/task_service.py
- [x] T057 [US5] Verify task removal from list in src/cli/console_app.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T058 [P] Create main menu interface in src/cli/console_app.py
- [x] T059 [P] Implement error handling and user-friendly messages in src/cli/console_app.py
- [x] T060 [P] Add input validation across all CLI commands in src/cli/console_app.py
- [x] T061 [P] Create README.md with project overview and setup instructions
- [x] T062 [P] Create CLAUDE.md with instructions for Claude Code execution
- [x] T063 [P] Add logging for application operations in src/main.py
- [x] T064 [P] Create requirements.txt with project dependencies
- [x] T065 Run quickstart validation and update documentation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for TodoTask model validation in tests/unit/models/test_task.py"
Task: "Unit test for TaskRepository add_task method in tests/unit/repositories/test_task_repository.py"
Task: "Unit test for TaskService add_task method in tests/unit/services/test_task_service.py"

# Launch all models for User Story 1 together:
Task: "Implement TodoTask model with validation in src/models/task.py"
Task: "Implement add_task method in src/repositories/task_repository.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence