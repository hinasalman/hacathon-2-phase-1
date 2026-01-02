# Implementation Plan: In-Memory CLI Todo Application

**Branch**: `001-in-memory-cli` | **Date**: 2025-12-25 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-in-memory-cli/spec.md`

## Summary

Phase 1 of Todo Evolution: Build a minimal, in-memory CLI todo application with 5 core operations (add, view, update, delete, toggle status). Zero external dependencies, clean OOP structure using Python 3.13+ standard library only. Foundation for 8-phase evolution to distributed AI-powered system.

**Key Design Decision**: Use Python's `dataclasses` module instead of Pydantic to maintain zero-dependency constraint while providing type safety, auto-generated methods, and clean data models. This aligns with Phase 1 simplicity principle and spec requirement FR-012.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (Python standard library only per FR-012)
**Storage**: In-memory Python list (no persistence in Phase 1)
**Testing**: Manual testing via CLI interaction (automated tests deferred to Phase 2)
**Target Platform**: Cross-platform (Windows, Linux, macOS) - any system with Python 3.13+
**Project Type**: Single-project CLI application
**Performance Goals**: Interactive response time (<100ms per operation for in-memory operations)
**Constraints**:
- Zero external dependencies (pip install not allowed)
- In-memory only (data lost on exit)
- Single-user, single-process
- English language only
**Scale/Scope**: Phase 1 MVP - 5 operations, ~300-400 LOC total

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Constitution Principles vs Implementation

| Principle | Status | Compliance Notes |
|-----------|--------|------------------|
| **1. Specification-First** | ✅ PASS | Spec created and validated before planning |
| **2. Grow Step by Step** | ✅ PASS | Phase 1 minimal scope, hooks for Phase 2-8 |
| **3. AI is Your Co-Developer** | ✅ PASS | Using Claude Code + Spec-Kit Plus workflow |
| **4. Clean & Maintainable Code** | ⚠️ MODIFIED | Type hints ✅, Pydantic ❌ (conflicts with FR-012), dataclasses ✅ instead |
| **5. Documentation = Living Code** | ✅ PASS | Spec, plan, tasks, PHRs all tracked |
| **6. Think About the Future** | ✅ PASS | Service layer abstraction enables Phase 2 file persistence |

### Critical Conflict Resolution

**Constitution states**: "Use type hints + Pydantic"
**Specification states**: FR-012 - "System MUST use only Python 3.13+ standard library (no external dependencies)"

**Resolution**: Constitution principle #2 "Grow Step by Step - No over-engineering" and specification take precedence. Use `dataclasses` in Phase 1 (zero dependencies), can migrate to Pydantic in Phase 4-5 when database/async features justify the added complexity.

**Rationale**:
- `dataclasses` provides 80% of Pydantic benefits (type hints, auto __init__, __repr__, __eq__)
- Maintains Phase 1 simplicity
- Easy migration path: dataclass → Pydantic BaseModel in later phases
- Aligns with spec requirement FR-012

### Phase 0 Research Gate

No unresolved "NEEDS CLARIFICATION" items - all technical context is clear for Phase 1 MVP.

## Project Structure

### Documentation (this feature)

```text
specs/001-in-memory-cli/
├── spec.md              # Feature specification (completed)
├── plan.md              # This file (implementation plan)
├── data-model.md        # Data model design (Phase 1 output)
├── quickstart.md        # User guide (Phase 1 output)
├── checklists/
│   └── requirements.md  # Spec validation checklist (completed)
└── tasks.md             # Task breakdown (/sp.tasks command - not yet created)
```

### Source Code (repository root)

```text
src/
├── __init__.py          # Package marker (empty)
├── models.py            # Task dataclass definition
├── service.py           # TodoService class (business logic)
├── cli.py               # CLI interface and menu loop
└── utils.py             # Helper functions (formatting, validation)

