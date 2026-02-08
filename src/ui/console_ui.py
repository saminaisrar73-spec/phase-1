"""
Console UI for the Todo Console Application.

This module contains the ConsoleUI class that handles the command-line interface.
"""
from typing import Tuple, List
from models.task import Task
from config import MENU_OPTIONS, STATUS_COMPLETE, STATUS_INCOMPLETE


class ConsoleUI:
    """
    User interface class that handles all console interactions with the user.
    """
    
    def display_menu(self) -> int:
        """
        Shows the main menu and gets user selection.
        
        Returns:
            User selection as integer
        """
        print("\n=== Todo Application ===")
        for key, value in MENU_OPTIONS.items():
            print(f"{key}. {value}")
        
        while True:
            try:
                choice = int(input("\nEnter your choice: "))
                if choice in MENU_OPTIONS:
                    return choice
                else:
                    print(f"Invalid choice. Please enter a number between 1 and {len(MENU_OPTIONS)}")
            except ValueError:
                print("Invalid input. Please enter a number.")
            except KeyboardInterrupt:
                print("\nApplication interrupted. Exiting...")
                return 6  # Return exit option

    def get_task_details(self) -> Tuple[str, str]:
        """
        Prompts user for task title and description.
        
        Returns:
            Tuple of (title, description)
        """
        title = input("Enter task title: ").strip()
        
        # Ask for description (optional)
        description_input = input("Enter task description (optional): ").strip()
        description = description_input if description_input else ""
        
        return title, description

    def display_tasks(self, tasks: List[Task]):
        """
        Shows all tasks in a formatted way.
        
        Args:
            tasks: List of Task objects to display
        """
        if not tasks:
            print("\nNo tasks found.")
            return

        print("\n--- Task List ---")
        for task in tasks:
            status = STATUS_COMPLETE if task.completed else STATUS_INCOMPLETE
            status_text = "Complete" if task.completed else "Incomplete"
            print(f"ID: {task.id} | [{status}] {task.title}")
            print(f"   Description: {task.description}")
            print(f"   Status: {status_text}")
            print(f"   Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            if task.completed and task.completed_at:
                print(f"   Completed: {task.completed_at.strftime('%Y-%m-%d %H:%M:%S')}")
            print("-" * 50)

    def get_task_id(self, prompt: str = "Enter task ID: ") -> int:
        """
        Prompts user for a task ID.
        
        Args:
            prompt: Custom prompt message (default: "Enter task ID: ")
            
        Returns:
            User-entered task ID as integer
        """
        while True:
            try:
                task_id = int(input(prompt))
                if task_id > 0:
                    return task_id
                else:
                    print("Task ID must be a positive integer.")
            except ValueError:
                print("Invalid input. Please enter a valid task ID (number).")
            except KeyboardInterrupt:
                print("\nOperation interrupted.")
                return -1  # Return -1 to indicate interruption