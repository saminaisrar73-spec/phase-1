# Tasks: Todo Console App

**Input**: Design documents from `/specs/001-todo-console-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Included as specified in the feature requirements.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/
- [x] T002 Create tests directory structure per implementation plan in tests/
- [x] T003 Create config.py file for configuration constants in src/config.py
- [x] T004 Create basic project files with proper imports for Python 3.13

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [x] T005 Create Task dataclass model with validation in src/models/task.py
- [x] T006 Create TaskService with in-memory storage in src/services/task_service.py
- [x] T007 Create ConsoleUI with menu system in src/ui/console_ui.py
- [x] T008 Create main.py application entry point and main loop
- [x] T009 Configure error handling and logging infrastructure for the application
- [x] T010 Setup environment configuration management in config.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to their to-do list from the console with unique ID, title, description, timestamps, and completion status

**Independent Test**: Can be fully tested by adding a task via the console interface and verifying it appears in the task list, delivering the core value of task tracking.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T011 [P] [US1] Unit test for Task creation in tests/unit/test_task.py
- [x] T012 [P] [US1] Unit test for TaskService.add_task in tests/unit/test_task_service.py
- [x] T013 [P] [US1] Integration test for adding task flow in tests/integration/test_end_to_end.py

### Implementation for User Story 1

- [x] T014 [P] [US1] Implement Task validation rules in src/models/task.py
- [x] T015 [US1] Implement TaskService.add_task method in src/services/task_service.py
- [x] T016 [US1] Implement ConsoleUI.get_task_details method in src/ui/console_ui.py
- [x] T017 [US1] Integrate add task functionality with main.py menu system
- [x] T018 [US1] Add validation for title and description length in task creation
- [x] T019 [US1] Add unique ID generation for tasks in src/services/task_service.py
- [x] T020 [US1] Add creation timestamp to tasks in src/models/task.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View and List Tasks (Priority: P1)

**Goal**: Enable users to view their tasks in the console with clear status indicators

**Independent Test**: Can be fully tested by viewing a list of added tasks in the console and seeing proper formatting with status indicators, delivering visibility into the task list.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T021 [P] [US2] Unit test for TaskService.list_tasks in tests/unit/test_task_service.py
- [x] T022 [P] [US2] Unit test for ConsoleUI.display_tasks in tests/unit/test_console_ui.py
- [x] T023 [P] [US2] Integration test for viewing tasks flow in tests/integration/test_end_to_end.py

### Implementation for User Story 2

- [x] T024 [P] [US2] Implement TaskService.list_tasks method in src/services/task_service.py
- [x] T025 [US2] Implement TaskService.get_all_tasks method in src/services/task_service.py
- [x] T026 [US2] Implement ConsoleUI.display_tasks method in src/ui/console_ui.py
- [x] T027 [US2] Integrate view tasks functionality with main.py menu system
- [x] T028 [US2] Format task display with clear status indicators (✓/✗) in src/ui/console_ui.py
- [x] T029 [US2] Add proper formatting for empty list case in src/ui/console_ui.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Tasks as Complete (Priority: P2)

**Goal**: Enable users to mark tasks as complete when they finish them to track progress

**Independent Test**: Can be fully tested by marking a task as complete and verifying its status updates in the console, delivering progress tracking functionality.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T030 [P] [US3] Unit test for TaskService.mark_complete in tests/unit/test_task_service.py
- [x] T031 [P] [US3] Unit test for TaskService.mark_incomplete in tests/unit/test_task_service.py
- [x] T032 [P] [US3] Integration test for mark complete flow in tests/integration/test_end_to_end.py

### Implementation for User Story 3

- [x] T033 [P] [US3] Implement TaskService.mark_complete method in src/services/task_service.py
- [x] T034 [P] [US3] Implement TaskService.mark_incomplete method in src/services/task_service.py
- [x] T035 [US3] Implement ConsoleUI.get_task_id method in src/ui/console_ui.py
- [x] T036 [US3] Integrate mark complete/incomplete functionality with main.py menu system
- [x] T037 [US3] Update completion timestamp when marking complete in src/services/task_service.py
- [x] T038 [US3] Handle already completed tasks gracefully in src/services/task_service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Update and Edit Tasks (Priority: P2)

**Goal**: Enable users to update the details of existing tasks to refine or modify what they need to do

**Independent Test**: Can be fully tested by updating a task's title or description and verifying the changes persist, delivering the ability to modify tasks.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [x] T039 [P] [US4] Unit test for TaskService.update_task in tests/unit/test_task_service.py
- [x] T040 [P] [US4] Integration test for update task flow in tests/integration/test_end_to_end.py

### Implementation for User Story 4

- [x] T041 [P] [US4] Implement TaskService.update_task method in src/services/task_service.py
- [x] T042 [US4] Integrate update task functionality with main.py menu system
- [x] T043 [US4] Add validation for updated title and description in src/services/task_service.py
- [x] T044 [US4] Implement ConsoleUI interface for task updates in src/ui/console_ui.py
- [x] T045 [US4] Validate task exists before update in src/services/task_service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P3)

**Goal**: Enable users to remove tasks that are no longer needed to maintain a clean task list

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the list, delivering the ability to remove unnecessary items.

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [x] T046 [P] [US5] Unit test for TaskService.delete_task in tests/unit/test_task_service.py
- [x] T047 [P] [US5] Integration test for delete task flow in tests/integration/test_end_to_end.py

### Implementation for User Story 5

- [x] T048 [P] [US5] Implement TaskService.delete_task method in src/services/task_service.py
- [x] T049 [US5] Add confirmation prompt for deletion in src/ui/console_ui.py
- [x] T050 [US5] Integrate delete task functionality with main.py menu system
- [x] T051 [US5] Handle non-existent task ID gracefully in src/services/task_service.py
- [x] T052 [US5] Add error handling for delete operations in src/ui/console_ui.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T053 [P] Documentation updates in README.md and docstrings in all Python files
- [x] T054 Code cleanup and refactoring across all components
- [x] T055 Performance optimization for all operations to ensure <100ms
- [x] T056 [P] Additional unit tests for edge cases in tests/unit/
- [x] T057 Security validation - ensure no crashes on invalid input
- [x] T058 Run quickstart.md validation to ensure everything works as expected

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task creation in tests/unit/test_task.py"
Task: "Unit test for TaskService.add_task in tests/unit/test_task_service.py"
Task: "Integration test for adding task flow in tests/integration/test_end_to_end.py"

# Launch all models for User Story 1 together:
Task: "Implement Task validation rules in src/models/task.py"
Task: "Implement TaskService.add_task method in src/services/task_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence