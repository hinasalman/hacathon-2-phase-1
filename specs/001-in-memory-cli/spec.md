# Feature Specification: In-Memory CLI Todo Application

**Feature Branch**: `001-in-memory-cli`
**Created**: 2025-12-25
**Status**: Draft
**Input**: User description: "Build a simple in-memory CLI todo application with 5 core features: add, view, update, delete, and mark complete/incomplete tasks. Python 3.13+ only, no external libraries, clean OOP structure."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Create New Tasks (Priority: P1)

As a user, I want to quickly add new tasks with a title and description so I can track things I need to do.

**Why this priority**: This is the foundation of any todo system. Without the ability to add tasks, the application has no value. This delivers immediate utility.

**Independent Test**: Can be fully tested by launching the app, selecting "Add Task", entering title and description, and verifying the task is stored with a unique ID. Delivers the core value of task capture.

**Acceptance Scenarios**:

1. **Given** the application is running, **When** I select "Add Task" and enter title "Buy groceries" and description "Milk, eggs, bread", **Then** the system creates a task with a unique ID, stores it in memory, and confirms successful creation
2. **Given** I have added a task, **When** I check the task list, **Then** my newly added task appears with status "Pending"
3. **Given** I am adding a task, **When** I enter a title but leave description empty, **Then** the system accepts the task (description is optional)
4. **Given** I am adding a task, **When** I leave the title empty, **Then** the system prompts me that title is required

---

### User Story 2 - View All Tasks (Priority: P1)

As a user, I want to see all my tasks in a clear list so I can review what needs to be done.

**Why this priority**: Viewing tasks is essential for the application to be useful. Without this, users cannot see what they've added. This completes the basic input/output cycle.

**Independent Test**: Can be fully tested by adding several tasks and selecting "View Tasks" to verify all tasks display with ID, title, description (truncated if long), status, and creation timestamp.

**Acceptance Scenarios**:

1. **Given** I have added 3 tasks, **When** I select "View Tasks", **Then** all 3 tasks are displayed with their ID, title, description, status, and creation date/time
2. **Given** a task has a very long description (>100 characters), **When** I view the task list, **Then** the description is truncated with "..." to keep display clean
3. **Given** I have no tasks, **When** I select "View Tasks", **Then** the system displays a friendly message "No tasks found. Add your first task!"
4. **Given** I have both pending and completed tasks, **When** I view tasks, **Then** I can clearly distinguish between pending and completed tasks by their status

---

### User Story 3 - Mark Tasks Complete or Incomplete (Priority: P2)

As a user, I want to toggle task status between pending and completed so I can track my progress.

**Why this priority**: Task completion tracking is a core todo app feature that provides users with satisfaction and progress visibility. This is the primary interaction after adding and viewing tasks.

**Independent Test**: Can be fully tested by adding a task, marking it complete (status changes to "Completed"), then marking it incomplete again (status returns to "Pending").

**Acceptance Scenarios**:

1. **Given** I have a pending task with ID 1, **When** I select "Toggle Status" and enter ID 1, **Then** the task status changes to "Completed"
2. **Given** I have a completed task with ID 2, **When** I select "Toggle Status" and enter ID 2, **Then** the task status changes back to "Pending"
3. **Given** I enter an invalid task ID, **When** I try to toggle status, **Then** the system displays "Task not found. Please enter a valid ID."
4. **Given** I toggle a task's status, **When** I view the task list, **Then** the updated status is immediately reflected

---

### User Story 4 - Update Task Details (Priority: P3)

As a user, I want to edit task title or description so I can correct mistakes or add more information.

**Why this priority**: While useful, this is not critical for MVP. Users can delete and recreate tasks if needed. This improves user experience but isn't essential for basic functionality.

**Independent Test**: Can be fully tested by creating a task, selecting "Update Task", changing the title and/or description, and verifying the changes are saved.

**Acceptance Scenarios**:

1. **Given** I have a task with ID 3, **When** I select "Update Task", enter ID 3, and provide a new title, **Then** the task's title is updated while description remains unchanged
2. **Given** I have a task with ID 4, **When** I update only the description, **Then** the description changes while title remains unchanged
3. **Given** I update a task, **When** I provide both new title and description, **Then** both fields are updated
4. **Given** I enter an invalid task ID, **When** I try to update, **Then** the system displays "Task not found. Please enter a valid ID."
5. **Given** I am updating a task, **When** I press Enter without entering a value for a field, **Then** that field remains unchanged

---

### User Story 5 - Delete Tasks (Priority: P3)

As a user, I want to permanently remove tasks I no longer need so my list stays clean and relevant.

**Why this priority**: Deletion is useful for housekeeping but not essential for basic task management. Users can simply ignore completed or irrelevant tasks. This is a nice-to-have quality-of-life feature.

**Independent Test**: Can be fully tested by creating a task, selecting "Delete Task", entering the task ID, and verifying the task no longer appears in the task list.

**Acceptance Scenarios**:

1. **Given** I have a task with ID 5, **When** I select "Delete Task" and enter ID 5, **Then** the task is permanently removed from memory
2. **Given** I delete a task, **When** I view the task list, **Then** the deleted task does not appear
3. **Given** I enter an invalid task ID, **When** I try to delete, **Then** the system displays "Task not found. Please enter a valid ID."
4. **Given** I have pending and completed tasks, **When** I delete any task, **Then** only the specified task is removed (others remain unchanged)

