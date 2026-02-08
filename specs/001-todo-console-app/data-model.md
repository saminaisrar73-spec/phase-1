# Data Model: Todo Console App

## Task Entity

### Fields

- **id**: `int` (unique identifier, auto-generated)
- **title**: `str` (max 100 characters, required)
- **description**: `str` (max 500 characters, optional)
- **created_at**: `datetime` (timestamp of creation, auto-generated)
- **completed**: `bool` (status indicator, default: False)
- **completed_at**: `datetime | None` (timestamp of completion, when applicable)

### Validation Rules

- Title must be between 1 and 100 characters (inclusive)
- Description must be between 0 and 500 characters (inclusive)
- ID must be unique within the application session
- completed field is boolean with False as default value

### State Transitions

- New Task: `completed = False`, `completed_at = None`
- Mark Complete: `completed = True`, `completed_at = current_timestamp`
- Mark Incomplete: `completed = False`, `completed_at = None`

## TaskList Entity

### Fields

- **tasks**: `Dict[int, Task]` (collection of Task objects with unique IDs as keys)

### Operations

- `add_task(task: Task) -> bool`: Adds a task to the collection, returns success status
- `get_task(task_id: int) -> Optional[Task]`: Retrieves a task by ID, returns None if not found
- `update_task(task_id: int, **kwargs) -> bool`: Updates task fields, returns success status
- `delete_task(task_id: int) -> bool`: Removes a task by ID, returns success status
- `list_tasks() -> List[Task]`: Returns all tasks in the collection
- `mark_complete(task_id: int) -> bool`: Marks a task as complete, returns success status
- `mark_incomplete(task_id: int) -> bool`: Marks a task as incomplete, returns success status