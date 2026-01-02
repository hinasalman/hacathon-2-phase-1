# Tasks: In-Memory CLI Todo Application

**Input**: Design documents from `/specs/001-in-memory-cli/`
**Prerequisites**: plan.md (complete), spec.md (complete), data-model.md (complete)

**Tests**: Not included in Phase 1 (manual testing via CLI per plan.md). Automated tests deferred to Phase 2.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `- [ ] [ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3, US4, US5)
- All file paths are relative to repository root

## Path Conventions

Single project structure (per plan.md):
- Source code: `src/`
- Entry point: `main.py`
- Documentation: `README.md`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project root folder structure (src/, main.py, README.md)
- [x] T002 [P] Create src/__init__.py as empty package marker
- [x] T003 [P] Create src/models.py with module docstring
- [x] T004 [P] Create src/service.py with module docstring
- [x] T005 [P] Create src/cli.py with module docstring
- [x] T006 [P] Create src/utils.py with module docstring for formatting helpers
- [x] T007 Write basic README.md with project description and run instructions

**Checkpoint**: Project structure ready for implementation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core Task model that ALL user stories depend on

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T008 Implement Task dataclass in src/models.py with fields (id, title, description, status, created_at) per data-model.md
- [x] T009 Add Task.__str__() method for human-readable representation
- [x] T010 Add Task.display_description(max_length=50) method for truncation
- [x] T011 Add Task.format_timestamp() method for ISO 8601 formatting
- [x] T012 Initialize TodoService class skeleton in src/service.py with __init__, _tasks list, and _next_id counter

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create New Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can add tasks with title and description, stored with unique ID

**Independent Test**: Launch app → select "Add Task" → enter title/description → verify task created with ID and confirmation message

### Implementation for User Story 1

- [x] T013 [US1] Implement TodoService.add_task(title: str, description: str) method in src/service.py
- [x] T014 [US1] Add title validation in TodoService.add_task (1-200 chars, non-empty)
- [x] T015 [US1] Add description validation in TodoService.add_task (max 500 chars, empty string if None)
- [x] T016 [US1] Generate unique ID using _next_id counter and increment
- [x] T017 [US1] Create Task instance with status="Pending" and created_at=datetime.now()
- [x] T018 [US1] Append task to _tasks list and return created Task
- [x] T019 [US1] Implement handle_add_task() function in src/cli.py
- [x] T020 [US1] Add input prompts for title and description in handle_add_task()
- [x] T021 [US1] Add try-except error handling for empty title in handle_add_task()
- [x] T022 [US1] Call service.add_task() and display success confirmation with task details
- [x] T023 [US1] Add "Add Task" option (1) to main menu in src/cli.py

**Checkpoint**: Users can now add tasks! Test by adding 3-5 tasks with various titles/descriptions.

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Users can see all tasks in a formatted list

**Independent Test**: After adding tasks in US1 → select "View Tasks" → verify all tasks display with ID, title, description (truncated), status, timestamp

### Implementation for User Story 2

- [x] T024 [US2] Implement TodoService.get_all_tasks() method in src/service.py returning copy of _tasks list
- [x] T025 [US2] Implement format_task_table() helper in src/utils.py for table display
- [x] T026 [US2] Add table header formatting in format_task_table() (ID | Title | Description | Status | Created)
- [x] T027 [US2] Add row formatting with fixed-width columns using str.ljust() and str.rjust()
- [x] T028 [US2] Implement description truncation (50 chars + "...") in row formatting
- [x] T029 [US2] Implement handle_view_tasks() function in src/cli.py
- [x] T030 [US2] Check if task list is empty and display "No tasks found. Add your first task!" message
- [x] T031 [US2] Call service.get_all_tasks() and format_task_table() to display tasks
- [x] T032 [US2] Display total task count at bottom
- [x] T033 [US2] Add "View Tasks" option (2) to main menu in src/cli.py

**Checkpoint**: Users can now add AND view tasks! Test by adding tasks then viewing the list.

---

## Phase 5: User Story 3 - Toggle Task Status (Priority: P2)

**Goal**: Users can toggle task status between Pending and Completed

**Independent Test**: Add task → mark it complete → verify status is "Completed" → mark it incomplete → verify status returns to "Pending"

### Implementation for User Story 3

- [x] T034 [US3] Implement TodoService.get_task_by_id(task_id: int) method in src/service.py returning Task or None
- [x] T035 [US3] Implement TodoService.toggle_status(task_id: int) method in src/service.py
- [x] T036 [US3] In toggle_status(), find task by ID using get_task_by_id()
- [x] T037 [US3] Return None if task not found
- [x] T038 [US3] Toggle status: "Pending" → "Completed" or "Completed" → "Pending"
- [x] T039 [US3] Return updated Task instance
- [x] T040 [US3] Implement handle_toggle_status() function in src/cli.py
- [x] T041 [US3] Add input prompt for task ID in handle_toggle_status()
- [x] T042 [US3] Add try-except for ValueError on non-numeric ID input
- [x] T043 [US3] Display "Please enter a valid numeric ID." on ValueError
- [x] T044 [US3] Call service.toggle_status() and check for None (task not found)
- [x] T045 [US3] Display "Task not found. Please enter a valid ID." if None returned
- [x] T046 [US3] Display success message with new status if toggle successful
- [x] T047 [US3] Add "Toggle Status" option (5) to main menu in src/cli.py

**Checkpoint**: Users can now add, view, AND toggle tasks! Test by toggling same task multiple times.

---

## Phase 6: User Story 4 - Update Task Details (Priority: P3)

**Goal**: Users can edit task title and/or description

**Independent Test**: Add task → update title only → verify changed → update description only → verify changed → update both → verify both changed

### Implementation for User Story 4

- [x] T048 [US4] Implement TodoService.update_task(task_id: int, title: str | None, description: str | None) method in src/service.py
- [x] T049 [US4] In update_task(), find task by ID using get_task_by_id()
- [x] T050 [US4] Return None if task not found
- [x] T051 [US4] Update task.title if title parameter is not None (validate 1-200 chars)
- [x] T052 [US4] Update task.description if description parameter is not None (validate max 500 chars)
- [x] T053 [US4] Return updated Task instance
- [x] T054 [US4] Implement handle_update_task() function in src/cli.py
- [x] T055 [US4] Add input prompt for task ID in handle_update_task()
- [x] T056 [US4] Add try-except for ValueError on non-numeric ID input
- [x] T057 [US4] Fetch task to display current values before update
- [x] T058 [US4] Display "Task not found. Please enter a valid ID." if task not found
- [x] T059 [US4] Prompt for new title (show current, press Enter to keep)
- [x] T060 [US4] Prompt for new description (show current, press Enter to keep)
- [x] T061 [US4] Convert empty string inputs to None (keep current value)
- [x] T062 [US4] Call service.update_task() with new values
- [x] T063 [US4] Display success message
- [x] T064 [US4] Add "Update Task" option (3) to main menu in src/cli.py

**Checkpoint**: Users can now add, view, toggle, AND update tasks! Test by updating various fields.

---

## Phase 7: User Story 5 - Delete Tasks (Priority: P3)

**Goal**: Users can permanently remove tasks from memory

**Independent Test**: Add 3 tasks → delete middle one → verify it's gone → verify others remain unchanged

### Implementation for User Story 5

- [x] T065 [US5] Implement TodoService.delete_task(task_id: int) method in src/service.py
- [x] T066 [US5] In delete_task(), find task by ID using get_task_by_id()
- [x] T067 [US5] Return False if task not found
- [x] T068 [US5] Remove task from _tasks list using list.remove()
- [x] T069 [US5] Return True on successful deletion
- [x] T070 [US5] Implement handle_delete_task() function in src/cli.py
- [x] T071 [US5] Add input prompt for task ID in handle_delete_task()
- [x] T072 [US5] Add try-except for ValueError on non-numeric ID input
- [x] T073 [US5] Call service.delete_task() and check return value
- [x] T074 [US5] Display "Task not found. Please enter a valid ID." if False returned
- [x] T075 [US5] Display success message if deletion successful
- [x] T076 [US5] Add "Delete Task" option (4) to main menu in src/cli.py

**Checkpoint**: All 5 core features complete! Test full workflow: add → view → toggle → update → delete.

---

## Phase 8: Main Menu & Entry Point

**Purpose**: Connect all features with menu loop and application entry point

- [x] T077 Implement run_cli(service: TodoService) function in src/cli.py with while True loop
- [x] T078 Add menu display with options 1-6 (Add, View, Update, Delete, Toggle, Exit)
- [x] T079 Add input prompt for menu choice (1-6)
- [x] T080 Add try-except for ValueError on non-numeric menu choice
- [x] T081 Add if-elif chain to route menu choices to handler functions
- [x] T082 Add "Invalid choice. Please enter 1-6." message for out-of-range input
- [x] T083 Add exit condition (choice == 6) with goodbye message and break
- [x] T084 Implement main() function in main.py as application entry point
- [x] T085 In main(), import TodoService and run_cli from src
- [x] T086 In main(), create TodoService instance
- [x] T087 In main(), call run_cli(service) to start application
- [x] T088 Add if __name__ == "__main__": main() guard at bottom of main.py

**Checkpoint**: Application fully functional! Run python main.py and test all 5 features.

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T089 [P] Add error message constants in src/utils.py (ERROR_INVALID_ID, ERROR_EMPTY_TITLE, etc.)
- [x] T090 [P] Add display formatting constants in src/utils.py (COLUMN_WIDTHS, SEPARATOR)
- [x] T091 Update all error messages to use constants from utils
- [x] T092 Add input validation helper functions in src/utils.py (validate_title_length, validate_description_length)
- [x] T093 Refactor service methods to use validation helpers
- [x] T094 Add comprehensive docstrings to all classes and functions
- [x] T095 Add type hints to all function signatures
- [x] T096 Review and standardize all user-facing messages for consistency
- [x] T097 Test empty list edge case (view tasks with no tasks added)
- [x] T098 Test ID edge cases (ID 0, negative ID, very large ID, deleted ID)
- [x] T099 Test input edge cases (very long title, very long description, special characters)
- [x] T100 Test rapid task creation (add 20 tasks quickly, verify unique IDs)
- [x] T101 Update README.md with complete usage instructions from quickstart.md
- [x] T102 Add "Data Loss Warning" to README.md (in-memory only, lost on exit)
- [x] T103 Final end-to-end test: Add 5 tasks → View → Toggle 2 → Update 1 → Delete 1 → View final → Exit

**Checkpoint**: Phase 1 complete! Ready for user validation and Phase 2 planning.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup (Phase 1) completion - BLOCKS all user stories
- **User Stories (Phase 3-7)**: All depend on Foundational (Phase 2) completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P1 → P2 → P3 → P3)
- **Main Menu (Phase 8)**: Depends on all 5 user story phases (Phase 3-7) completion
- **Polish (Phase 9)**: Depends on Main Menu (Phase 8) completion

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational - Uses TodoService.get_all_tasks() added in US1
- **User Story 3 (P2)**: Can start after Foundational - Uses TodoService.get_task_by_id() which it adds
- **User Story 4 (P3)**: Can start after Foundational - Uses TodoService.get_task_by_id() from US3
- **User Story 5 (P3)**: Can start after Foundational - Uses TodoService.get_task_by_id() from US3

**Note**: User Stories 4 and 5 depend on US3 for get_task_by_id() method, but can be implemented in parallel after US3.

### Within Each User Story

- Service methods before CLI handlers
- Error handling built into each handler
- Story complete before moving to next priority

### Parallel Opportunities

- **Phase 1 Setup**: Tasks T002-T006 can run in parallel (different files)
- **Phase 2 Foundational**: Tasks T009-T011 (Task methods) can run in parallel
- **User Story 1**: Tasks T014-T015 (validation) can be done together
- **User Story 2**: Tasks T025-T028 (formatting) can be done together
- **After US3 completes**: User Stories 4 and 5 can proceed in parallel
- **Phase 9 Polish**: Tasks T089-T090 (constants), T094-T095 (documentation) can run in parallel

---

## Parallel Example: User Story 1

```bash
# After Task T013 (add_task method skeleton) is complete:

