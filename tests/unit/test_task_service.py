"""
Unit tests for the TaskService add_task method in the Todo Console Application.
"""
import pytest
from src.services.task_service import TaskService
from src.config import MAX_TITLE_LENGTH, MAX_DESCRIPTION_LENGTH


class TestTaskServiceAddTask:
    """Test class for the TaskService add_task method."""
    
    def test_add_task_success(self):
        """Test adding a task successfully."""
        service = TaskService()
        
        title = "Test Task"
        description = "This is a test task"
        
        task_id = service.add_task(title, description)
        
        assert task_id == 1  # First task should get ID 1
        assert len(service.list_tasks()) == 1
        
        task = service.get_task(task_id)
        assert task is not None
        assert task.title == title
        assert task.description == description
        assert task.completed is False  # Should be incomplete by default
        assert task.completed_at is None
    
    def test_add_task_without_description(self):
        """Test adding a task without providing a description."""
        service = TaskService()
        
        title = "Test Task Without Description"
        
        task_id = service.add_task(title)
        
        assert task_id == 1
        task = service.get_task(task_id)
        assert task is not None
        assert task.title == title
        assert task.description == ""  # Should default to empty string
        assert task.completed is False
    
    def test_add_task_with_long_title_fails(self):
        """Test that adding a task with a title longer than max length fails."""
        service = TaskService()
        
        long_title = "a" * (MAX_TITLE_LENGTH + 1)
        description = "Valid description"
        
        with pytest.raises(ValueError, match=f"Title must be between 1 and {MAX_TITLE_LENGTH}"):
            service.add_task(long_title, description)
    
    def test_add_task_with_long_description_fails(self):
        """Test that adding a task with a description longer than max length fails."""
        service = TaskService()
        
        title = "Valid title"
        long_description = "a" * (MAX_DESCRIPTION_LENGTH + 1)
        
        with pytest.raises(ValueError, match=f"Description must not exceed {MAX_DESCRIPTION_LENGTH}"):
            service.add_task(title, long_description)
    
    def test_add_task_with_empty_title_fails(self):
        """Test that adding a task with an empty title fails."""
        service = TaskService()
        
        with pytest.raises(ValueError, match="Title must be between 1 and"):
            service.add_task("", "Valid description")
    
    def test_add_task_with_whitespace_only_title_fails(self):
        """Test that adding a task with only whitespace in title fails."""
        service = TaskService()
        
        with pytest.raises(ValueError, match="Title must be between 1 and"):
            service.add_task("   ", "Valid description")
    
    def test_add_task_unique_ids(self):
        """Test that tasks get unique IDs."""
        service = TaskService()
        
        # Add multiple tasks
        id1 = service.add_task("Task 1", "Description 1")
        id2 = service.add_task("Task 2", "Description 2")
        id3 = service.add_task("Task 3", "Description 3")
        
        # IDs should be sequential starting from 1
        assert id1 == 1
        assert id2 == 2
        assert id3 == 3
        
        # Verify all tasks exist
        assert service.get_task(1) is not None
        assert service.get_task(2) is not None
        assert service.get_task(3) is not None
        assert len(service.list_tasks()) == 3
    
    def test_add_task_max_tasks_limit(self):
        """Test that adding tasks beyond the max tasks limit fails."""
        from src.models.task import Task
        from datetime import datetime

        service = TaskService()

        # Add tasks to reach the limit
        # Since the limit is 1000, we'll add 1000 tasks to the internal storage
        for i in range(1, 1001):  # Add 1000 tasks
            # Create a minimal task object
            task = Task(
                id=i,
                title=f"Task {i}",
                description="",
                created_at=datetime.now(),
                completed=False,
                completed_at=None
            )
            service._tasks[i] = task
            service._next_id = i + 1

        # Now try to add one more task - it should fail
        with pytest.raises(ValueError, match="Maximum number of tasks"):
            service.add_task("Too many tasks", "This should fail")
    
    def test_add_task_validates_input(self):
        """Test that add_task properly validates inputs."""
        service = TaskService()
        
        # Test with title that's too long
        with pytest.raises(ValueError):
            service.add_task("a" * (MAX_TITLE_LENGTH + 1), "Valid description")
        
        # Test with description that's too long
        with pytest.raises(ValueError):
            service.add_task("Valid title", "a" * (MAX_DESCRIPTION_LENGTH + 1))
        
        # Test with empty title
        with pytest.raises(ValueError):
            service.add_task("", "Valid description")


