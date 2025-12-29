from dataclasses import dataclass
from enum import Enum, auto

class TaskStatus(Enum):
    PENDING = auto()
    COMPLETED = auto()

@dataclass
class Task:
    id: int
    description: str
    status: TaskStatus = TaskStatus.PENDING
