"""
Integration tests for the end-to-end task flow in the Todo Console Application.
"""
import pytest
from unittest.mock import Mock, patch
from src.services.task_service import TaskService
from src.ui.console_ui import ConsoleUI


class TestEndToEndAddTask:
    """Integration tests for the task adding flow."""
    
    def test_add_task_integration(self):
        """Test the integration of adding a task through UI and service."""
        # Mock the UI's get_task_details method to return test data
        with patch.object(ConsoleUI, 'get_task_details') as mock_get_details:
            mock_get_details.return_value = ("Test Task", "This is a test description")
            
            # Initialize the service and UI
            service = TaskService()
            ui = ConsoleUI()
            
            # Call the same logic as would happen in main.py
            title, description = ui.get_task_details()
            
            # Add the task using the service
            task_id = service.add_task(title, description)
            
            # Verify the task was added
            assert task_id == 1
            tasks = service.list_tasks()
            assert len(tasks) == 1
            
            task = tasks[0]
            assert task.id == 1
            assert task.title == "Test Task"
            assert task.description == "This is a test description"
            assert task.completed is False
    
    def test_add_multiple_tasks_integration(self):
        """Test the integration of adding multiple tasks."""
        # Initialize the service and UI
        service = TaskService()
        
        # Add multiple tasks
        id1 = service.add_task("Task 1", "Description for task 1")
        id2 = service.add_task("Task 2", "Description for task 2")
        id3 = service.add_task("Task 3", "")
        
        # Verify tasks were added with sequential IDs
        assert id1 == 1
        assert id2 == 2
        assert id3 == 3
        
        # Verify all tasks exist
        tasks = service.list_tasks()
        assert len(tasks) == 3
        
        # Verify task details
        task1 = service.get_task(1)
        assert task1.title == "Task 1"
        assert task1.description == "Description for task 1"
        
        task2 = service.get_task(2)
        assert task2.title == "Task 2"
        assert task2.description == "Description for task 2"
        
        task3 = service.get_task(3)
        assert task3.title == "Task 3"
        assert task3.description == ""
    
    def test_add_task_with_special_characters(self):
        """Test adding tasks with special characters."""
        service = TaskService()
        
        special_title = "Task with ünïcödë characters!"
        special_description = "Description with special chars: !@#$%^&*()"
        
        task_id = service.add_task(special_title, special_description)
        
        assert task_id == 1
        task = service.get_task(1)
        assert task.title == special_title
        assert task.description == special_description
    
    def test_add_task_validation_integration(self):
        """Test that validation works end-to-end."""
        service = TaskService()
        
        # Attempt to add a task with an empty title (should fail)
        with pytest.raises(ValueError):
            service.add_task("", "Valid description")
        
        # Attempt to add a task with a title that's too long (should fail)
        long_title = "a" * 101
        with pytest.raises(ValueError):
            service.add_task(long_title, "Valid description")
        
        # Verify no tasks were added due to validation errors
        assert len(service.list_tasks()) == 0


class TestEndToEndViewTask:
    """Integration tests for the task viewing flow."""

    def test_view_empty_task_list(self):
        """Test viewing an empty task list."""
        service = TaskService()
        ui = ConsoleUI()

        tasks = service.list_tasks()
        # Test that displaying empty tasks doesn't cause an error
        ui.display_tasks(tasks)  # This should handle empty list gracefully

        assert len(tasks) == 0

    def test_view_single_task(self):
        """Test viewing a single task."""
        service = TaskService()
        ui = ConsoleUI()

        # Add one task
        service.add_task("Single Task", "This is a single task")

        tasks = service.list_tasks()
        assert len(tasks) == 1

        # Test that displaying single task doesn't cause an error
        ui.display_tasks(tasks)  # This should display the task without error

    def test_view_multiple_tasks(self):
        """Test viewing multiple tasks."""
        service = TaskService()
        ui = ConsoleUI()

        # Add multiple tasks
        service.add_task("Task 1", "First task")
        service.add_task("Task 2", "Second task")

        tasks = service.list_tasks()
        assert len(tasks) == 2

        # Test that displaying multiple tasks doesn't cause an error
        ui.display_tasks(tasks)  # This should display all tasks without error


