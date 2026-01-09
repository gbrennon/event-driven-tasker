from datetime import datetime
from event_driven_tasker.task import Task
from event_driven_tasker.task_status import TaskStatus
from event_driven_tasker.events.task_completed_event import TaskCompletedEvent


def test_task_completed_event_creation():
    event = TaskCompletedEvent(
        task_id="1",
        completed_at=datetime.now(),
        user_id="user123"
    )
    assert event.task_id == "1"
    assert event.user_id == "user123"


def test_task_complete_creates_event():
    created_at = datetime.now()
    task = Task(
        id="1",
        description="Test task",
        status=TaskStatus.PENDING,
        created_at=created_at,
        user_id="user123"
    )
    
    # Act
    task.complete()
    events = task.collect_events()
    
    # Assert
    assert len(events) == 1
    event = events[0]
    assert isinstance(event, TaskCompletedEvent)
    assert event.task_id == "1"
    assert event.user_id == "user123"
    assert task.status == TaskStatus.COMPLETED


def test_collect_events_returns_and_clears_events():
    created_at = datetime.now()
    task = Task(
        id="1",
        description="Test task",
        status=TaskStatus.PENDING,
        created_at=created_at,
        user_id="user123"
    )
    
    # Act
    task.complete()
    events = task.collect_events()
    
    # Assert
    assert len(events) == 1
    assert len(task.collect_events()) == 0
