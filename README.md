# Todo Evolution - Phase 1: In-Memory CLI (Advanced)

An advanced command-line todo list manager with rich terminal UI, priority management, and operation history tracking. This is Phase 1 of an 8-phase evolution towards a distributed, AI-powered task management system.

## 🎯 Project Vision

Build a todo app that starts as a tiny console program and grows into a full distributed, event-driven, AI-powered system running on Kubernetes.

**8-Phase Roadmap**:
1. **In-memory CLI** (Current Phase) ✅
2. File save/load
3. Simple REST API
4. Database (SQLAlchemy)
5. Async FastAPI + background tasks
6. AI Agent (smart suggestions/reminders)
7. Event-driven (Redis/Kafka)
8. Kubernetes + distributed deployment

## ✨ Phase 1 Features (Advanced)

### Core Task Management
- ✅ Add tasks with title, description, and priority
- ✅ View all tasks in beautiful colored tables
- ✅ Update task title, description, and/or priority
- ✅ Delete tasks permanently
- ✅ Toggle task status (Pending ↔ Completed)

### Advanced Features
- ✅ **Task Priority System** - High (🔴), Medium (🟡), Low (🟢)
- ✅ **Rich Terminal UI** - Colored tables with beautiful formatting using the `rich` library
- ✅ **Operation History Tracking** - Complete audit log of all operations
- ✅ **Filtering** - Filter tasks by status (Pending/Completed) or priority
- ✅ **History Viewer** - View all operations, recent history, or history for specific tasks
- ✅ **Enhanced Display** - Icons, colors, and improved readability

## 🚀 Quick Start

### Prerequisites

- Python 3.13 or higher
- Terminal/Command Prompt with color support
- pip (Python package manager)

### Installation

```bash
# Clone or download the project
cd "phase 01 todo list"

# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

### Dependencies

- **rich** (>=13.7.0) - For beautiful terminal tables and colored output

## 📖 Usage

### Main Menu

When you start the application, you'll see a menu with 7 options:

```
========================================
  📋 Todo List Manager
========================================
1. ➕ Add Task
2. 📋 View Tasks (with filters)
3. ✏️  Update Task
4. 🗑️  Delete Task
5. ✓  Toggle Status (Complete/Incomplete)
6. 📜 View History
7. 🚪 Exit
========================================
```

### Examples

**Add a task with priority**:
```
Enter your choice (1-7): 1

--- Add New Task ---
Enter task title: Buy groceries
Enter task description (press Enter to skip): Milk, eggs, bread, coffee

Select Priority:
  1. 🔴 High
  2. 🟡 Medium (default)
  3. 🟢 Low
Enter choice (1-3, or press Enter for Medium): 1

[OK] Task created successfully!
ID: 1
Title: Buy groceries
Description: Milk, eggs, bread, coffee
Priority: High
Status: Pending
Created: 2025-12-31T14:30:00
```

**View tasks with filtering**:
```
Enter your choice (1-7): 2

Filter options:
  1. Show all tasks
  2. Filter by status (Pending/Completed)
  3. Filter by priority (High/Medium/Low)
Enter choice (1-3, or press Enter for all): 3

Filter by priority:
  1. 🔴 High
  2. 🟡 Medium
  3. 🟢 Low
Enter choice (1-3): 1

                        📋 All Tasks
┏━━━━┳━━━━━━━━━━┳━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃ ID ┃ Priority ┃ Title          ┃ Description    ┃ Status     ┃ Created             ┃
┡━━━━╇━━━━━━━━━━╇━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ 1  │ 🔴 High  │ Buy groceries  │ Milk, eggs...  │ ○ Pending  │ 2025-12-31T14:30:00 │
└────┴──────────┴────────────────┴────────────────┴────────────┴─────────────────────┘

Total tasks: 1
```

**Update task with priority**:
```
Enter your choice (1-7): 3

--- Update Task ---
Enter task ID: 1
Current Title: Buy groceries
Enter new title (press Enter to keep current): Buy groceries and pharmacy items
Current Description: Milk, eggs, bread, coffee
Enter new description (press Enter to keep current): Milk, eggs, bread, coffee, aspirin
Current Priority: High
Update priority? (y/n, or press Enter to keep current): y

Select Priority:
  1. 🔴 High
  2. 🟡 Medium (default)
  3. 🟢 Low
Enter choice (1-3, or press Enter for Medium): 2

[OK] Task updated successfully!
```

**View operation history**:
```
Enter your choice (1-7): 6

--- View Operation History ---
1. View all history
2. View recent history (last 10)
3. View history for specific task
Enter choice (1-3): 2

                              📜 Operation History
┏━━━━┳━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━┓
┃ ID ┃ Timestamp           ┃ Operation    ┃ Task ID ┃ Task Title    ┃ Details           ┃
┡━━━━╇━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━┩
│ 3  │ 2025-12-31 14:35:20 │ UPDATE       │ 1       │ Buy groceries │ priority: High... │
│ 2  │ 2025-12-31 14:32:15 │ TOGGLE_ST... │ 1       │ Buy groceries │ Status changed... │
│ 1  │ 2025-12-31 14:30:00 │ CREATE       │ 1       │ Buy groceries │ Created with...   │
└────┴─────────────────────┴──────────────┴─────────┴───────────────┴───────────────────┘

