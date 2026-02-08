"""
Unit tests for the Task model in the Todo Console Application.
"""
import pytest
from datetime import datetime
from src.models.task import Task
from src.config import MAX_TITLE_LENGTH, MAX_DESCRIPTION_LENGTH


class TestTask:
    """Test class for the Task model."""
    
    def test_task_creation_with_valid_data(self):
        """Test creating a task with valid data."""
        task_id = 1
        title = "Test Task"
        description = "This is a test task"
        created_at = datetime.now()
        
        task = Task(
            id=task_id,
            title=title,
            description=description,
            created_at=created_at,
            completed=False,
            completed_at=None
        )
        
        assert task.id == task_id
        assert task.title == title
        assert task.description == description
        assert task.created_at == created_at
        assert task.completed is False
        assert task.completed_at is None
    
    def test_task_creation_with_minimal_data(self):
        """Test creating a task with minimal required data."""
        task_id = 1
        title = "Minimal Task"
        
        task = Task(
            id=task_id,
            title=title
        )
        
        assert task.id == task_id
        assert task.title == title
        assert task.description == ""
        assert task.created_at is not None
        assert task.completed is False
        assert task.completed_at is None
    
    def test_task_creation_sets_created_at_automatically(self):
        """Test that Task automatically sets created_at if not provided."""
        task = Task(id=1, title="Auto timestamp task")
        assert task.created_at is not None
        assert isinstance(task.created_at, datetime)
    
    def test_task_title_validation_min_length(self):
        """Test that empty title raises ValueError."""
        with pytest.raises(ValueError, match="Title must be between 1 and"):
            Task(id=1, title="", description="Valid description")
    
    def test_task_title_validation_max_length(self):
        """Test that title longer than max length raises ValueError."""
        long_title = "a" * (MAX_TITLE_LENGTH + 1)
        with pytest.raises(ValueError, match=f"Title must be between 1 and {MAX_TITLE_LENGTH}"):
            Task(id=1, title=long_title, description="Valid description")
    
    def test_task_description_validation(self):
        """Test that description longer than max length raises ValueError."""
        long_description = "a" * (MAX_DESCRIPTION_LENGTH + 1)
        with pytest.raises(ValueError, match=f"Description must not exceed {MAX_DESCRIPTION_LENGTH}"):
            Task(id=1, title="Valid title", description=long_description)
    
    def test_task_mark_complete_sets_timestamp(self):
        """Test that marking a task complete sets the completion timestamp."""
        task = Task(id=1, title="Test task")
        assert task.completed is False
        assert task.completed_at is None
        
        task.mark_complete()
        assert task.completed is True
        assert task.completed_at is not None
        assert isinstance(task.completed_at, datetime)
    
    def test_task_mark_incomplete_clears_timestamp(self):
        """Test that marking a task incomplete clears the completion timestamp."""
        task = Task(id=1, title="Test task")
        task.mark_complete()  # First, mark as complete
        assert task.completed is True
        assert task.completed_at is not None
        
        task.mark_incomplete()
        assert task.completed is False
        assert task.completed_at is None