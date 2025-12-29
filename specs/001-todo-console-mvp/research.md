# Research & Technical Decisions: Todo Console MVP

**Feature**: 001-todo-console-mvp
**Date**: 2025-12-29

## Architecture Decisions

### Language & Runtime
- **Decision**: Python 3.13+
- **Rationale**: Mandated by project constraints.
- **Libraries**: Standard library only (no external dependencies for core logic).
  - `dataclasses`: For the Task entity.
  - `enum`: For Task status.
  - `typing`: For type hints.

### Project Structure
- **Decision**: Modular structure with separation of concerns.
- **Rationale**: Principle V (Separation of Concerns).
- **Layout**:
  - `src/models`: Data entities (`Task`).
  - `src/services`: Business logic (`TaskManager` class for in-memory storage).
  - `src/cli`: User interaction (menus, input handling).
  - `src/main.py`: Entry point.

### Data Storage
- **Decision**: In-Memory List/Dictionary.
- **Rationale**: Mandated by constraints. Simple `List[Task]` or `Dict[int, Task]` in `TaskManager` class.
- **Trade-off**: Data loss on exit (accepted per spec).

### ID Generation
- **Decision**: Simple auto-increment integer.
- **Rationale**: Sufficient for single-session in-memory usage.

## Alternatives Considered

- **SQLite**: Rejected due to "In-memory only" constraint.
- **Rich/Click Libraries**: Rejected to minimize dependencies and stick to "Simplicity before Scalability" for this phase, unless UI gets complex (basic `input()` and `print()` are sufficient).

## Unresolved Questions

- None. Requirements are clear.