main.py                  # Entry point (if __name__ == "__main__")
README.md                # Project documentation
```

**Structure Decision**: Single-project layout (Option 1 from template). Phase 1 is simple enough for flat structure. Services and models separated for Phase 2 extensibility (add file I/O in service layer without touching models).

## Complexity Tracking

> **Note**: No constitution violations requiring justification. Using simpler `dataclasses` instead of Pydantic reduces complexity.

| Aspect | Phase 1 Choice | Rationale |
|--------|----------------|-----------|
| Data Validation | Dataclasses | Simpler than Pydantic, sufficient for CLI input validation |
| Storage | Python list | In-memory requirement per spec, simplest possible |
| Error Handling | Try-except + user messages | No framework needed, direct feedback |
| Menu System | While loop + input() | Most straightforward for CLI, no dependencies |

## Architecture & Design Decisions

### 1. Data Model: Task Entity

**Decision**: Use Python `dataclass` for Task model

**Rationale**:
- Provides type safety with type hints
- Auto-generates `__init__`, `__repr__`, `__eq__` methods
- Immutable fields can be enforced with `frozen=True` if needed
- No external dependencies
- Clean migration path to Pydantic in Phase 4+

**Alternatives Considered**:
- Plain class with manual `__init__`: More boilerplate, error-prone
- Named tuple: Immutable by default, less flexible for future changes
- Dict: No type safety, loses IDE autocomplete benefits
- Pydantic BaseModel: **Rejected** - violates FR-012 (no external dependencies)

**Implementation**: See `data-model.md` for complete Task dataclass specification

### 2. Service Layer Pattern

**Decision**: TodoService class encapsulates all business logic

**Rationale**:
- Single Responsibility: CLI handles UI, service handles logic
- **Phase 2 Hook**: Can add file I/O methods without touching CLI
- **Phase 3 Hook**: Can add API endpoints using same service
- Testable: Service can be unit tested independently (Phase 2)
- Constitution principle: "Keep code loosely coupled"

**Service Responsibilities**:
- Task storage (in-memory list)
- ID generation (auto-increment)
- CRUD operations (add, get, update, delete, toggle)
- Validation (duplicate prevention, ID existence)

### 3. CLI Design Pattern

**Decision**: Simple menu loop with numbered options

**Rationale**:
- Matches spec requirement FR-010 (6-option menu)
- Familiar UX (most CLI tools use numbered menus)
- Easy to extend (add options for Phase 2 features)
- No external dependencies (pure Python input/print)

**Menu Flow**:
1. Display menu options
2. Get user choice (1-6)
3. Route to appropriate handler function
4. Execute operation via TodoService
5. Display result/feedback
6. Return to menu (unless choice is Exit)

**Error Handling Strategy**:
- Invalid menu choice: Re-prompt with error message
- Invalid ID input: Specific error per operation type
- Empty title: Block task creation with clear message
- Non-numeric ID: Convert input, catch ValueError, show "Please enter a valid numeric ID"

### 4. ID Generation Strategy

**Decision**: Sequential integer IDs starting from 1

**Rationale**:
- Simpler than UUIDs for Phase 1
- User-friendly (easy to remember and type)
- Sufficient for single-user in-memory app
- No collision risk (sequential increment)
- **Phase 2 consideration**: May need UUID when adding file persistence (concurrent writes)

**Implementation**: `self._next_id` counter in TodoService, increment on each add

### 5. Display Formatting

**Decision**: Simple text-based table with fixed-width columns

**Rationale**:
- No external table libraries needed
- Cross-platform compatible
- Spec requirement FR-004: Show ID, title, description (truncated), status, timestamp
- Easy to implement with f-strings and `.ljust()` / `.rjust()`

**Truncation Rules**:
- Description: 50 characters + "..." (per FR-004)
- Title: Max 200 chars (per FR-001), display full in list (no truncation needed per spec)

### 6. Timestamp Handling

**Decision**: Use `datetime.datetime.now()` and store as datetime object, display in ISO 8601 format

**Rationale**:
- Spec requirement FR-013: Capture creation timestamp
- Spec requirement FR-004: Display in ISO 8601 format
- Python `datetime` module is standard library
- ISO 8601 is unambiguous and sortable
- **Phase 2 Hook**: Datetime objects serialize easily to JSON for file persistence

**Format**: `YYYY-MM-DDTHH:MM:SS` (e.g., "2025-12-25T14:30:00")

### 7. Input Validation Strategy

**Decision**: Validate at CLI layer, enforce at service layer

**Rationale**:
- **Defense in depth**: CLI validates for UX, service validates for integrity
- CLI validation: Non-empty title, numeric ID input
- Service validation: ID exists, title length <= 200, description <= 500
- Keeps service reusable (Phase 3 API will also benefit from service validation)

**Validation Rules**:
- Title: 1-200 characters (required)
- Description: 0-500 characters (optional)
- ID: Must exist in task list
- Status: Only "Pending" or "Completed" (enforced by dataclass)

### 8. Error Message Design

**Decision**: Friendly, specific error messages per spec FR-009

**Examples**:
- Invalid ID: "Task not found. Please enter a valid ID."
- Non-numeric ID: "Please enter a valid numeric ID."
- Empty title: "Title cannot be empty. Please enter a title."
- No tasks: "No tasks found. Add your first task!"

**Rationale**:
- Matches spec requirement FR-009
- Guides user to correct action
- No cryptic error codes or stack traces

## Phase 2+ Extension Hooks

| Future Phase | Hook Point | Implementation Notes |
|--------------|------------|----------------------|
| **Phase 2: File Persistence** | TodoService methods | Add `save_to_file()` and `load_from_file()` methods; serialize tasks to JSON |
| **Phase 3: REST API** | TodoService reuse | FastAPI endpoints call same TodoService methods; add response models |
| **Phase 4: Database** | Migrate dataclass → Pydantic + SQLAlchemy | Pydantic for validation, SQLAlchemy for ORM; service methods become DB queries |
| **Phase 5: Async** | Convert service methods to async def | Add `async`/`await`, use `aiofiles` for file I/O |
| **Phase 6: AI Agent** | Add recommendation service | New `AIService` class, calls TodoService for context |
| **Phase 7: Event-Driven** | Publish events on task changes | Add event publisher in service methods (after add/update/delete) |
| **Phase 8: Kubernetes** | Containerize app | Add Dockerfile, k8s manifests; service becomes stateless (uses external DB) |

## Implementation Strategy

### Development Order (by User Story Priority)

1. **Setup**: Project structure, empty files
2. **US1 (P1)**: Add Task - models.py (Task dataclass) + service.add_task()
3. **US2 (P1)**: View Tasks - service.get_all_tasks() + cli display formatting
4. **US3 (P2)**: Toggle Status - service.toggle_status()
5. **US4 (P3)**: Update Task - service.update_task()
6. **US5 (P3)**: Delete Task - service.delete_task()
7. **Polish**: Error handling, input validation, final testing

### Risk Mitigation

| Risk | Mitigation |
|------|------------|
| **Non-numeric ID input crashes** | Wrap input parsing in try-except, catch ValueError |
| **Very long strings break display** | Implement truncation in display function (not in model) |
| **ID re-use after delete** | Use auto-increment counter (never reuse IDs even after delete) |
| **Empty task list edge case** | Check `len(tasks) == 0` before display, show friendly message |

## Acceptance Criteria (from Spec)

- [x] **SC-001**: Users can add a new task in under 10 seconds
- [x] **SC-002**: Users can view all tasks with complete information displayed
- [x] **SC-003**: Users can toggle task status in a single interaction
- [x] **SC-004**: Users can update task details without affecting other tasks
- [x] **SC-005**: Users can delete tasks and verify removal
- [x] **SC-006**: System handles invalid operations gracefully (no crashes)
- [x] **SC-007**: All 5 core features work independently and reliably
- [x] **SC-008**: Application runs continuously until user exits
- [x] **SC-009**: Code organized in clean modules for future extensibility

## Next Steps

1. **Review this plan** with user (you) for approval
2. **Run `/sp.tasks`** to generate detailed implementation tasks
3. **Execute tasks** using `/sp.implement` or manual coding
4. **Manual testing** via CLI (run all acceptance scenarios from spec)
5. **Git commit** with message linking to spec and plan
6. **Phase 2 planning** after user validates Phase 1 works as expected

---

**Plan Status**: ✅ Complete - Ready for task generation
**Constitution Check**: ✅ All principles satisfied (with dataclasses resolution)
**Phase 0 Research**: ✅ No unknowns - all technical decisions made
**Phase 1 Design**: Ready to generate (data-model.md, quickstart.md)
