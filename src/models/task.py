"""
Task model for the Todo Console Application.

This module contains the Task dataclass that represents a single task in the application.
"""
from dataclasses import dataclass
from datetime import datetime
from typing import Optional
from config import MAX_TITLE_LENGTH, MAX_DESCRIPTION_LENGTH


@dataclass
class Task:
    """
    Represents a single task in the to-do list.
    
    Attributes:
        id: Unique identifier for the task
        title: Task title (max 100 characters)
        description: Task description (max 500 characters, optional)
        created_at: Timestamp of creation
        completed: Status indicator (default: False)
        completed_at: Timestamp of completion (when applicable)
    """
    id: int
    title: str
    description: str = ""
    created_at: datetime = None
    completed: bool = False
    completed_at: Optional[datetime] = None

    def __post_init__(self):
        """Validate task attributes after initialization."""
        if self.created_at is None:
            self.created_at = datetime.now()
        
        # Validate title
        if not self.title.strip() or len(self.title) > MAX_TITLE_LENGTH:
            raise ValueError(f"Title must be between 1 and {MAX_TITLE_LENGTH} characters")
        
        # Validate description
        if len(self.description) > MAX_DESCRIPTION_LENGTH:
            raise ValueError(f"Description must not exceed {MAX_DESCRIPTION_LENGTH} characters")
        
        # Set completion timestamp if task is marked as completed
        if self.completed and self.completed_at is None:
            self.completed_at = datetime.now()
        elif not self.completed:
            self.completed_at = None

    def mark_complete(self):
        """Mark the task as complete and set the completion timestamp."""
        self.completed = True
        self.completed_at = datetime.now()

    def mark_incomplete(self):
        """Mark the task as incomplete and clear the completion timestamp."""
        self.completed = False
        self.completed_at = None