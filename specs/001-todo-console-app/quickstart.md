# Quickstart Guide: Todo Console App

## Prerequisites

- Python 3.13 or higher
- UV package manager (optional, for dependency management if any external packages are added in the future)

## Installation

1. Clone or download the project files
2. Ensure Python 3.13+ is installed on your system
3. Navigate to the project directory

## Running the Application

```bash
cd src
python main.py
```

## Using the Application

When you run the application, you'll see a menu like this:

```
=== Todo Application ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit
```

### Adding a Task

1. Select option 1
2. Enter the task title (max 100 characters)
3. Optionally enter a task description (max 500 characters)
4. The task will be added with a unique ID and timestamp

### Viewing Tasks

1. Select option 2
2. All tasks will be displayed with their ID, title, status (✓/✗), and creation date

### Updating a Task

1. Select option 3
2. Enter the task ID to update
3. Enter the new title and/or description
4. The task details will be updated (ID and timestamps remain unchanged)

### Deleting a Task

1. Select option 4
2. Enter the task ID to delete
3. Confirm the deletion
4. The task will be removed from the list

### Marking Complete/Incomplete

1. Select option 5
2. Enter the task ID to toggle
3. The completion status will be updated with appropriate timestamp

### Exiting

1. Select option 6
2. The application will exit (all data will be lost as it's in-memory only)

## Development

To run tests:

```bash
# From the project root
python -m pytest tests/
```

## Architecture Overview

The application follows clean architecture principles:

- **Models** (`src/models/task.py`): Data representation and validation
- **Services** (`src/services/task_service.py`): Business logic and in-memory storage
- **UI** (`src/ui/console_ui.py`): Menu system and user interaction
- **Main** (`src/main.py`): Application entry point and control flow