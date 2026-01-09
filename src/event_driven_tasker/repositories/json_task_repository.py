import json
import os
from datetime import datetime
from typing import List
from .task_repository_protocol import TaskRepositoryProtocol
from ..task import Task
from ..task_status import TaskStatus


class JsonTaskRepository(TaskRepositoryProtocol):
    TASKS_FILE = "tasks.json"
    
    def __init__(self):
        self.file_path = self.TASKS_FILE
        
    def _ensure_file_exists(self):
        if not os.path.exists(self.file_path):
            with open(self.file_path, 'w') as f:
                json.dump([], f)
    
    def save(self, task: Task) -> None:
        self._ensure_file_exists()
        
        with open(self.file_path, 'r+') as f:
            data = json.load(f)
            task_dict = {
                'id': task.id,
                'description': task.description,
                'status': task.status.value,
                'created_at': task.created_at.isoformat(),
                'user_id': task.user_id
            }
            data.append(task_dict)
            f.seek(0)
            json.dump(data, f)
            f.truncate()
    
    def list(self) -> List[Task]:
        self._ensure_file_exists()
        
        with open(self.file_path, 'r') as f:
            data = json.load(f)
            
        tasks = []
        for task_data in data:
            task = Task(
                id=task_data['id'],
                description=task_data['description'],
                status=TaskStatus(task_data['status']),
                created_at=datetime.fromisoformat(task_data['created_at']),
                user_id=task_data['user_id']
            )
            tasks.append(task)
            
        return tasks
    
    def delete(self, task_id: str) -> None:
        self._ensure_file_exists()
        
        with open(self.file_path, 'r+') as f:
            data = json.load(f)
            data = [task for task in data if task['id'] != task_id]
            f.seek(0)
            json.dump(data, f)
            f.truncate()
