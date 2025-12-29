# Contract: TaskManager Service Interface

**Language**: Python
**Module**: `src.services.task_manager`
**Class**: `TaskManager`

## Methods

### `add_task`
- **Input**: `description: str`
- **Output**: `Task` (The created task with assigned ID)
- **Raises**: `ValueError` if description is empty.

### `get_task`
- **Input**: `task_id: int`
- **Output**: `Optional[Task]` (The task if found, else None)

### `get_all_tasks`
- **Input**: None
- **Output**: `List[Task]` (List of all tasks)

### `update_task`
- **Input**: `task_id: int`, `description: str`
- **Output**: `Task` (The updated task)
- **Raises**: 
  - `ValueError` if description is empty.
  - `KeyError` (or custom `TaskNotFoundError`) if ID not found.

### `delete_task`
- **Input**: `task_id: int`
- **Output**: `bool` (True if deleted, False if ID not found - or raise Error depending on preference. *Decision: Return bool for simplicity or raise Error? Let's go with raising Error for consistency with Update.*)
- **Refined Output**: `None`
- **Raises**: `KeyError` if ID not found.

### `mark_complete`
- **Input**: `task_id: int`
- **Output**: `Task` (The updated task)
- **Raises**: `KeyError` if ID not found.
