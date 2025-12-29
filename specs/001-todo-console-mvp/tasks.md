---
description: "Task list for Todo In-Memory Python Console Application (Phase I)"
---

# Tasks: Todo Console MVP

**Input**: Design documents from `specs/001-todo-console-mvp/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/

**Tests**: Tests are included as standard validation steps for each user story to ensure correctness.

**Organization**: Tasks are grouped by user story (Add, View, Complete, Update, Delete) to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel
- **[Story]**: [US1] (Add), [US2] (View), [US3] (Complete), [US4] (Update), [US5] (Delete)

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure.

- [x] T001 Create project directories (`src/models`, `src/services`, `src/cli`, `tests/`)
- [x] T002 Initialize `src/main.py` entry point with "Hello World" to verify structure
- [x] T003 Create empty `__init__.py` files in all modules

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented.

- [x] T004 Create `TaskStatus` enum in `src/models/task.py`
- [x] T005 Create `Task` dataclass in `src/models/task.py`
- [x] T006 Implement `TaskManager` class with empty storage in `src/services/task_manager.py`
- [x] T007 Implement `get_all_tasks` method stub in `src/services/task_manager.py`
- [x] T008 Setup basic CLI loop and menu display in `src/cli/interface.py`

**Checkpoint**: Core data structures and menu loop ready.

## Phase 3: User Story 1 - Add Task (Priority: P1)

**Goal**: User can add a task and it is stored in memory.
**Independent Test**: Add a task via CLI, verify success message.

- [x] T009 [US1] Implement `add_task` method in `src/services/task_manager.py` (validate empty description)
- [x] T010 [US1] Implement "Add Task" interaction in `src/cli/interface.py`
- [x] T011 [US1] Connect `main.py` to CLI `add_task` flow
- [x] T012 [US1] Verify "Add Task" flow manually via CLI

## Phase 4: User Story 2 - View Task List (Priority: P1)

**Goal**: User can view the list of added tasks.
**Independent Test**: Add tasks, view them, verify output format.

- [x] T013 [US2] Implement `get_all_tasks` logic in `src/services/task_manager.py`
- [x] T014 [US2] Implement "View Tasks" interaction in `src/cli/interface.py`
- [x] T015 [US2] Format task output as `[ID] [Status] Description` in `src/cli/interface.py`
- [x] T016 [US2] Verify "View Tasks" flow manually via CLI (Empty and Populated states)

## Phase 5: User Story 3 - Mark Task as Complete (Priority: P2)

**Goal**: User can mark a pending task as complete.
**Independent Test**: Mark a task complete, view list to verify status change.

- [x] T017 [US3] Implement `mark_complete` method in `src/services/task_manager.py` (handle ID not found)
- [x] T018 [US3] Implement "Mark Complete" interaction in `src/cli/interface.py`
- [x] T019 [US3] Verify "Mark Complete" flow manually via CLI

## Phase 6: User Story 4 - Update Task (Priority: P2)

**Goal**: User can update a task's description.
**Independent Test**: Update a task, view list to verify text change.

- [x] T020 [US4] Implement `update_task` method in `src/services/task_manager.py` (handle ID not found, empty desc)
- [x] T021 [US4] Implement "Update Task" interaction in `src/cli/interface.py`
- [x] T022 [US4] Verify "Update Task" flow manually via CLI

## Phase 7: User Story 5 - Delete Task (Priority: P2)

**Goal**: User can remove a task.
**Independent Test**: Delete a task, view list to verify removal.

- [x] T023 [US5] Implement `delete_task` method in `src/services/task_manager.py` (handle ID not found)
- [x] T024 [US5] Implement "Delete Task" interaction in `src/cli/interface.py`
- [x] T025 [US5] Verify "Delete Task" flow manually via CLI

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final cleanup and validation.

- [x] T026 Update `quickstart.md` with final usage examples
- [x] T027 Code cleanup (remove unused imports, add docstrings)
- [x] T028 Final end-to-end verification of all 5 commands

## Dependencies & Execution Order

1. **Setup & Foundation** (T001-T008) -> **BLOCKS ALL**
2. **US1 Add** (T009-T012) -> **BLOCKS US2** (Need data to view)
3. **US2 View** (T013-T016) -> **BLOCKS US3, US4, US5** (Need to see IDs to operate on them)
4. **US3, US4, US5** can be implemented in parallel after US2.

## Implementation Strategy

1. **MVP**: Complete Phases 1, 2, 3, 4 (Add + View).
2. **Full Features**: Complete Phases 5, 6, 7 (Complete, Update, Delete).
3. **Polish**: Phase 8.