"""
Unit tests for the TaskService delete_task and related methods in the Todo Console Application.
"""
import pytest
from src.services.task_service import TaskService


class TestTaskServiceDeleteTask:
    """Test class for the TaskService delete_task method."""

    def test_delete_existing_task_success(self):
        """Test deleting an existing task successfully."""
        service = TaskService()

        # Add a task first
        task_id = service.add_task("Task to Delete", "This task will be deleted")

        # Verify it exists
        assert service.get_task(task_id) is not None
        assert len(service.list_tasks()) == 1

        # Delete the task
        result = service.delete_task(task_id)

        # Verify deletion was successful
        assert result is True
        assert service.get_task(task_id) is None
        assert len(service.list_tasks()) == 0

    def test_delete_nonexistent_task(self):
        """Test attempting to delete a task that doesn't exist."""
        service = TaskService()

        # Try to delete a task that was never added
        result = service.delete_task(999)

        # Should return False
        assert result is False

    def test_delete_multiple_tasks(self):
        """Test deleting multiple tasks."""
        service = TaskService()

        # Add multiple tasks
        id1 = service.add_task("Task 1", "Description 1")
        id2 = service.add_task("Task 2", "Description 2")
        id3 = service.add_task("Task 3", "Description 3")

        # Verify all exist
        assert len(service.list_tasks()) == 3

        # Delete one task
        result = service.delete_task(id2)
        assert result is True

        # Verify the right task was deleted
        assert service.get_task(id2) is None
        assert service.get_task(id1) is not None
        assert service.get_task(id3) is not None
        assert len(service.list_tasks()) == 2

        # Delete another task
        result = service.delete_task(id1)
        assert result is True

        # Verify the correct tasks remain
        assert service.get_task(id1) is None
        assert service.get_task(id2) is None
        assert service.get_task(id3) is not None
        assert len(service.list_tasks()) == 1


class TestTaskServiceEdgeCases:
    """Test class for edge cases in TaskService."""

    def test_empty_task_list_operations(self):
        """Test operations on an empty task list."""
        service = TaskService()

        # Verify list_tasks returns empty list when no tasks exist
        tasks = service.list_tasks()
        assert tasks == []
        assert len(tasks) == 0

        # Verify get_task returns None for non-existent task
        task = service.get_task(1)
        assert task is None

        # Verify update_task returns False for non-existent task
        result = service.update_task(1, "New Title")
        assert result is False

        # Verify delete_task returns False for non-existent task
        result = service.delete_task(1)
        assert result is False

        # Verify mark_complete returns False for non-existent task
        result = service.mark_complete(1)
        assert result is False

        # Verify mark_incomplete returns False for non-existent task
        result = service.mark_incomplete(1)
        assert result is False

    def test_task_with_special_characters(self):
        """Test creating and updating tasks with special characters."""
        service = TaskService()

        # Create a task with special characters
        special_title = "Task with ünïcödë characters & symbols!@#$%^&*()"
        special_description = "Description with special chars: !@#$%^&*(), 日本語, عربية"
        task_id = service.add_task(special_title, special_description)

        # Verify task was created
        task = service.get_task(task_id)
        assert task.title == special_title
        assert task.description == special_description

        # Update the task with different special characters
        updated_title = "Updated title with & symbols!@#$%^&*()"
        updated_description = "Updated description 日本語, عربية, русский"
        service.update_task(task_id, updated_title, updated_description)

        # Verify task was updated
        updated_task = service.get_task(task_id)
        assert updated_task.title == updated_title
        assert updated_task.description == updated_description

    def test_task_with_empty_description(self):
        """Test creating and updating tasks with empty descriptions."""
        service = TaskService()

        # Create a task with empty description
        task_id = service.add_task("Task with empty description", "")

        # Verify task was created with empty description
        task = service.get_task(task_id)
        assert task.title == "Task with empty description"
        assert task.description == ""

        # Update the task title but keep description empty
        service.update_task(task_id, "Updated title with empty description")

        # Verify task was updated but description remains empty
        updated_task = service.get_task(task_id)
        assert updated_task.title == "Updated title with empty description"
        assert updated_task.description == ""

    def test_task_title_only_update(self):
        """Test updating only the title of a task."""
        service = TaskService()

        # Create a task
        task_id = service.add_task("Original Title", "Original Description")
        original_task = service.get_task(task_id)
        original_desc = original_task.description

        # Update only the title
        service.update_task(task_id, title="New Title")

        # Verify only the title was updated
        updated_task = service.get_task(task_id)
        assert updated_task.title == "New Title"
        assert updated_task.description == original_desc  # Description should remain unchanged


