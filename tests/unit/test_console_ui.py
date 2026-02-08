"""
Unit tests for the ConsoleUI display_tasks method in the Todo Console Application.
"""
import io
import sys
from contextlib import redirect_stdout
import pytest
from src.ui.console_ui import ConsoleUI
from src.models.task import Task
from datetime import datetime


class TestConsoleUIDisplayTasks:
    """Test class for the ConsoleUI display_tasks method."""
    
    def test_display_empty_tasks_list(self):
        """Test displaying an empty list of tasks."""
        ui = ConsoleUI()
        tasks = []
        
        # Capture the output
        captured_output = io.StringIO()
        with redirect_stdout(captured_output):
            ui.display_tasks(tasks)
        
        output = captured_output.getvalue()
        
        # Verify the output contains the expected message for no tasks
        assert "No tasks found." in output
    
    def test_display_single_task(self):
        """Test displaying a single task."""
        ui = ConsoleUI()
        
        # Create a single task
        task = Task(
            id=1,
            title="Test Task",
            description="This is a test task",
            created_at=datetime.now(),
            completed=False,
            completed_at=None
        )
        tasks = [task]
        
        # Capture the output
        captured_output = io.StringIO()
        with redirect_stdout(captured_output):
            ui.display_tasks(tasks)
        
        output = captured_output.getvalue()
        
        # Verify the output contains the task details
        assert "ID: 1" in output
        assert "Test Task" in output
        assert "This is a test task" in output
        assert "Incomplete" in output
    
    def test_display_single_completed_task(self):
        """Test displaying a single completed task."""
        ui = ConsoleUI()
        
        # Create a completed task
        now = datetime.now()
        task = Task(
            id=2,
            title="Completed Task",
            description="This task is completed",
            created_at=now,
            completed=True,
            completed_at=now
        )
        tasks = [task]
        
        # Capture the output
        captured_output = io.StringIO()
        with redirect_stdout(captured_output):
            ui.display_tasks(tasks)
        
        output = captured_output.getvalue()
        
        # Verify the output contains the task details and completion status
        assert "ID: 2" in output
        assert "Completed Task" in output
        assert "This task is completed" in output
        assert "Complete" in output
        assert "✓" in output  # Status indicator
    
    def test_display_multiple_tasks(self):
        """Test displaying multiple tasks."""
        ui = ConsoleUI()
        
        # Create multiple tasks
        now = datetime.now()
        task1 = Task(
            id=1,
            title="Task 1",
            description="First task",
            created_at=now,
            completed=False,
            completed_at=None
        )
        task2 = Task(
            id=2,
            title="Task 2",
            description="Second task",
            created_at=now,
            completed=True,
            completed_at=now
        )
        tasks = [task1, task2]
        
        # Capture the output
        captured_output = io.StringIO()
        with redirect_stdout(captured_output):
            ui.display_tasks(tasks)
        
        output = captured_output.getvalue()
        
        # Verify both tasks are displayed
        assert "ID: 1" in output
        assert "Task 1" in output
        assert "ID: 2" in output
        assert "Task 2" in output
        
        # Verify different completion statuses are shown
        assert "Incomplete" in output
        assert "Complete" in output
    
    def test_display_task_formatting(self):
        """Test that tasks are displayed with proper formatting."""
        ui = ConsoleUI()
        
        # Create a task
        now = datetime.now()
        task = Task(
            id=100,
            title="Formatted Task",
            description="Task with specific formatting needs",
            created_at=now,
            completed=False,
            completed_at=None
        )
        tasks = [task]
        
        # Capture the output
        captured_output = io.StringIO()
        with redirect_stdout(captured_output):
            ui.display_tasks(tasks)
        
        output = captured_output.getvalue()
        
        # Verify the formatting elements are present
        assert "--- Task List ---" in output  # Header
        assert "-" * 50 in output  # Separator line
        assert "ID: 100" in output
        assert "Formatted Task" in output
        assert "Status" in output  # Status field
        assert "Created" in output  # Created date field