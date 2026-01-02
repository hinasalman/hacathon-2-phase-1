---
id: 001
title: Phase 1 In-Memory CLI Specification
stage: spec
date: 28-12-2025
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-in-memory-cli
branch: 001-in-memory-cli
user: Hina Salman
command: /sp.specify
labels: ["spec", "phase-1", "cli", "todo-app", "in-memory"]
links:
  spec: specs/001-in-memory-cli/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-in-memory-cli/spec.md
  - specs/001-in-memory-cli/checklists/requirements.md
tests:
  - none
---

## Prompt

Project: Todo Evolution - Phase I (In-Memory CLI Todo App)

Goal: Ek simple command-line todo application banana jo memory mein tasks store kare (no file/database abhi)

Must-have Features (exactly 5):
1. Add new task
   - User title aur description enter kare
   - Har task ko unique auto-generated ID mile (simple integer ya uuid)

2. View/List all tasks
   - Saare tasks list hon with:
     - ID
     - Title
     - Description (shortened if too long)
     - Status (Pending / Completed)
     - Creation date/time (optional but nice)

3. Update task
   - ID se task select karein
   - Title ya description update kar sakein (dono ya ek bhi)

4. Delete task
   - ID daal kar task permanently delete ho

5. Mark task complete/incomplete
   - ID daal kar status toggle ho (Pending ↔ Completed)

Technical Requirements:
- Python 3.13+ only
- No external libraries (sirf standard library use karo abhi)
- Clean project structure:
  src/
    ├── __init__.py
    ├── main.py           # CLI entry point
    ├── models.py         # Task class (dataclass ya simple class)
    ├── service.py        # TodoService class with all logic
    └── cli.py            # Command handling aur user input
- Use OOP: Ek Task class aur TodoService class banao
- Proper error handling (wrong ID pe message)
- User friendly menu (loop with options 1-6: Add, List, Update, Delete, Toggle, Exit)
- Follow clean code: small functions, clear names, type hints if possible

Output Expectations:
- Full working console app
- All changes traceable (har feature ka spec → code)
- Code readable aur future phases ke liye extensible ho

## Response snapshot

Created comprehensive specification for Phase 1 in-memory CLI todo application following Spec-Driven Development principles.

**Branch Created**: `001-in-memory-cli`
**Spec Location**: `specs/001-in-memory-cli/spec.md`

**Specification Summary**:

1. **5 Prioritized User Stories**:
   - P1: Create New Tasks (foundation - enables task capture)
   - P1: View All Tasks (essential for utility - completes input/output cycle)
   - P2: Toggle Complete/Incomplete (core interaction for progress tracking)
   - P3: Update Task Details (quality of life, not critical for MVP)
   - P3: Delete Tasks (housekeeping, not essential)

2. **14 Functional Requirements** (FR-001 to FR-014):
   - Task creation with title (required) and description (optional)
   - Auto-generated sequential integer IDs
   - In-memory storage (no persistence)
   - Display with ID, title, truncated description, status, timestamp
   - Update, delete, and toggle operations with ID validation
   - 6-option menu with continuous loop
   - Python 3.13+ standard library only
   - Clear error messages for invalid operations

3. **9 Success Criteria** (SC-001 to SC-009):
   - Task operations complete quickly (<10 seconds for add)
   - Clear, readable display format
   - Single-interaction status toggles
   - Graceful error handling (no crashes)
   - Independent, reliable feature operation
   - Clean modular code structure for future phases

4. **Edge Cases Identified**:
   - Empty task list handling
   - Invalid ID input validation
   - Long input truncation (>500 chars)
   - Unique ID generation under rapid creation
   - Data loss warning on exit (in-memory limitation)

5. **Clear Boundaries**:
   - **In Scope**: 5 core CLI operations, OOP design, error handling
   - **Out of Scope**: Persistence, search, categories, due dates, GUI, multi-user, undo
   - **Assumptions**: Single user, English only, keyboard interaction, Python 3.13+ available
   - **Dependencies**: Python runtime, terminal access, standard library only

**Validation Results**:
- ✅ All mandatory sections completed
- ✅ No implementation details in requirements
- ✅ Technology-agnostic success criteria
- ✅ Testable, unambiguous requirements
- ✅ No clarification markers needed
- ✅ Ready for `/sp.plan` phase

**Key Design Decisions**:
- Sequential integer IDs (simpler than UUIDs for Phase 1)
- Description truncation at 50 chars in list view (balance detail vs readability)
- Status as simple enum (Pending/Completed)
- ISO 8601 timestamp format (standard, unambiguous)
- 6-option menu (5 operations + exit)

## Outcome

- ✅ Impact: Complete Phase 1 specification created following SDD methodology, ready for architectural planning
- 🧪 Tests: Validation checklist passed all criteria (content quality, completeness, readiness)
- 📁 Files: specs/001-in-memory-cli/spec.md, specs/001-in-memory-cli/checklists/requirements.md
- 🔁 Next prompts: Run `/sp.plan` to create architectural design, then `/sp.tasks` for implementation breakdown
- 🧠 Reflection: Specification balances MVP simplicity with extensibility for future phases (2-8). Prioritization ensures P1 stories deliver immediate value. Technical constraints properly separated from functional requirements.

## Evaluation notes (flywheel)

- Failure modes observed: Initial PowerShell script error due to incorrect parameter syntax (positional vs named), resolved by manual branch creation and spec writing
- Graders run and results (PASS/FAIL): Manual validation against spec quality checklist - PASS (all 16 items)
- Prompt variant (if applicable): Standard /sp.specify workflow with detailed user requirements in mixed English/Urdu
- Next experiment (smallest change to try): Proceed with `/sp.plan` to design architecture following constitution principle "Think About the Future - Leave hooks for next phases"