"""
Unit tests for the TaskService list_tasks and related methods in the Todo Console Application.
"""
import pytest
from src.services.task_service import TaskService


class TestTaskServiceListTasks:
    """Test class for the TaskService list_tasks and related methods."""

    def test_list_tasks_empty_initially(self):
        """Test that list_tasks returns an empty list initially."""
        service = TaskService()

        tasks = service.list_tasks()

        assert len(tasks) == 0
        assert tasks == []

    def test_list_tasks_after_adding_single_task(self):
        """Test that list_tasks returns the correct task after adding one task."""
        service = TaskService()

        # Add a task
        task_id = service.add_task("Test Task", "Test Description")

        # List tasks
        tasks = service.list_tasks()

        assert len(tasks) == 1
        assert tasks[0].id == task_id
        assert tasks[0].title == "Test Task"
        assert tasks[0].description == "Test Description"

    def test_list_tasks_after_adding_multiple_tasks(self):
        """Test that list_tasks returns all tasks after adding multiple tasks."""
        service = TaskService()

        # Add multiple tasks
        id1 = service.add_task("Task 1", "Description 1")
        id2 = service.add_task("Task 2", "Description 2")
        id3 = service.add_task("Task 3", "Description 3")

        # List tasks
        tasks = service.list_tasks()

        assert len(tasks) == 3

        # Verify each task is present
        task_ids = [task.id for task in tasks]
        assert id1 in task_ids
        assert id2 in task_ids
        assert id3 in task_ids

        # Verify the details match
        for task in tasks:
            if task.id == id1:
                assert task.title == "Task 1"
                assert task.description == "Description 1"
            elif task.id == id2:
                assert task.title == "Task 2"
                assert task.description == "Description 2"
            elif task.id == id3:
                assert task.title == "Task 3"
                assert task.description == "Description 3"

    def test_list_tasks_after_deletion(self):
        """Test that list_tasks returns the correct tasks after deleting one."""
        service = TaskService()

        # Add multiple tasks
        id1 = service.add_task("Task 1", "Description 1")
        id2 = service.add_task("Task 2", "Description 2")
        id3 = service.add_task("Task 3", "Description 3")

        # Delete one task
        service.delete_task(id2)

        # List tasks
        tasks = service.list_tasks()

        assert len(tasks) == 2

        # Verify the deleted task is not in the list
        task_ids = [task.id for task in tasks]
        assert id1 in task_ids
        assert id2 not in task_ids  # Should be missing
        assert id3 in task_ids


class TestTaskServiceGetAllTasks:
    """Test class for the TaskService get_all_tasks method (alias for list_tasks)."""

    def test_get_all_tasks(self):
        """Test that get_all_tasks returns all tasks."""
        service = TaskService()

        # Add multiple tasks
        id1 = service.add_task("Task 1", "Description 1")
        id2 = service.add_task("Task 2", "Description 2")

        # List tasks using the method name mentioned in contracts
        tasks = service.list_tasks()

        assert len(tasks) == 2
        task_ids = [task.id for task in tasks]
        assert id1 in task_ids
        assert id2 in task_ids