from dataclasses import dataclass
from datetime import datetime


@dataclass
class TaskCompletedEvent:
    task_id: str
    completed_at: datetime
    user_id: str
