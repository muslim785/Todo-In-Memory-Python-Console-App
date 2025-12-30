# Claude Code Instructions for Evolution of Todo — Phase 1

This document contains instructions for regenerating code via Claude Code for the Evolution of Todo — Phase 1 project.

## Spec-Driven Constraints

This project follows strict spec-driven development principles:

- All functionality must originate from written specifications
- No implementation may exist without an approved spec
- Manual code writing is strictly forbidden
- All code must be generated exclusively by Claude Code from refined specs
- No features outside Phase 1 scope may be implemented
- No AI, agents, or chat functionality allowed in Phase I
- No persistence beyond in-memory storage
- Manual code edits are prohibited

## Regeneration Instructions

### To regenerate the entire project:

1. Ensure you have the latest specification in `specs/1-console-todo/spec.md`
2. Use Claude Code to regenerate each component based on the spec:
   - Models from `src/models/task.py`
   - Repository from `src/repositories/task_repository.py`
   - Services from `src/services/task_service.py`
   - CLI interface from `src/cli/console_app.py`
   - Main application from `src/main.py`

### To regenerate specific components:

#### Task Model
- Reference: `specs/1-console-todo/data-model.md`
- File: `src/models/task.py`
- Focus: TodoTask entity with id, title, description, completed fields

#### Task Repository
- Reference: `specs/1-console-todo/data-model.md` and `specs/1-console-todo/contracts/task-service-contract.md`
- File: `src/repositories/task_repository.py`
- Focus: In-memory storage with deterministic ID generation

#### Task Service
- Reference: `specs/1-console-todo/contracts/task-service-contract.md`
- File: `src/services/task_service.py`
- Focus: Business logic layer with validation

#### CLI Interface
- Reference: `specs/1-console-todo/spec.md` user stories
- File: `src/cli/console_app.py`
- Focus: Menu-driven interface for all 5 basic features

## Prohibited Modifications

The following are strictly prohibited:
- Manual editing of any generated code
- Adding AI, agents, or chat functionality to Phase I
- Adding persistent storage beyond in-memory
- Adding features outside Phase 1 scope
- Adding external dependencies beyond what's specified

## Testing and Validation

After regeneration:
1. Run `python -m pytest tests/` to ensure all tests pass
2. Manually test all 5 basic features: Add, View, Update, Delete, Mark Complete/Incomplete
3. Verify the application runs without errors via `python src/main.py`

## Troubleshooting

If regeneration fails:
1. Verify the specification in `specs/1-console-todo/spec.md` is complete and clear
2. Check that all architectural decisions in `specs/1-console-todo/plan.md` are followed
3. Ensure data model definitions in `specs/1-console-todo/data-model.md` are properly implemented