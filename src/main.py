"""
Main entry point for the Todo Console Application.

This module contains the main function that starts the application and manages the main loop.
"""
import logging
from services.task_service import TaskService
from ui.console_ui import ConsoleUI
from config import MENU_OPTIONS
from logging_config import logger


def main():
    """
    Main function that starts the application and manages the main loop.
    """
    print("Welcome to the Todo Console Application!")
    logger.info("Application started")

    # Initialize service and UI
    task_service = TaskService()
    console_ui = ConsoleUI()

    # Main application loop
    while True:
        try:
            # Display the menu and get user choice
            choice = console_ui.display_menu()

            if choice == 1:  # Add Task
                try:
                    title, description = console_ui.get_task_details()

                    # Add the task using the service
                    task_id = task_service.add_task(title, description)

                    print(f"Task added successfully with ID: {task_id}")
                    logger.info(f"Task added with ID: {task_id}")
                except ValueError as e:
                    error_msg = f"Error adding task: {e}"
                    print(error_msg)
                    logger.error(error_msg)
                except Exception as e:
                    error_msg = f"Unexpected error adding task: {e}"
                    print(error_msg)
                    logger.exception(error_msg)

            elif choice == 2:  # View All Tasks
                try:
                    tasks = task_service.list_tasks()
                    console_ui.display_tasks(tasks)
                    logger.info(f"Displayed {len(tasks)} tasks")
                except Exception as e:
                    error_msg = f"Error displaying tasks: {e}"
                    print(error_msg)
                    logger.exception(error_msg)

            elif choice == 3:  # Update Task
                try:
                    # Get the task ID to update
                    task_id = console_ui.get_task_id("Enter ID of task to update: ")
                    if task_id == -1:  # User interrupted
                        continue

                    # Check if task exists
                    task = task_service.get_task(task_id)
                    if not task:
                        error_msg = f"Task with ID {task_id} not found."
                        print(error_msg)
                        logger.warning(error_msg)
                        continue

                    # Get new details
                    print(f"Current title: {task.title}")
                    new_title_input = input("Enter new title (leave blank to keep current): ").strip()
                    new_title = new_title_input if new_title_input else task.title

                    print(f"Current description: {task.description}")
                    new_description_input = input("Enter new description (leave blank to keep current): ").strip()
                    new_description = new_description_input if new_description_input else task.description

                    # Update the task
                    success = task_service.update_task(task_id, new_title, new_description)

                    if success:
                        print("Task updated successfully!")
                        logger.info(f"Task {task_id} updated successfully")
                    else:
                        error_msg = "Failed to update task. Please check your input."
                        print(error_msg)
                        logger.warning(error_msg)
                except ValueError as e:
                    error_msg = f"Error updating task: {e}"
                    print(error_msg)
                    logger.error(error_msg)
                except Exception as e:
                    error_msg = f"Unexpected error updating task: {e}"
                    print(error_msg)
                    logger.exception(error_msg)

            elif choice == 4:  # Delete Task
                try:
                    # Get the task ID to delete
                    task_id = console_ui.get_task_id("Enter ID of task to delete: ")
                    if task_id == -1:  # User interrupted
                        continue

                    # Confirm deletion
                    confirm = input(f"Are you sure you want to delete task {task_id}? (y/N): ").lower()
                    if confirm in ['y', 'yes']:
                        success = task_service.delete_task(task_id)

                        if success:
                            print("Task deleted successfully!")
                            logger.info(f"Task {task_id} deleted successfully")
                        else:
                            error_msg = f"Task with ID {task_id} not found."
                            print(error_msg)
                            logger.warning(error_msg)
                    else:
                        print("Deletion cancelled.")
                        logger.info(f"Deletion of task {task_id} cancelled")
                except ValueError as e:
                    error_msg = f"Error deleting task: {e}"
                    print(error_msg)
                    logger.error(error_msg)
                except Exception as e:
                    error_msg = f"Unexpected error deleting task: {e}"
                    print(error_msg)
                    logger.exception(error_msg)

            elif choice == 5:  # Mark Task Complete/Incomplete
                try:
                    # Get the task ID to toggle
                    task_id = console_ui.get_task_id("Enter ID of task to toggle: ")
                    if task_id == -1:  # User interrupted
                        continue

                    # Check if task exists
                    task = task_service.get_task(task_id)
                    if not task:
                        error_msg = f"Task with ID {task_id} not found."
                        print(error_msg)
                        logger.warning(error_msg)
                        continue

                    # Toggle completion status
                    if task.completed:
                        success = task_service.mark_incomplete(task_id)
                        if success:
                            print("Task marked as incomplete!")
                            logger.info(f"Task {task_id} marked as incomplete")
                    else:
                        success = task_service.mark_complete(task_id)
                        if success:
                            print("Task marked as complete!")
                            logger.info(f"Task {task_id} marked as complete")

                    if not success:
                        error_msg = "Failed to update task status."
                        print(error_msg)
                        logger.warning(error_msg)
                except ValueError as e:
                    error_msg = f"Error updating task status: {e}"
                    print(error_msg)
                    logger.error(error_msg)
                except Exception as e:
                    error_msg = f"Unexpected error updating task status: {e}"
                    print(error_msg)
                    logger.exception(error_msg)

            elif choice == 6:  # Exit
                print("Thank you for using the Todo Console Application!")
                logger.info("Application exited")
                break

            else:
                error_msg = "Invalid choice. Please select an option from the menu."
                print(error_msg)
                logger.warning(error_msg)
        except KeyboardInterrupt:
            print("\nApplication interrupted. Exiting...")
            logger.info("Application interrupted by user")
            break
        except Exception as e:
            error_msg = f"Unexpected error in main loop: {e}"
            print(error_msg)
            logger.exception(error_msg)


if __name__ == "__main__":
    main()