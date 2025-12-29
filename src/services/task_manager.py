from typing import List, Dict, Optional
from src.models.task import Task, TaskStatus

class TaskManager:
    def __init__(self):
        self.tasks: Dict[int, Task] = {}
        self.next_id: int = 1

    def get_all_tasks(self) -> List[Task]:
        return list(self.tasks.values())

    def add_task(self, description: str) -> Task:
        if not description or not description.strip():
            raise ValueError("Description cannot be empty.")
        
        task = Task(id=self.next_id, description=description)
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task

    def mark_complete(self, task_id: int) -> Task:
        if task_id not in self.tasks:
            raise KeyError(f"Task ID {task_id} not found.")
        
        task = self.tasks[task_id]
        task.status = TaskStatus.COMPLETED
        return task

    def update_task(self, task_id: int, description: str) -> Task:
        if task_id not in self.tasks:
            raise KeyError(f"Task ID {task_id} not found.")
        if not description or not description.strip():
            raise ValueError("Description cannot be empty.")
        
        task = self.tasks[task_id]
        task.description = description
        return task

    def delete_task(self, task_id: int) -> None:
        if task_id not in self.tasks:
             raise KeyError(f"Task ID {task_id} not found.")
        del self.tasks[task_id]
