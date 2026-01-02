# Quickstart Guide: In-Memory CLI Todo Application

**Feature**: 001-in-memory-cli | **Date**: 2025-12-25

## Overview

A simple command-line todo application that stores tasks in memory. Perfect for quick task tracking during a single work session.

**Important**: All tasks are lost when you exit the application (no file saving in Phase 1).

## Prerequisites

- Python 3.13 or higher
- Terminal/Command Prompt access
- No additional packages required (uses only standard library)

## Installation

```bash
# Clone or download the project
cd todo-evolution

# No pip install needed! Zero dependencies.
```

## Running the Application

```bash
# From project root
python main.py
```

## User Guide

### Main Menu

When you start the application, you'll see:

```
===== Todo List Manager =====
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Toggle Status (Complete/Incomplete)
6. Exit

Enter your choice (1-6):
```

### 1. Add Task

Create a new todo item.

**Steps**:
1. Select option `1`
2. Enter a title (required, 1-200 characters)
3. Enter a description (optional, press Enter to skip)
4. Task is created with a unique ID and "Pending" status

**Example**:
```
Enter your choice (1-6): 1

--- Add New Task ---
Enter task title: Buy groceries
Enter task description (press Enter to skip): Milk, eggs, bread, coffee

✓ Task created successfully!
ID: 1
Title: Buy groceries
Description: Milk, eggs, bread, coffee
Status: Pending
Created: 2025-12-25T14:30:00
```

**Tips**:
- Title cannot be empty
- Description is optional (leave blank if not needed)
- Each task gets a unique ID (starting from 1)

### 2. View Tasks

Display all tasks in a formatted list.

**Steps**:
1. Select option `2`
2. All tasks are displayed with ID, title, description (truncated), status, and creation time

**Example Output**:
```
Enter your choice (1-6): 2

===== All Tasks =====

ID  | Title                  | Description                  | Status    | Created
----|------------------------|------------------------------|-----------|--------------------
1   | Buy groceries          | Milk, eggs, bread, coffee    | Pending   | 2025-12-25T14:30:00
2   | Submit quarterly repo  | ""                           | Completed | 2025-12-25T09:15:30
3   | Plan vacation          | Research destinations, che   | Pending   | 2025-12-25T16:45:12

Total tasks: 3
```

**What You See**:
- **ID**: Unique task identifier (use this for update/delete/toggle)
- **Title**: Full title (up to 200 chars)
- **Description**: Truncated to 50 chars if longer (ends with "...")
- **Status**: "Pending" or "Completed"
- **Created**: ISO 8601 timestamp (YYYY-MM-DDTHH:MM:SS)

**Empty List**:
```
No tasks found. Add your first task!
```

### 3. Update Task

Modify the title or description of an existing task.

**Steps**:
1. Select option `3`
2. Enter the task ID you want to update
3. Enter new title (or press Enter to keep current)
4. Enter new description (or press Enter to keep current)

**Example**:
```
Enter your choice (1-6): 3

--- Update Task ---
Enter task ID: 1
Current Title: Buy groceries
Enter new title (press Enter to keep current): Buy groceries and pharmacy items
Current Description: Milk, eggs, bread, coffee
Enter new description (press Enter to keep current): Milk, eggs, bread, coffee, aspirin, vitamins

✓ Task updated successfully!
```

**Tips**:
- Press Enter without typing to keep the current value
- You can update title only, description only, or both
- Task ID and status cannot be changed via update

**Error Handling**:
- Invalid ID: `Task not found. Please enter a valid ID.`
- Non-numeric ID: `Please enter a valid numeric ID.`

### 4. Delete Task

Permanently remove a task from memory.

**Steps**:
1. Select option `4`
2. Enter the task ID you want to delete
3. Task is immediately removed (no confirmation prompt in Phase 1)

**Example**:
```
Enter your choice (1-6): 4

--- Delete Task ---
Enter task ID: 2

✓ Task deleted successfully!
```

