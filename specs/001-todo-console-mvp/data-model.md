# Data Model: Todo Console MVP

## Entities

### Task

Represents a single unit of work to be tracked.

| Field | Type | Required | Description | Constraints |
|-------|------|----------|-------------|-------------|
| `id` | `int` | Yes | Unique identifier | Auto-incremented, > 0 |
| `description` | `str` | Yes | What needs to be done | Non-empty, max 200 chars (soft limit) |
| `status` | `TaskStatus` | Yes | Current state | `PENDING` or `COMPLETED` |

### TaskStatus (Enum)

| Value | Description |
|-------|-------------|
| `PENDING` | Task is active and needs action |
| `COMPLETED` | Task is finished |

## State Management

### TaskManager

In-memory container for tasks.

- **Storage**: `Dict[int, Task]` mapping ID to Task instance.
- **Counter**: `int` tracking the next available ID.

## Validation Rules

1. **Description**: Must not be empty or whitespace only.
2. **ID**: Must be unique within the current session.
3. **Status**: Must be a valid `TaskStatus` enum member.
