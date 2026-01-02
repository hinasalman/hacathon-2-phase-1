---
id: 002
title: Phase 1 Implementation Plan
stage: plan
date: 28-12-2025
surface: agent
model: claude-sonnet-4-5-20250929
feature: 001-in-memory-cli
branch: 001-in-memory-cli
user: Hina salman
command: /sp.plan
labels: ["plan", "architecture", "phase-1", "dataclasses", "cli"]
links:
  spec: specs/001-in-memory-cli/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-in-memory-cli/plan.md
  - specs/001-in-memory-cli/data-model.md
  - specs/001-in-memory-cli/quickstart.md
tests:
  - none
---

## Prompt

/sp.plan (User requested planning phase after attempting to skip directly to tasks and plan with Pydantic dependency)

## Response snapshot

Created comprehensive implementation plan for Phase 1 in-memory CLI todo application following Spec-Driven Development methodology and resolving critical specification conflicts.

**Plan Location**: `specs/001-in-memory-cli/plan.md`
**Supporting Docs**: `data-model.md`, `quickstart.md`

**Key Architectural Decisions**:

1. **Critical Conflict Resolution: Pydantic vs Dataclasses**
   - **Problem**: User's informal plans suggested Pydantic, but spec FR-012 requires "no external dependencies"
   - **Resolution**: Use Python 3.13+ `dataclasses` module instead
   - **Rationale**: Provides 80% of Pydantic benefits (type hints, auto-generated methods) with zero dependencies
   - **Migration Path**: Easy upgrade to Pydantic in Phase 4-5 when database complexity justifies it
   - **Constitution Alignment**: Principle #2 "Grow Step by Step - No over-engineering"

2. **Service Layer Pattern**
   - Encapsulates all business logic in `TodoService` class
   - CLI layer handles only user interaction
   - **Phase 2 Hook**: Add `save_to_file()` / `load_from_file()` methods without touching CLI
   - **Phase 3 Hook**: FastAPI endpoints can reuse same service methods

3. **ID Generation Strategy**
   - Sequential integers starting from 1
   - Simpler than UUIDs for Phase 1
   - Counter never resets, IDs never reused (even after delete)
   - **Phase 2 Consideration**: May migrate to UUID for distributed system compatibility

4. **Error Handling Philosophy**
   - Validate at CLI layer (UX) and service layer (integrity)
   - Friendly, specific error messages per spec FR-009
   - No crashes on invalid input (try-except for ValueError on ID parsing)

5. **Display Formatting**
   - Simple text-based table with fixed-width columns
   - Description truncation: 50 chars + "..." (per FR-004)
   - ISO 8601 timestamps (YYYY-MM-DDTHH:MM:SS)

**Project Structure**:
```
src/
├── __init__.py      # Package marker
├── models.py        # Task dataclass
├── service.py       # TodoService (business logic)
├── cli.py           # Menu loop and user interaction
└── utils.py         # Helpers (formatting, validation)

main.py              # Entry point
README.md            # Documentation
```

**Constitution Check Results**:
- ✅ Principle 1 (Specification-First): PASS
- ✅ Principle 2 (Grow Step by Step): PASS
- ✅ Principle 3 (AI Co-Developer): PASS
- ⚠️ Principle 4 (Clean Code + Pydantic): MODIFIED - using dataclasses instead per FR-012
- ✅ Principle 5 (Documentation): PASS
- ✅ Principle 6 (Future-Ready): PASS - service layer abstraction enables Phase 2-8

**Phase 2+ Extension Hooks Documented**:
- Phase 2: File persistence (JSON serialization in service methods)
- Phase 3: REST API (FastAPI endpoints call TodoService)
- Phase 4: Database (migrate dataclass → Pydantic + SQLAlchemy)
- Phase 5: Async (convert methods to async def)
- Phase 6: AI Agent (new AIService calls TodoService)
- Phase 7: Event-driven (publish events in service methods)
- Phase 8: Kubernetes (containerize, external DB)

