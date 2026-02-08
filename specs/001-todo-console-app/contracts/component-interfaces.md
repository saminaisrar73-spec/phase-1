# Component Interface Contracts

## Task Service Interface

### Methods

#### `add_task(title: str, description: str) -> int`
- **Purpose**: Creates a new task and adds it to the collection
- **Preconditions**: 
  - Title is not empty
  - Title <= 100 characters
  - Description <= 500 characters
- **Postconditions**:
  - New task is added to the collection
  - Returns unique task ID
  - Task has creation timestamp and `completed=False`
- **Error handling**: Raises `ValueError` if validation fails

#### `get_task(task_id: int) -> Optional[Task]`
- **Purpose**: Retrieves a task by its ID
- **Preconditions**: 
  - Task ID is valid
- **Postconditions**:
  - Returns Task object if found
  - Returns None if not found
- **Error handling**: Returns None for non-existent tasks

#### `update_task(task_id: int, title: str = None, description: str = None) -> bool`
- **Purpose**: Updates an existing task's title and/or description
- **Preconditions**: 
  - Task with given ID exists
  - If provided, new title and description pass validation
- **Postconditions**:
  - Task is updated with new values
  - Returns True on success, False on failure
- **Error handling**: Returns False if validation fails or task doesn't exist

#### `delete_task(task_id: int) -> bool`
- **Purpose**: Removes a task from the collection
- **Preconditions**: 
  - Task with given ID exists
- **Postconditions**:
  - Task is removed from collection
  - Returns True on success, False on failure
- **Error handling**: Returns False if task doesn't exist

#### `list_tasks() -> List[Task]`
- **Purpose**: Returns all tasks in the collection
- **Preconditions**: 
  - None
- **Postconditions**:
  - Returns list of all tasks (can be empty)
- **Error handling**: Never fails

#### `mark_complete(task_id: int) -> bool`
- **Purpose**: Marks a task as complete
- **Preconditions**: 
  - Task with given ID exists
- **Postconditions**:
  - Task's `completed` is set to True
  - Task's `completed_at` is set to current timestamp
  - Returns True on success, False on failure
- **Error handling**: Returns False if task doesn't exist

#### `mark_incomplete(task_id: int) -> bool`
- **Purpose**: Marks a task as incomplete
- **Preconditions**: 
  - Task with given ID exists
- **Postconditions**:
  - Task's `completed` is set to False
  - Task's `completed_at` is set to None
  - Returns True on success, False on failure
- **Error handling**: Returns False if task doesn't exist

## Console UI Interface

### Methods

#### `display_menu() -> int`
- **Purpose**: Shows the main menu and gets user selection
- **Preconditions**: 
  - Console is available for input/output
- **Postconditions**:
  - Menu is displayed
  - User selection is returned as integer
- **Error handling**: Handles invalid input gracefully

#### `get_task_details() -> Tuple[str, str]`
- **Purpose**: Prompts user for task title and description
- **Preconditions**: 
  - Console is available for input
- **Postconditions**:
  - Returns user-entered title and description
- **Error handling**: Handles input gracefully

#### `display_tasks(tasks: List[Task])`
- **Purpose**: Shows all tasks in a formatted way
- **Preconditions**: 
  - Console is available for output
- **Postconditions**:
  - Tasks are displayed in readable format
- **Error handling**: Handles empty list case

#### `get_task_id(prompt: str) -> int`
- **Purpose**: Prompts user for a task ID
- **Preconditions**: 
  - Console is available for input
- **Postconditions**:
  - Returns user-entered task ID as integer
- **Error handling**: Handles invalid input gracefully