# Launch validation tasks together:
Task T014: "Add title validation in TodoService.add_task"
Task T015: "Add description validation in TodoService.add_task"

# These work on the same method but different validation logic
```

---

## Parallel Example: After User Story 3

```bash
# Once US3 (Toggle Status) is complete:

# Launch these user stories in parallel:
Team Member A: User Story 4 (Update Task) - Phase 6
Team Member B: User Story 5 (Delete Task) - Phase 7

# Both depend on get_task_by_id() from US3, but are otherwise independent
```

---

## Implementation Strategy

### MVP First (User Stories 1 & 2 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Add Tasks)
4. Complete Phase 4: User Story 2 (View Tasks)
5. Complete Phase 8: Main Menu (just options 1, 2, 6 for now)
6. **STOP and VALIDATE**: Test add → view → exit workflow
7. This is the minimal viable product!

### Incremental Delivery

1. **Foundation** (Phase 1-2) → Setup complete, Task model ready
2. **MVP** (Phase 3-4 + basic Phase 8) → Can add and view tasks
3. **Core Features** (Phase 5) → Add toggle status
4. **Full Feature Set** (Phase 6-7) → Add update and delete
5. **Complete Phase 8** → Connect all 6 menu options
6. **Polish** (Phase 9) → Refine and test edge cases

### Sequential Strategy (One Developer)

1. Phase 1: Setup (~10 min)
2. Phase 2: Foundational (~20 min)
3. Phase 3: User Story 1 - Add Tasks (~30 min)
4. Phase 4: User Story 2 - View Tasks (~25 min)
5. **TEST MVP**: Add and view tasks
6. Phase 5: User Story 3 - Toggle Status (~25 min)
7. Phase 6: User Story 4 - Update Task (~30 min)
8. Phase 7: User Story 5 - Delete Task (~20 min)
9. Phase 8: Main Menu & Entry Point (~15 min)
10. **TEST ALL FEATURES**: Full workflow
11. Phase 9: Polish (~30 min)

**Total estimated time**: ~3.5 hours for complete Phase 1

### Parallel Team Strategy

With 2-3 developers:

1. **Together**: Complete Phase 1 (Setup) + Phase 2 (Foundational)
2. **Split after Phase 2**:
   - Developer A: Phase 3 (US1 - Add) → Phase 4 (US2 - View)
   - Developer B: Phase 5 (US3 - Toggle)
   - Developer C: Phase 6 (US4 - Update) + Phase 7 (US5 - Delete) *(wait for US3)*
3. **Merge**: Phase 8 (Main Menu) - one developer integrates all
4. **Together**: Phase 9 (Polish & Testing)

**Total estimated time**: ~2 hours with 3 developers

---

## Notes

- **[P]** tasks = different files or independent code sections, no dependencies
- **[Story]** label maps task to specific user story for traceability (US1-US5)
- Each user story is independently testable after its phase completes
- No automated tests in Phase 1 (manual testing via CLI per plan.md)
- Tasks T089-T103 (Polish phase) improve code quality but don't add features
- Commit after completing each user story phase for clean git history
- Stop at any checkpoint to validate story independently
- Phase 8 (Main Menu) cannot start until all 5 user story phases complete
- IDs are never reused even after deletion (per data-model.md business rules)
- All tasks include specific file paths for clarity

---

## Task Count Summary

- **Phase 1 (Setup)**: 7 tasks
- **Phase 2 (Foundational)**: 5 tasks
- **Phase 3 (US1 - Add Tasks)**: 11 tasks
- **Phase 4 (US2 - View Tasks)**: 10 tasks
- **Phase 5 (US3 - Toggle Status)**: 14 tasks
- **Phase 6 (US4 - Update Task)**: 17 tasks
- **Phase 7 (US5 - Delete Task)**: 12 tasks
- **Phase 8 (Main Menu)**: 12 tasks
- **Phase 9 (Polish)**: 15 tasks

**Total**: 103 tasks

**MVP Scope** (Phases 1-4 + minimal Phase 8): ~35-40 tasks
**Full Phase 1**: All 103 tasks