Total operations: 3
```

## ⚠️ Important Limitations (Phase 1)

- **No persistence**: All data (tasks and history) is lost when you exit the application
- **In-memory only**: Nothing is saved to file or database
- **Single user**: Not designed for concurrent access
- **No task search**: Cannot search tasks by keyword (filtering by priority/status available)

These limitations are intentional for Phase 1. Future phases will add file persistence, REST API, database, and more!

## 🏗️ Project Structure

```
.
├── src/
│   ├── __init__.py      # Package initialization
│   ├── models.py        # Task dataclass definition
│   ├── audit_log.py     # Audit log system for operation tracking
│   ├── service.py       # TodoService (business logic with audit logging)
│   ├── cli.py           # CLI handlers and menu (with rich UI)
│   └── utils.py         # Formatting, validation, and display helpers
├── main.py              # Application entry point
├── requirements.txt     # Python dependencies (rich library)
├── README.md            # This file
└── .gitignore          # Git ignore patterns
```

## 🛠️ Technical Details

- **Language**: Python 3.13+
- **Dependencies**: rich library (beautiful terminal output)
- **Architecture**: Service layer pattern with clean separation of concerns
- **Data Model**: Dataclasses for type-safe Task and AuditLogEntry representation
- **Storage**: In-memory Python lists (no database)
- **Audit System**: Complete operation history tracking with timestamps
- **UI Framework**: Rich library for colored tables, formatted text, and enhanced UX
- **Testing**: Manual testing via CLI (automated tests in Phase 2)

## 📋 Development Methodology

This project follows **Spec-Driven Development (SDD)** methodology:

1. ✅ **Specification** (`specs/001-in-memory-cli/spec.md`) - What users need
2. ✅ **Planning** (`specs/001-in-memory-cli/plan.md`) - How to architect it
3. ✅ **Tasks** (`specs/001-in-memory-cli/tasks.md`) - Step-by-step implementation
4. ✅ **Implementation** - Build following the plan
5. ⏸️ **Validation** - Test against acceptance criteria

All design documents are in the `specs/001-in-memory-cli/` directory.

## 🧪 Testing

### Manual Test Scenarios

1. **Add Task Test**:
   - Add task with title, description, and High priority → Verify creation
   - Add task with title only (skip description, default Medium) → Verify defaults
   - Try to add task with empty title → Verify error message
   - Verify task appears with correct priority icon (🔴/🟡/🟢)

2. **View Tasks Test**:
   - View with no tasks → Verify "No tasks found" message
   - Add 5 tasks with different priorities → View all → Verify all displayed in rich table
   - Filter by High priority → Verify only High priority tasks shown
   - Filter by Pending status → Verify only Pending tasks shown
   - Verify colored table with proper icons and formatting

3. **Toggle Status Test**:
   - Add task (Pending) → Toggle → Verify Completed with ✓ icon
   - Toggle again → Verify back to Pending with ○ icon
   - Verify operation logged in history
   - Try invalid ID → Verify error message

4. **Update Task Test**:
   - Update title only → Verify description and priority unchanged
   - Update priority only → Verify title and description unchanged
   - Update all fields → Verify all changed
   - Press Enter for fields → Verify kept current
   - Verify changes logged in audit history

5. **Delete Task Test**:
   - Add 3 tasks → Delete middle one → Verify only that one removed
   - Verify deletion logged in history
   - Try to delete already deleted ID → Verify error message

6. **History Test**:
   - Perform various operations → View all history → Verify all logged
   - View recent history (last 10) → Verify only recent operations
   - View history for specific task → Verify only that task's operations
   - Verify history table shows operation type, timestamp, and details

## 🚧 Roadmap

### Phase 2: File Persistence (Next)
- Save tasks and history to JSON file
- Load data on startup
- Data persists between sessions
- Export history to CSV/JSON

### Phase 3: REST API
- FastAPI endpoints for task operations
- Web-based access
- API documentation

### Phase 4-8: Advanced Features
- Database integration
- Async operations
- AI-powered suggestions
- Event-driven architecture
- Kubernetes deployment

## 📝 Contributing

This is a learning project following the Spec-Driven Development methodology. Each phase is fully documented with:

- Specification (user requirements)
- Implementation plan (architecture decisions)
- Task breakdown (step-by-step)
- Prompt history records (development trace)

See `specs/` and `history/` directories for complete documentation.

## 📄 License

This is an educational project. Feel free to use and modify as needed.

## 🙏 Acknowledgments

- Built following **Spec-Driven Development (SDD)** methodology
- Developed with **Claude Code + Spec-Kit Plus** as AI co-developer
- Architect: Hina salman
- Date: December 28, 2025

---

**Current Status**: ✅ Phase 1 Complete (Advanced Version)

**New Features in Advanced Version**:
- ✅ Task priority system (High/Medium/Low)
- ✅ Rich terminal UI with colors and icons
- ✅ Complete operation history tracking
- ✅ Filter tasks by status and priority
- ✅ View operation history (all/recent/per-task)

**Next**: Run `/sp.specify` for Phase 2 planning (File Persistence)
"# Hackathone-02-phase-01-todo-list" 
"# Hackathone-02-phase-01-todo-list" 