---

### Edge Cases

- **Empty task list**: When no tasks exist, "View Tasks" shows a friendly message instead of an empty list
- **Invalid ID input**: When user enters non-numeric or non-existent ID for update/delete/toggle, system shows clear error message
- **Very long input**: Task title or description exceeding 500 characters should be accepted but truncated in list view
- **Rapid task creation**: IDs must remain unique even when creating multiple tasks quickly (auto-increment ensures this)
- **Exit without saving**: Since this is in-memory only, all data is lost on exit (user should understand this limitation)

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow users to add new tasks with a required title (max 200 characters) and optional description (max 500 characters)
- **FR-002**: System MUST auto-generate a unique integer ID for each task starting from 1 and incrementing sequentially
- **FR-003**: System MUST store all tasks in memory during the application session (no persistence to file/database)
- **FR-004**: System MUST display all tasks with ID, title, description (truncated to 50 characters if longer), status (Pending/Completed), and creation timestamp (ISO 8601 format)
- **FR-005**: System MUST allow users to update task title and/or description by specifying task ID
- **FR-006**: System MUST allow users to delete tasks by specifying task ID, removing them permanently from memory
- **FR-007**: System MUST allow users to toggle task status between "Pending" and "Completed" by specifying task ID
- **FR-008**: System MUST validate task ID exists before allowing update/delete/toggle operations
- **FR-009**: System MUST display clear error messages when invalid IDs are provided (e.g., "Task not found. Please enter a valid ID.")
- **FR-010**: System MUST provide a text-based menu with 6 options: (1) Add Task, (2) View Tasks, (3) Update Task, (4) Delete Task, (5) Toggle Status, (6) Exit
- **FR-011**: System MUST run in a continuous loop, returning to the main menu after each operation until user selects "Exit"
- **FR-012**: System MUST use only Python 3.13+ standard library (no external dependencies)
- **FR-013**: System MUST capture creation timestamp when task is added
- **FR-014**: System MUST validate that task title is not empty before creating a task

### Key Entities

- **Task**: Represents a single todo item with:
  - `id` (integer): Unique identifier, auto-generated sequentially
  - `title` (string): Short description of the task (required, 1-200 characters)
  - `description` (string): Detailed information about the task (optional, max 500 characters)
  - `status` (enum): Either "Pending" or "Completed"
  - `created_at` (datetime): Timestamp when task was created (ISO 8601 format)

- **TodoService**: Manages all task operations:
  - Maintains in-memory collection of tasks
  - Provides methods: add_task, get_all_tasks, update_task, delete_task, toggle_status
  - Handles ID generation
  - Performs validation

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add a new task in under 10 seconds (from menu selection to confirmation)
- **SC-002**: Users can view all tasks with complete information displayed in a readable format
- **SC-003**: Users can successfully toggle task status in a single interaction (select option, enter ID)
- **SC-004**: Users can update task details without affecting other tasks in the list
- **SC-005**: Users can delete tasks and verify they no longer appear in the list
- **SC-006**: System handles invalid operations gracefully with clear error messages (no crashes)
- **SC-007**: All 5 core features (add, view, update, delete, toggle) work independently and reliably
- **SC-008**: Application runs continuously until user explicitly exits
- **SC-009**: Code is organized in clean modules (models.py, service.py, cli.py, main.py) enabling easy extension for future phases

## Assumptions

- Users understand that data is in-memory only and will be lost when application closes
- Users will interact via keyboard only (no mouse/GUI)
- Single user environment (no concurrent access concerns)
- English language only for UI and messages
- Users have Python 3.13+ installed on their system
- Terminal/console supports basic text display (no special characters/colors required, though optional)
- Task IDs are sufficient for user identification (no search by title needed in Phase 1)

## Out of Scope

- Data persistence (file save/load) - deferred to Phase 2
- Search or filter functionality - not needed for MVP
- Task categories, tags, or labels - keep it simple for Phase 1
- Due dates or reminders - future enhancement
- Priority levels - not in requirements
- Task sorting or reordering - display in creation order
- Multi-user support or authentication - single user only
- GUI or web interface - CLI only
- Undo/redo functionality - not essential for MVP
- Export/import features - no persistence yet
- Task history or audit log - minimal for Phase 1

## Dependencies

- Python 3.13+ runtime environment
- Access to terminal/command-line interface
- No external libraries or packages required (uses only Python standard library: dataclasses, datetime, typing)

## Technical Constraints

- **Language**: Python 3.13+ only
- **Libraries**: Standard library only (no pip install required)
- **Architecture**: Object-oriented design with clear separation of concerns
- **Structure**: Modular design with separate files for models, service, CLI, and entry point
- **Type Hints**: Recommended for clarity and future maintainability
- **Error Handling**: Must handle common errors gracefully (invalid input, missing IDs)

## Project Structure

```
src/
├── __init__.py          # Package marker
├── main.py              # CLI entry point (if __name__ == "__main__")
├── models.py            # Task class definition (dataclass)
├── service.py           # TodoService class with business logic
└── cli.py               # Command-line interface and user interaction
```

This structure supports:
- Clear separation of concerns (model, service, interface)
- Easy testing (each module can be tested independently)
- Future extensibility (can add new modules without refactoring existing code)
- Follows Python package conventions