**Important**:
- Deletion is permanent (no undo)
- Deleted task IDs are never reused
- Cannot recover deleted tasks in Phase 1

**Error Handling**:
- Invalid ID: `Task not found. Please enter a valid ID.`

### 5. Toggle Status

Switch a task between "Pending" and "Completed".

**Steps**:
1. Select option `5`
2. Enter the task ID
3. Status is toggled instantly

**Example**:
```
Enter your choice (1-6): 5

--- Toggle Task Status ---
Enter task ID: 1

✓ Task status changed to: Completed
```

**Behavior**:
- Pending → Completed
- Completed → Pending
- Can be toggled unlimited times
- Does not modify task title, description, or creation time

### 6. Exit

Close the application.

**Steps**:
1. Select option `6`
2. Application exits immediately

**Example**:
```
Enter your choice (1-6): 6

Goodbye! All tasks have been cleared from memory.
```

**Warning**: All tasks are lost when you exit (Phase 1 has no file saving).

## Common Workflows

### Quick Task Capture

```
1. Start app: python main.py
2. Add task: Select 1 → Enter title → Skip description
3. Add another: Select 1 → Enter title → Skip description
4. View list: Select 2
5. Exit: Select 6
```

### Task Management Session

```
1. Start app
2. Add several tasks (option 1, repeat as needed)
3. View all tasks (option 2)
4. Mark some complete (option 5, enter ID)
5. Update task details if needed (option 3, enter ID)
6. Delete completed tasks (option 4, enter ID)
7. View final list (option 2)
8. Exit (option 6)
```

## Error Messages

| Error | Meaning | Solution |
|-------|---------|----------|
| `Task not found. Please enter a valid ID.` | ID doesn't exist | Check task list (option 2) for valid IDs |
| `Please enter a valid numeric ID.` | Non-numeric input | Enter a number (1, 2, 3, etc.) |
| `Title cannot be empty. Please enter a title.` | No title provided when creating task | Enter at least one character for title |
| `Invalid choice. Please enter 1-6.` | Menu option out of range | Enter a number between 1 and 6 |

## Limitations (Phase 1)

- **No persistence**: All data lost on exit (Phase 2 will add file saving)
- **No search**: Cannot search by title or description (use "View Tasks" to see all)
- **No sorting**: Tasks displayed in creation order only
- **No categories/tags**: Simple flat list (Phase 6 will add smart categorization)
- **No due dates**: No date-based organization (future phase)
- **Single user**: Not designed for multiple concurrent users

## Tips for Best Experience

1. **Keep sessions short**: Since data isn't saved, use for single work sessions
2. **Use descriptive titles**: Helps when viewing the list
3. **Skip description for quick tasks**: Optional field isn't always needed
4. **Note IDs before operations**: Check list (option 2) before update/delete/toggle
5. **Don't rely on this for long-term storage**: Phase 1 is intentionally minimal

## Troubleshooting

**App won't start**:
- Check Python version: `python --version` (must be 3.13+)
- Run from project root: `cd todo-evolution && python main.py`

**"Module not found" error**:
- Ensure `src/` folder exists with `__init__.py`, `models.py`, `service.py`, `cli.py`

**Crashes on invalid input**:
- This should not happen (error handling built in)
- If it does, report as bug with steps to reproduce

## What's Next?

**Phase 2 Features** (coming soon):
- Save tasks to JSON file
- Load tasks on startup
- Tasks persist between sessions

**Phase 3 Features**:
- REST API for remote access
- Web interface option

See project constitution for full 8-phase roadmap!

## Support

This is a learning project following Spec-Driven Development methodology.

- **Spec**: See `specs/001-in-memory-cli/spec.md`
- **Implementation Plan**: See `specs/001-in-memory-cli/plan.md`
- **Data Model**: See `specs/001-in-memory-cli/data-model.md`

---

**Version**: 1.0 (Phase 1)
**Last Updated**: 2025-12-25
