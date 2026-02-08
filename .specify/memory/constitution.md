<!--
Sync Impact Report:
- Version change: 0.1.0 → 1.0.0
- Modified principles: 6 principles added/redefined
- Added sections: Project Structure, Technology Stack, Feature Requirements, Data Model, Console Interface, Quality Requirements, Git Commits, Constraints, Success Criteria, Deliverables
- Removed sections: None
- Templates requiring updates: N/A
- Follow-up TODOs: None
-->
# Todo In-Memory Python Console App Constitution

## Core Principles

### 1. Spec-Driven Development
Write specifications before implementation. Store all specs in `/spec_history` folder. Use SpecKit Plus format. Each spec covers one atomic feature.

### 2. Clean Code Standards
Follow PEP 8. Use type hints. Keep functions under 25 lines. Use meaningful names with minimal comments. Prioritize self-documenting code.

### 3. In-Memory Storage
Application uses only in-memory storage. Data is not persisted to any external storage. Data is lost on application exit. Simplicity over persistence.

### 4. Console Interface
Provide a command-line interface only. No GUI or web interface. Focus on terminal-based interaction. Make the UI intuitive and user-friendly.

### 5. Technology Stack
Use Python 3.13 as the primary language. Use UV package manager. Prefer standard library over external dependencies. Keep the technology stack minimal.

### 6. Quality Assurance
Validate all user inputs. Use try-except for error handling. Include docstrings for all functions (Google style). Write unit tests for core logic. Never crash on invalid input.


## Project Structure and Constraints

The project follows a specific directory structure with dedicated folders for specifications, source code, and documentation. The application is designed as a single-user console application with no persistence, priorities, categories, tags, due dates, or advanced search/filtering capabilities. The focus is on implementing the five core features: Add Task, Delete Task, Update Task, View Task List, and Mark Complete/Incomplete.

### Feature Requirements

1. Add Task: Create tasks with unique ID (auto-generated), title (required, max 100 chars), description (optional, max 500 chars), auto-timestamp creation, and default incomplete status.
2. Delete Task: Remove tasks by ID with existence confirmation and clear success/error messages.
3. Update Task: Modify title/description by ID without changing ID, dates, or status. Input validation required.
4. View Task List: Display ID, title, status (✓/✗), and date in readable format. Handle empty lists gracefully.
5. Mark Complete/Incomplete: Toggle completion status by ID, record completion timestamp, and allow toggling back to incomplete.

### Data Model
```python
Task {
    id: int | str           # Unique
    title: str             # Max 100 chars
    description: str       # Max 500 chars
    created_at: datetime
    completed: bool        # Default False
    completed_at: datetime | None
}
```

### Console Interface
```
=== Todo Application ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit
```

### Quality Requirements
- Validate all user inputs
- Use try-except for error handling
- Docstrings for all functions (Google style)
- Unit tests for core logic
- Never crash on invalid input

### Git Commits
- Format: `feat:`, `fix:`, `docs:`, `refactor:`
- Reference spec file
- Atomic commits

### Constraints
**Must Have:**
- All 5 basic features working
- No persistence (data lost on exit)
- Single-user only

**Out of Scope:**
- File persistence
- Priorities, categories, tags
- Due dates, reminders
- Search/filter/sort

## Development Workflow

The development process requires writing specifications before implementation. Each feature must have a corresponding spec stored in `/spec_history` using the SpecKit Plus format. After writing the spec, developers use Qwen Code to generate the code, then review and test the implementation. The spec and code are committed together in atomic commits. This process repeats for each new feature.

## Governance

This constitution governs all development decisions for the Todo In-Memory Python Console App. All implementations must comply with the core principles and constraints outlined above. Amendments to this constitution require explicit documentation of the changes, their rationale, and impact assessment.

**Version**: 1.0.0 | **Ratified**: 2025-01-01 | **Last Amended**: 2025-12-31