class TestEndToEndUpdateTask:
    """Integration tests for the task update flow."""

    def test_update_task_integration(self):
        """Test the integration of updating a task."""
        service = TaskService()

        # Add a task first
        original_id = service.add_task("Original Task", "Original description")

        # Verify the original task exists
        original_task = service.get_task(original_id)
        assert original_task.title == "Original Task"
        assert original_task.description == "Original description"

        # Update the task
        success = service.update_task(original_id, "Updated Task Title", "Updated description")

        # Verify update was successful
        assert success is True

        # Verify the task has been updated
        updated_task = service.get_task(original_id)
        assert updated_task.title == "Updated Task Title"
        assert updated_task.description == "Updated description"
        # The ID should remain the same
        assert updated_task.id == original_id

    def test_update_task_partial_changes(self):
        """Test updating only the title or only the description."""
        service = TaskService()

        # Add a task first
        task_id = service.add_task("Original Task", "Original description")

        # Update only the title
        success1 = service.update_task(task_id, title="Updated Title Only")
        assert success1 is True

        # Verify title was updated but description remained
        task = service.get_task(task_id)
        assert task.title == "Updated Title Only"
        assert task.description == "Original description"

        # Update only the description
        success2 = service.update_task(task_id, description="Updated Description Only")
        assert success2 is True

        # Verify description was updated but title remained changed
        task = service.get_task(task_id)
        assert task.title == "Updated Title Only"
        assert task.description == "Updated Description Only"

    def test_update_nonexistent_task(self):
        """Test attempting to update a non-existent task."""
        service = TaskService()

        # Try to update a task that doesn't exist
        result = service.update_task(999, "New Title", "New Description")

        # Result should be False
        assert result is False


class TestEndToEndMarkCompleteTask:
    """Integration tests for the mark task complete/incomplete flow."""

    def test_mark_task_complete_integration(self):
        """Test the integration of marking a task as complete."""
        service = TaskService()

        # Add a task first
        task_id = service.add_task("Task to Complete", "This task will be marked complete")

        # Verify it's initially incomplete
        task = service.get_task(task_id)
        assert task.completed is False
        assert task.completed_at is None

        # Mark the task as complete
        success = service.mark_complete(task_id)

        # Verify the operation was successful
        assert success is True

        # Verify the task is now complete
        updated_task = service.get_task(task_id)
        assert updated_task.completed is True
        assert updated_task.completed_at is not None

    def test_mark_task_incomplete_integration(self):
        """Test the integration of marking a task as incomplete."""
        service = TaskService()

        # Add a task and mark it complete
        task_id = service.add_task("Task to Incomplete", "This task will be marked incomplete")
        service.mark_complete(task_id)

        # Verify it's currently complete
        task = service.get_task(task_id)
        assert task.completed is True
        assert task.completed_at is not None

        # Mark the task as incomplete
        success = service.mark_incomplete(task_id)

        # Verify the operation was successful
        assert success is True

        # Verify the task is now incomplete
        updated_task = service.get_task(task_id)
        assert updated_task.completed is False
        assert updated_task.completed_at is None


class TestEndToEndDeleteTask:
    """Integration tests for the delete task flow."""

    def test_delete_task_integration(self):
        """Test the integration of deleting a task."""
        service = TaskService()

        # Add a task first
        task_id = service.add_task("Task to Delete", "This task will be deleted")

        # Verify it exists
        task = service.get_task(task_id)
        assert task is not None
        assert task.title == "Task to Delete"
        assert len(service.list_tasks()) == 1

        # Delete the task
        success = service.delete_task(task_id)

        # Verify deletion was successful
        assert success is True

        # Verify the task is gone
        assert service.get_task(task_id) is None
        assert len(service.list_tasks()) == 0

    def test_delete_nonexistent_task(self):
        """Test attempting to delete a non-existent task."""
        service = TaskService()

        # Try to delete a task that doesn't exist
        success = service.delete_task(999)

        # Should return False
        assert success is False

        # List of tasks should still be empty
        assert len(service.list_tasks()) == 0

    def test_delete_multiple_tasks(self):
        """Test deleting multiple tasks."""
        service = TaskService()

        # Add multiple tasks
        id1 = service.add_task("Task 1", "First task")
        id2 = service.add_task("Task 2", "Second task")
        id3 = service.add_task("Task 3", "Third task")

        # Verify all exist
        assert len(service.list_tasks()) == 3

        # Delete one task
        success = service.delete_task(id2)
        assert success is True

        # Verify only that task was deleted
        assert service.get_task(id2) is None
        assert service.get_task(id1) is not None
        assert service.get_task(id3) is not None
        assert len(service.list_tasks()) == 2

        # Delete another task
        success = service.delete_task(id1)
        assert success is True

        # Verify only the remaining task exists
        assert service.get_task(id1) is None
        assert service.get_task(id2) is None
        assert service.get_task(id3) is not None
        assert len(service.list_tasks()) == 1