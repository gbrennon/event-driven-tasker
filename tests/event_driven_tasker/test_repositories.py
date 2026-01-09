import pytest
from datetime import datetime
from event_driven_tasker.task import Task
from event_driven_tasker.task_status import TaskStatus
from event_driven_tasker.repositories.json_task_repository import JsonTaskRepository


class TestJsonTaskRepository:
    @pytest.fixture
    def repository(self):
        # Use a temporary file for testing
        repo = JsonTaskRepository()
        yield repo
        
        # Clean up after test
        import os
        if os.path.exists(repo.TASKS_FILE):
            os.remove(repo.TASKS_FILE)
    
    def test_save_and_list_tasks(self, repository):
        # Create and save tasks
        task1 = Task(
            id="1",
            description="Task 1",
            status=TaskStatus.PENDING,
            created_at=datetime(2023, 1, 1, 12, 0, 0),
            user_id="user1"
        )
        
        task2 = Task(
            id="2",
            description="Task 2",
            status=TaskStatus.IN_PROGRESS,
            created_at=datetime(2023, 1, 1, 12, 0, 0),
            user_id="user2"
        )
        
        repository.save(task1)
        repository.save(task2)
        
        # List tasks
        tasks = repository.list()
        
        # Verify results
        assert len(tasks) == 2
        
        # Check first task
        assert tasks[0].id == "1"
        assert tasks[0].description == "Task 1"
        assert tasks[0].status == TaskStatus.PENDING
        assert tasks[0].created_at == datetime(2023, 1, 1, 12, 0, 0)
        assert tasks[0].user_id == "user1"
        
        # Check second task
        assert tasks[1].id == "2"
        assert tasks[1].description == "Task 2"
        assert tasks[1].status == TaskStatus.IN_PROGRESS
        assert tasks[1].created_at == datetime(2023, 1, 1, 12, 0, 0)
        assert tasks[1].user_id == "user2"
    
    def test_delete_task(self, repository):
        # Create and save tasks
        task1 = Task(
            id="1",
            description="Task 1",
            status=TaskStatus.PENDING,
            created_at=datetime(2023, 1, 1, 12, 0, 0),
            user_id="user1"
        )
        
        task2 = Task(
            id="2",
            description="Task 2",
            status=TaskStatus.IN_PROGRESS,
            created_at=datetime(2023, 1, 1, 12, 0, 0),
            user_id="user2"
        )
        
        repository.save(task1)
        repository.save(task2)
        
        # Delete first task
        repository.delete("1")
        
        # List remaining tasks
        tasks = repository.list()
        
        # Verify only one task remains
        assert len(tasks) == 1
        assert tasks[0].id == "2"
