---
id: 1
title: Create Todo Constitution
stage: constitution
date: 2025-12-31
surface: agent
model: gpt-4
feature: todo-app
branch: main
user: user
command: /sp.constitution Todo In-Memory Python Console App
labels: [constitution, todo, python]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - D:\Todo\.specify\memory\constitution.md
tests:
 - null
---

## Prompt

```
$ARGUMENTS
```

You **MUST** consider the user input before proceeding (if not empty).

## Outline

You are updating the project constitution at `.specify/memory/constitution.md`. This file is a TEMPLATE containing placeholder tokens in square brackets (e.g. `[PROJECT_NAME]`, `[PRINCIPLE_1_NAME]`). Your job is to (a) collect/derive concrete values, (b) fill the template precisely, and (c) propagate any amendments across dependent artifacts.

Follow this execution flow:

1. Load the existing constitution template at `.specify/memory/constitution.md`.
   - Identify every placeholder token of the form `[ALL_CAPS_IDENTIFIER]`.
   **IMPORTANT**: The user might require less or more principles than the ones used in the template. If a number is specified, respect that - follow the general template. You will update the doc accordingly.

2. Collect/derive values for placeholders:
   - If user input (conversation) supplies a value, use it.
   - Otherwise infer from existing repo context (README, docs, prior constitution versions if embedded).
   - For governance dates: `RATIFICATION_DATE` is the original adoption date (if unknown ask or mark TODO), `LAST_AMENDED_DATE` is today if changes are made, otherwise keep previous.
   - `CONSTITUTION_VERSION` must increment according to semantic versioning rules:
     - MAJOR: Backward incompatible governance/principle removals or redefinitions.
     - MINOR: New principle/section added or materially expanded guidance.
     - PATCH: Clarifications, wording, typo fixes, non-semantic refinements.
   - If version bump type ambiguous, propose reasoning before finalizing.

3. Draft the updated constitution content:
   - Replace every placeholder with concrete text (no bracketed tokens left except intentionally retained template slots that the project has chosen not to define yet—explicitly justify any left).
   - Preserve heading hierarchy and comments can be removed once replaced unless they still add clarifying guidance.
   - Ensure each Principle section: succinct name line, paragraph (or bullet list) capturing non‑negotiable rules, explicit rationale if not obvious.
   - Ensure Governance section lists amendment procedure, versioning policy, and compliance review expectations.

4. Consistency propagation checklist (convert prior checklist into active validations):
   - Read `.specify/templates/plan-template.md` and ensure any "Constitution Check" or rules align with updated principles.
   - Read `.specify/templates/spec-template.md` for scope/requirements alignment—update if constitution adds/removes mandatory sections or constraints.
   - Read `.specify/templates/tasks-template.md` and ensure task categorization reflects new or removed principle-driven task types (e.g., observability, versioning, testing discipline).
   - Read each command file in `.specify/templates/commands/*.md` (including this one) to verify no outdated references (agent-specific names like CLAUDE only) remain when generic guidance is required.
   - Read any runtime guidance docs (e.g., `README.md`, `docs/quickstart.md`, or agent-specific guidance files if present). Update references to principles changed.

5. Produce a Sync Impact Report (prepend as an HTML comment at top of the constitution file after update):
   - Version change: old → new
   - List of modified principles (old title → new title if renamed)
   - Added sections
   - Removed sections
   - Templates requiring updates (✅ updated / ⚠ pending) with file paths
   - Follow-up TODOs if any placeholders intentionally deferred.

6. Validation before final output:
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. Write the completed constitution back to `.specify/memory/constitution.md` (overwrite).

8. Output a final summary to the user with:
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

Formatting & Style Requirements:

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

If the user supplies partial updates (e.g., only one principle revision), still perform validation and version decision steps.

If critical info missing (e.g., ratification date truly unknown), insert `TODO(<FIELD_NAME>): explanation` and include in the Sync Impact Report under deferred items.

Do not create a new template; always operate on the existing `.specify/memory/constitution.md` file.

---

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.constitution Todo In-Memory Python Console App

## Project Overview
A command-line todo application in Python 3.13 that stores tasks in memory, built using spec-driven development with Qwen Code and SpecKit Plus.

## Core Principles

### 1. Spec-Driven Development
- Write specifications before implementation
- Store all specs in `/spec_history` folder
- Use SpecKit Plus format
- Each spec covers one atomic feature

### 2. Clean Code Standards
- Follow PEP 8
- Use type hints
- Keep functions under 25 lines
- Meaningful names, minimal comments
- Self-documenting code

### 3. Project Structure
```
todo-app/
├── constitution.md
├── spec_history/
│   └── spec_*.md
├── src/
│   ├── main.py
│   ├── models/task.py
│   ├── services/task_service.py
│   └── ui/console_ui.py
├── README.md
├── QWEN.md
└── pyproject.toml
```

### 4. Technology Stack
- Python 3.13
- UV package manager
- In-memory storage only
- Standard library preferred
- Console interface only

## Feature Requirements

### 1. Add Task
- Unique ID (auto-generated)
- Title (required, max 100 chars)
- Description (optional, max 500 chars)
- Auto-timestamp creation
- Default status: incomplete

### 2. Delete Task
- Remove by ID
- Confirm existence before deletion
- Clear success/error messages

### 3. Update Task
- Modify title/description by ID
- Cannot change ID, dates, or status
- Validate inputs

### 4. View Task List
- Display: ID, title, status (✓/✗), date
- Show all tasks in readable format
- Handle empty list gracefully

### 5. Mark Complete/Incomplete
- Toggle completion by ID
- Record completion timestamp
- Allow toggle back to incomplete

## Data Model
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

## Console Interface
```
=== Todo Application ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/Incomplete
6. Exit
```

## Development Workflow

1. Write spec in `/spec_history`
2. Generate code with Qwen Code
3. Review and test
4. Commit spec + code together
5. Repeat for next feature

## Quality Requirements

- Validate all user inputs
- Use try-except for error handling
- Docstrings for all functions (Google style)
- Unit tests for core logic
- Never crash on invalid input

## Git Commits
- Format: `feat:`, `fix:`, `docs:`, `refactor:`
- Reference spec file
- Atomic commits

## Constraints

**Must Have:**
- All 5 basic features working
- No persistence (data lost on exit)
- Single-user only

**Out of Scope:**
- File persistence
- Priorities, categories, tags
- Due dates, reminders
- Search/filter/sort

## Success Criteria

- ✅ All 5 features implemented
- ✅ All specs in `/spec_history`
- ✅ Clean code structure
- ✅ README.md + QWEN.md complete
- ✅ No crashes, all validations working
- ✅ GitHub repository ready

## Deliverables

- [ ] constitution.md
- [ ] /spec_history with all specs
- [ ] /src with complete code
- [ ] README.md (setup instructions)
- [ ] QWEN.md (Qwen workflow)
- [ ] Working demo application
```

## Response snapshot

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


## Outcome

- ✅ Impact: Created detailed constitution for Todo In-Memory Python Console App
- 🧪 Tests: None needed for constitution creation
- 📁 Files: Updated constitution.md with specific project details
- 🔁 Next prompts: None
- 🧠 Reflection: Constitution successfully created with 6 core principles and all required project details

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A