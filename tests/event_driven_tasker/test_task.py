from event_driven_tasker.task import Task
from event_driven_tasker.task_status import TaskStatus
from event_driven_tasker.events.task_completed_event import TaskCompletedEvent
from datetime import datetime


class TestTask:
    def test_task_properties_when_initialized_then_returns_correct_values(self):
        # Arrange
        created_at = datetime.now()
        task = Task(
            id="1",
            description="Test task",
            status=TaskStatus.PENDING,
            created_at=created_at,
            user_id="user123"
        )
        
        # Act & Assert
        assert task.id == "1"
        assert task.description == "Test task"
        assert task.status == TaskStatus.PENDING
        assert task.created_at == created_at
        assert task.user_id == "user123"

    def test_complete_when_called_then_marks_task_as_completed(self):
        # Arrange
        task = Task(
            id="1",
            description="Test task",
            status=TaskStatus.PENDING,
            created_at=datetime.now(),
            user_id="user123"
        )
        
        # Act
        task.complete()
        
        # Assert
        assert task.status == TaskStatus.COMPLETED

    def test_complete_when_called_then_registers_task_completed_event(self):
        # Arrange
        task = Task(
            id="1",
            description="Test task",
            status=TaskStatus.PENDING,
            created_at=datetime.now(),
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

    def test_collect_events_when_called_then_returns_and_clears_events(self):
        # Arrange
        task = Task(
            id="1",
            description="Test task",
            status=TaskStatus.PENDING,
            created_at=datetime.now(),
            user_id="user123"
        )
        task.complete()
        
        # Act
        events = task.collect_events()
        remaining_events = task.collect_events()
        
        # Assert
        assert len(events) == 1
        assert len(remaining_events) == 0
