# Data Model: In-Memory CLI Todo Application

**Feature**: 001-in-memory-cli | **Date**: 2025-12-25

## Overview

Phase 1 uses a single entity (Task) stored in an in-memory Python list. No database, no relationships, no foreign keys. Simple and minimal.

## Entities

### Task

Represents a single todo item with title, description, completion status, and metadata.

**Python Implementation**: `dataclass` (Python 3.13+ standard library)

**Attributes**:

| Field | Type | Required | Constraints | Description |
|-------|------|----------|-------------|-------------|
| `id` | `int` | Yes | Unique, auto-generated, >=1 | Sequential integer identifier, assigned by TodoService |
| `title` | `str` | Yes | 1-200 characters, non-empty | Short description of the task |
| `description` | `str` | No | 0-500 characters | Detailed information about the task (empty string if not provided) |
| `status` | `str` | Yes | "Pending" or "Completed" | Current completion state of the task |
| `created_at` | `datetime` | Yes | Auto-generated on creation | Timestamp when task was created (timezone-naive, local time) |

**Validation Rules**:
- `title`: Cannot be empty string, max 200 chars (enforced at CLI and service layer)
- `description`: Optional, max 500 chars (empty string = no description)
- `status`: Literal type restricted to "Pending" | "Completed" (enforced at service layer)
- `id`: Managed by TodoService, never set by user
- `created_at`: Set once at creation, immutable

**State Transitions**:

```
           [Create Task]
                ↓
          ┌───────────┐
          │  Pending  │ ←──────┐
          └───────────┘        │
                ↓              │
         [Toggle Status]       │
                ↓              │
          ┌───────────┐        │
          │ Completed │ ───────┘
          └───────────┘
         [Toggle Status]

           [Delete Task]
                ↓
          (Removed from memory)
```

**Business Rules**:
1. Task IDs are never reused, even after deletion
2. Status can be toggled infinitely (Pending ↔ Completed)
3. Title and description can be updated at any time
4. `created_at` timestamp never changes after creation
5. Tasks exist only in memory - all lost on application exit

## Storage Implementation

**Phase 1**: Python `list` (in-memory)

```python
# In TodoService class
self._tasks: list[Task] = []
self._next_id: int = 1
```

**Operations**:
- **Create**: Append Task to list, increment `_next_id`
- **Read**: Iterate list, return copy
- **Update**: Find by ID in list, modify in place
- **Delete**: Remove from list by ID
- **Search**: Linear search O(n) - acceptable for Phase 1 scale

**Phase 2 Migration Path**:
- Serialize list to JSON file: `json.dump([task.__dict__ for task in tasks])`
- Deserialize on load: `[Task(**data) for data in json.load()]`
- No code changes needed in Task dataclass

## Example Task Instances

**Newly Created Task**:
```python
Task(
    id=1,
    title="Buy groceries",
    description="Milk, eggs, bread, coffee",
    status="Pending",
    created_at=datetime(2025, 12, 25, 14, 30, 0)
)
```

**Completed Task**:
```python
Task(
    id=2,
    title="Submit quarterly report",
    description="",
    status="Completed",
    created_at=datetime(2025, 12, 25, 9, 15, 30)
)
```

**Task with Long Description (stored full, truncated on display)**:
```python
Task(
    id=3,
    title="Plan vacation",
    description="Research destinations, check flight prices, book hotel, plan itinerary, notify team about time off, set up auto-reply email",
    status="Pending",
    created_at=datetime(2025, 12, 25, 16, 45, 12)
)
```

## Code Template

**File**: `src/models.py`

```python
from dataclasses import dataclass
from datetime import datetime
from typing import Literal

@dataclass
class Task:
    """
    Represents a single todo task.

    Attributes:
        id: Unique sequential identifier (managed by TodoService)
        title: Short task description (1-200 chars, required)
        description: Detailed task information (0-500 chars, optional)
        status: Task completion state ("Pending" or "Completed")
        created_at: Creation timestamp (immutable)
    """
    id: int
    title: str
    description: str
    status: Literal["Pending", "Completed"]
    created_at: datetime

    def __str__(self) -> str:
        """Human-readable task representation."""
        status_icon = "✓" if self.status == "Completed" else "○"
        return f"[{self.id}] {status_icon} {self.title}"

    def display_description(self, max_length: int = 50) -> str:
        """Return truncated description for list display."""
        if len(self.description) <= max_length:
            return self.description
        return self.description[:max_length] + "..."

    def format_timestamp(self) -> str:
        """Return ISO 8601 formatted timestamp."""
        return self.created_at.strftime("%Y-%m-%dT%H:%M:%S")
```

## Data Flow

```
User Input (CLI)
      ↓
   Validation
      ↓
TodoService.add_task(title, desc)
      ↓
  Create Task Instance
  (id=_next_id, status="Pending", created_at=now())
      ↓
  Append to _tasks list
      ↓
  Return Task to CLI
      ↓
  Display confirmation
```

## Constraints & Limitations

**Phase 1 Limitations**:
- No persistence (data lost on exit)
- No relationships (single entity only)
- No indexing (linear search for all operations)
- No pagination (all tasks displayed at once)
- No concurrent access protection (single-user, single-process)

**Acceptable for Phase 1 Because**:
- Small data volume expected (dozens of tasks, not thousands)
- In-memory operations are instant (<1ms)
- Single user = no race conditions
- Constitution principle: "Grow Step by Step - No over-engineering"

**Phase 2+ Enhancements**:
- Add `updated_at` timestamp field
- Add `priority` field (Low/Medium/High)
- Add `due_date` field (optional datetime)
- Add `tags` field (list of strings)
- Change `id` to UUID for distributed system compatibility
