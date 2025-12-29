---
description: "Task list for Repository Setup & Context Initialization"
---

# Tasks: Repository Setup

**Input**: Design documents from `specs/002-repo-setup/`
**Prerequisites**: plan.md, spec.md

**Tests**: Verification via file system checks.

**Organization**: Tasks are grouped by user story (Initialization, Governance).

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel
- **[Story]**: [US1] (Initialization), [US2] (Governance)

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Ensure foundational directory structure exists.

- [x] T001 Create `history/adr` directory for architectural decision records
- [x] T002 Verify `src/` directory exists (from previous feature)
- [x] T003 Verify `specs/` directory exists

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: None for this documentation-heavy feature.

## Phase 3: User Story 1 - Repository Initialization (Priority: P1)

**Goal**: Repo has all required context files (`README.md`, `CLAUDE.md`).
**Independent Test**: Check for file existence and specific content sections.

- [x] T004 [P] [US1] Create `README.md` with "Setup Instructions" section
- [x] T005 [P] [US1] Create `CLAUDE.md` with "Claude Code Instructions" section
- [x] T006 [US1] Verify `GEMINI.md` exists and is readable

## Phase 4: User Story 2 - Constitution and Governance (Priority: P1)

**Goal**: Constitution serves as the single source of truth.
**Independent Test**: Read Constitution and verify core principles.

- [x] T007 [US2] Verify `.specify/memory/constitution.md` exists and contains "No manual coding" principle
- [x] T008 [US2] Update `README.md` to link to the Constitution

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Final validation.

- [x] T009 Run `quickstart.md` verification steps
- [x] T010 Final check of repository structure against plan

## Dependencies & Execution Order

1. **Setup** (T001-T003) -> **BLOCKS ALL**
2. **US1 & US2** (T004-T008) -> Can run in parallel
3. **Polish** (T009-T010)

## Implementation Strategy

1. **Structure**: Create directories.
2. **Content**: Create/Verify markdown files.
3. **Validation**: Check against spec.
