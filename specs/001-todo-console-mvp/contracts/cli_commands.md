# Contract: CLI Interaction

**Interface**: Standard Input/Output (stdin/stdout)

## Main Menu

displayed on start and after each action.

```text
=== Todo Console App ===
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Exit
Select an option: 
```

## Command Flows

### 1. Add Task
- **Prompt**: `Enter task description: `
- **Input**: `<text>`
- **Success Output**: `Task added: [ID] <text>`
- **Error Output**: `Error: Description cannot be empty.`

### 2. View Tasks
- **Output (Empty)**: `No tasks found.`
- **Output (Populated)**:
  ```text
  [1] [PENDING] Buy milk
  [2] [COMPLETED] Walk dog
  ```

### 3. Update Task
- **Prompt 1**: `Enter Task ID: `
- **Prompt 2**: `Enter new description: `
- **Success Output**: `Task [ID] updated.`
- **Error Output**: `Error: Task ID [ID] not found.`

### 4. Delete Task
- **Prompt**: `Enter Task ID: `
- **Success Output**: `Task [ID] deleted.`
- **Error Output**: `Error: Task ID [ID] not found.`

### 5. Mark Complete
- **Prompt**: `Enter Task ID: `
- **Success Output**: `Task [ID] marked as COMPLETED.`
- **Error Output**: `Error: Task ID [ID] not found.`

### 6. Exit
- **Action**: Terminate application.
- **Output**: `Goodbye!`
