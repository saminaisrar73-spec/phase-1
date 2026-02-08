# Todo Console Application

A simple console-based task management application that allows users to perform all 5 basic operations: Add, Delete, Update, View, and Mark Complete/Incomplete.

## Features

- Add tasks with titles and descriptions
- View all tasks with clear status indicators (✓ complete / ✗ incomplete)
- Update task details
- Delete tasks
- Mark tasks as complete/incomplete
- Console-based menu system

## Requirements

- Python 3.13 or higher

## Installation

1. Clone or download the project files
2. Ensure Python 3.13+ is installed on your system
3. Navigate to the project directory

## Usage

To run the application:

```bash
cd src
python main.py
```

The application will present a menu with the following options:
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit

Follow the on-screen prompts to interact with the application.

## Architecture

The application follows clean architecture principles:

- **Models** (`src/models/task.py`): Data representation and validation
- **Services** (`src/services/task_service.py`): Business logic and in-memory storage
- **UI** (`src/ui/console_ui.py`): Menu system and user interaction
- **Main** (`src/main.py`): Application entry point and control flow

## Technical Details

- In-memory storage only (data is lost on application exit)
- Task validation (title: max 100 chars, description: max 500 chars)
- Performance optimized for under 100ms operations
- All inputs validated to prevent crashes
- Comprehensive error handling

## Development

To run tests:

```bash
python -m pytest tests/
```

## License

This is an open-source project built for educational purposes.