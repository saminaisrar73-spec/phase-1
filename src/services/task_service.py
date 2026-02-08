"""
Task Service for the Todo Console Application.

This module contains the TaskService class that handles all business logic and in-memory storage.
"""
import logging
from typing import List, Optional, Dict
from datetime import datetime
from models.task import Task
from config import MAX_TASKS_IN_MEMORY
from logging_config import logger


class TaskService:
    """
    Service class that handles business logic and in-memory storage for tasks.

    The service provides methods to add, retrieve, update, delete, and mark tasks as complete.
    All tasks are stored in memory using a dictionary with task IDs as keys.
    """

    def __init__(self):
        """Initialize the TaskService with an empty task collection."""
        self._tasks: Dict[int, Task] = {}
        self._next_id = 1  # Counter for generating unique IDs
        logger.info("TaskService initialized")

    def add_task(self, title: str, description: str = "") -> int:
        """
        Creates a new task and adds it to the collection.

        Args:
            title: The task title (max 100 characters)
            description: The task description (max 500 characters, optional)

        Returns:
            The unique ID of the newly created task

        Raises:
            ValueError: If validation fails
        """
        try:
            if len(self._tasks) >= MAX_TASKS_IN_MEMORY:
                raise ValueError(f"Maximum number of tasks ({MAX_TASKS_IN_MEMORY}) reached")

            # Validate inputs according to requirements
            if not title.strip() or len(title) > 100:
                raise ValueError("Title must be between 1 and 100 characters")

            if len(description) > 500:
                raise ValueError("Description must not exceed 500 characters")

            # Generate unique ID
            task_id = self._next_id
            self._next_id += 1

            # Create task with unique ID, timestamps, and default status
            task = Task(
                id=task_id,
                title=title,
                description=description,
                created_at=datetime.now(),
                completed=False,  # Default to incomplete
                completed_at=None
            )

            # Add task to collection
            self._tasks[task_id] = task

            logger.info(f"Task added with ID: {task_id}, Title: {title}")
            return task_id
        except ValueError as e:
            logger.error(f"Error adding task: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error adding task: {e}")
            raise

    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieves a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Task object if found, None otherwise
        """
        try:
            task = self._tasks.get(task_id)
            if task:
                logger.info(f"Retrieved task with ID: {task_id}")
            else:
                logger.warning(f"Attempted to retrieve non-existent task with ID: {task_id}")
            return task
        except Exception as e:
            logger.error(f"Unexpected error retrieving task {task_id}: {e}")
            return None

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """
        Updates an existing task's title and/or description.

        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            True on success, False on failure
        """
        try:
            if task_id not in self._tasks:
                logger.warning(f"Attempted to update non-existent task with ID: {task_id}")
                return False  # Task doesn't exist

            task = self._tasks[task_id]

            # Store original values for logging
            original_title = task.title
            original_description = task.description

            # Update title if provided
            if title is not None:
                if not title.strip() or len(title) > 100:
                    logger.warning(f"Invalid title for task {task_id}: {title}")
                    return False  # Invalid title
                task.title = title

            # Update description if provided
            if description is not None:
                if len(description) > 500:
                    logger.warning(f"Invalid description for task {task_id}: {description}")
                    return False  # Invalid description
                task.description = description

            logger.info(f"Task {task_id} updated - Title: '{original_title}' -> '{task.title}', "
                       f"Description: '{original_description}' -> '{task.description}'")
            return True
        except Exception as e:
            logger.error(f"Unexpected error updating task {task_id}: {e}")
            return False

    def delete_task(self, task_id: int) -> bool:
        """
        Removes a task from the collection.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True on success, False on failure
        """
        try:
            if task_id not in self._tasks:
                logger.warning(f"Attempted to delete non-existent task with ID: {task_id}")
                return False  # Task doesn't exist

            task = self._tasks[task_id]
            del self._tasks[task_id]
            logger.info(f"Task deleted with ID: {task_id}, Title: {task.title}")
            return True
        except Exception as e:
            logger.error(f"Unexpected error deleting task {task_id}: {e}")
            return False

    def list_tasks(self) -> List[Task]:
        """
        Returns all tasks in the collection.

        Returns:
            List of all Task objects
        """
        try:
            task_count = len(self._tasks)
            logger.info(f"Returning list of {task_count} tasks")
            return list(self._tasks.values())
        except Exception as e:
            logger.error(f"Unexpected error listing tasks: {e}")
            return []

    def mark_complete(self, task_id: int) -> bool:
        """
        Marks a task as complete.

        Args:
            task_id: The ID of the task to mark complete

        Returns:
            True on success, False on failure
        """
        try:
            if task_id not in self._tasks:
                logger.warning(f"Attempted to mark non-existent task as complete with ID: {task_id}")
                return False  # Task doesn't exist

            task = self._tasks[task_id]
            original_status = task.completed
            self._tasks[task_id].mark_complete()

            if not original_status:
                logger.info(f"Task {task_id} marked as complete: '{task.title}'")
            else:
                logger.info(f"Task {task_id} was already complete: '{task.title}'")
            return True
        except Exception as e:
            logger.error(f"Unexpected error marking task {task_id} as complete: {e}")
            return False

    def mark_incomplete(self, task_id: int) -> bool:
        """
        Marks a task as incomplete.

        Args:
            task_id: The ID of the task to mark incomplete

        Returns:
            True on success, False on failure
        """
        try:
            if task_id not in self._tasks:
                logger.warning(f"Attempted to mark non-existent task as incomplete with ID: {task_id}")
                return False  # Task doesn't exist

            task = self._tasks[task_id]
            original_status = task.completed
            self._tasks[task_id].mark_incomplete()

            if original_status:
                logger.info(f"Task {task_id} marked as incomplete: '{task.title}'")
            else:
                logger.info(f"Task {task_id} was already incomplete: '{task.title}'")
            return True
        except Exception as e:
            logger.error(f"Unexpected error marking task {task_id} as incomplete: {e}")
            return False

    def get_next_id(self) -> int:
        """
        Returns the next available ID (for testing purposes).

        Returns:
            The next ID that will be assigned to a task
        """
        return self._next_id