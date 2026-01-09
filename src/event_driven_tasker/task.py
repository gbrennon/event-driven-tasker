from datetime import datetime
from .task_status import TaskStatus
from .events.task_completed_event import TaskCompletedEvent


class Task:
    def __init__(
        self,
        id: str,
        description: str,
        status: TaskStatus,
        created_at: datetime,
        user_id: str,
    ) -> None:
        self._id = id
        self._description = description
        self._status = status
        self._created_at = created_at
        self._user_id = user_id
        self._events: list = []

    @property
    def id(self) -> str:
        return self._id

    @property
    def description(self) -> str:
        return self._description

    @property
    def status(self) -> TaskStatus:
        return self._status

    @property
    def created_at(self) -> datetime:
        return self._created_at

    @property
    def user_id(self) -> str:
        return self._user_id

    def complete(self) -> None:
        self._status = TaskStatus.COMPLETED
        event = TaskCompletedEvent(
            task_id=self._id,
            completed_at=datetime.now(),
            user_id=self._user_id
        )
        self._events.append(event)

    def collect_events(self) -> list:
        events = self._events.copy()
        self._events.clear()
        return events
