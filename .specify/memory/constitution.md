<!--
Sync Impact Report:
- Version change: [TEMPLATE] -> 1.0.0
- Modified principles: Defined Principles I-V based on project scope.
- Added sections: Constraints & Standards, Success Criteria & Workflow.
- Templates requiring updates: None.
-->
# Agentic Evolution of Software — Phase I: In-Memory Todo Console App Constitution

## Core Principles

### I. Spec-Driven Development
Every feature starts with a written spec. Spec updates must precede implementation changes. The workflow is strictly: spec → plan → tasks → execution. No implementation without a corresponding spec task.

### II. Agentic Workflow Integrity
No manual coding is allowed. All changes must originate from agent-generated output (Gemini CLI). Iterations must be traceable and reviewable through the agent's logs and Prompt History Records.

### III. Deterministic Behavior & Correctness
Correctness is paramount. The system must exhibit deterministic behavior. Code must be reliable and error-free under defined conditions.

### IV. Simplicity Before Scalability
Prioritize simplicity in design and implementation. Do not over-engineer for future scalability that is out of scope. Use in-memory storage as mandated for Phase I.

### V. Separation of Concerns
Maintain a clear separation of concerns in the project structure. Logic, data, and interface (CLI) should be distinct and modular to ensure maintainability and readability.

## Constraints & Standards

**Language**: Python 3.13+
**Runtime**: Local CLI execution only
**Storage**: In-memory only (no files, no databases)
**Tooling**: UV, Gemini CLI, Spec-Kit Plus
**Scope**: Strictly Phase I requirements (Add, Delete, Update, View, Mark Complete)

## Success Criteria & Workflow

**Workflow**:
1.  **Spec**: Define features and requirements.
2.  **Plan**: Architect the solution using Spec-Kit Plus.
3.  **Tasks**: Break down into testable units.
4.  **Execute**: Implement via Gemini CLI.

**Success Criteria**:
-   All 5 basic features (Add, Delete, Update, View, Complete) implemented and functional.
-   CLI app runs without errors.
-   Codebase reflects clean structure and separation of logic.
-   Full agentic workflow is documented and reproducible.
-   Phase I accepted without scope creep.

## Governance

This Constitution supersedes all other practices.
-   **Amendments**: Require documentation and explicit approval.
-   **Compliance**: All changes must verify compliance with these principles, especially the "No manual edits" rule.
-   **Traceability**: Every prompt and outcome must be recorded in a Prompt History Record (PHR).

**Version**: 1.0.0 | **Ratified**: 2025-12-29 | **Last Amended**: 2025-12-29