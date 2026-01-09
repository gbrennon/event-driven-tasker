from typing import Protocol, List
from ..task import Task


class TaskRepositoryProtocol(Protocol):
    def save(self, task: Task) -> None:
        ...
    
    def list(self) -> List[Task]:
        ...
    
    def delete(self, task_id: str) -> None:
        ...