**Supporting Documents Created**:

1. **data-model.md** (1,500+ words):
   - Complete Task dataclass specification
   - Field definitions with types and constraints
   - State transition diagram (Pending ↔ Completed)
   - Business rules and validation logic
   - Code template with helper methods
   - Phase 2+ migration path (JSON serialization)

2. **quickstart.md** (2,000+ words):
   - User guide for all 6 menu options
   - Step-by-step usage examples
   - Common workflows (quick capture, full session)
   - Error message reference table
   - Troubleshooting guide
   - Phase 1 limitations clearly stated

**Design Decisions with Rationales**:
- **Data Model**: dataclasses (type safety, no dependencies, Pydantic migration path)
- **Service Layer**: TodoService class (SRP, testable, extensible)
- **CLI Pattern**: While loop + numbered menu (simple, familiar, no dependencies)
- **ID Strategy**: Sequential integers (user-friendly, no collision risk)
- **Display**: Text table with f-strings (cross-platform, no libraries)
- **Timestamps**: datetime.now() ISO 8601 (standard, sortable, JSON-serializable)
- **Validation**: CLI + Service layers (defense in depth, service reusability)
- **Error Messages**: Friendly, specific (spec FR-009 compliant)

**Risk Mitigation Strategies**:
- Non-numeric ID input: try-except ValueError → friendly message
- Very long strings: truncation in display function (not model)
- ID re-use after delete: never decrement counter
- Empty task list: check len() before display → friendly message

**Complexity Tracking**:
- No constitution violations requiring justification
- Using *simpler* approach (dataclasses) than originally suggested (Pydantic)
- All choices minimize complexity while meeting spec requirements

**Development Order**:
1. Setup (project structure, empty files)
2. US1 (P1): Add Task - models + service
3. US2 (P1): View Tasks - service + CLI display
4. US3 (P2): Toggle Status
5. US4 (P3): Update Task
6. US5 (P3): Delete Task
7. Polish (error handling, validation, testing)

**Acceptance Criteria Mapped**:
All 9 success criteria from spec (SC-001 through SC-009) addressed in architectural decisions.

**Plan Status**: ✅ Complete
**Constitution Check**: ✅ PASS (with dataclasses resolution documented)
**Phase 0 Research**: ✅ No unknowns (all technical decisions made)
**Phase 1 Design**: ✅ Complete (data-model.md, quickstart.md created)

**Next Command**: `/sp.tasks` to generate detailed implementation task breakdown

## Outcome

- ✅ Impact: Complete architectural design with critical Pydantic conflict resolved, 8 design decisions documented with rationales, Phase 2-8 hooks identified
- 🧪 Tests: Manual testing strategy defined (automated tests deferred to Phase 2)
- 📁 Files: specs/001-in-memory-cli/plan.md (295 lines), data-model.md, quickstart.md
- 🔁 Next prompts: Run `/sp.tasks` for task breakdown, then `/sp.implement` for execution
- 🧠 Reflection: Critical to resolve spec conflicts early in planning phase. User's informal plan had Pydantic (external dep) but spec FR-012 forbids it. Using dataclasses provides 80% benefits with zero deps, aligns with constitution "Grow Step by Step", and enables clean Pydantic migration in Phase 4+. Service layer abstraction is key enabler for Phase 2-8 evolution.

## Evaluation notes (flywheel)

- Failure modes observed: User attempted to skip /sp.clarify and /sp.plan, provided informal plans conflicting with spec (Pydantic vs no-deps requirement)
- Graders run and results (PASS/FAIL): Constitution check - PASS with documented resolution; Spec compliance check - PASS (all FR requirements mapped to architecture)
- Prompt variant (if applicable): Standard /sp.plan workflow after user attempted shortcuts
- Next experiment (smallest change to try): Validate constitution template population process; consider automated conflict detection between constitution and spec
