"""
Audit log system for tracking all task operations.

This module provides audit logging functionality to track all operations
performed on tasks including create, update, delete, and status changes.
"""

from dataclasses import dataclass
from datetime import datetime
from typing import Literal, Optional


@dataclass
class AuditLogEntry:
    """
    Represents a single audit log entry.

    Attributes:
        id: Unique sequential identifier
        timestamp: When the operation occurred
        operation: Type of operation performed
        task_id: ID of the task affected
        task_title: Title of the task at the time of operation
        details: Additional operation details (e.g., old value -> new value)
        user: User who performed the operation (default: "CLI User")
    """
    id: int
    timestamp: datetime
    operation: Literal["CREATE", "UPDATE", "DELETE", "TOGGLE_STATUS"]
    task_id: int
    task_title: str
    details: str
    user: str = "CLI User"

    def format_timestamp(self) -> str:
        """Return formatted timestamp string."""
        return self.timestamp.strftime("%Y-%m-%d %H:%M:%S")

    def __str__(self) -> str:
        """Human-readable log entry representation."""
        return f"[{self.format_timestamp()}] {self.operation} - Task #{self.task_id}: {self.task_title} - {self.details}"


class AuditLogService:
    """
    Manages audit log entries.

    This service tracks all operations performed on tasks and maintains
    an in-memory history of changes.

    Attributes:
        _logs: List of AuditLogEntry objects
        _next_id: Counter for generating unique log entry IDs
    """

    def __init__(self):
        """Initialize the AuditLogService with empty log list."""
        self._logs: list[AuditLogEntry] = []
        self._next_id: int = 1

    def log_create(self, task_id: int, task_title: str, priority: str, description: str = "") -> None:
        """
        Log a task creation operation.

        Args:
            task_id: ID of the created task
            task_title: Title of the created task
            priority: Priority level of the task
            description: Task description (optional)
        """
        desc_text = f" with description: '{description[:30]}...'" if description else ""
        details = f"Created with priority: {priority}{desc_text}"
        self._add_entry("CREATE", task_id, task_title, details)

    def log_update(
        self,
        task_id: int,
        task_title: str,
        changed_fields: dict[str, tuple[str, str]]
    ) -> None:
        """
        Log a task update operation.

        Args:
            task_id: ID of the updated task
            task_title: Current title of the task
            changed_fields: Dict of field_name -> (old_value, new_value)
        """
        changes = []
        for field, (old, new) in changed_fields.items():
            if field == "description":
                old_short = old[:20] + "..." if len(old) > 20 else old
                new_short = new[:20] + "..." if len(new) > 20 else new
                changes.append(f"{field}: '{old_short}' → '{new_short}'")
            else:
                changes.append(f"{field}: '{old}' → '{new}'")

        details = ", ".join(changes)
        self._add_entry("UPDATE", task_id, task_title, details)

    def log_delete(self, task_id: int, task_title: str, status: str, priority: str) -> None:
        """
        Log a task deletion operation.

        Args:
            task_id: ID of the deleted task
            task_title: Title of the deleted task
            status: Status of the task at deletion
            priority: Priority of the task at deletion
        """
        details = f"Deleted (was {status}, priority: {priority})"
        self._add_entry("DELETE", task_id, task_title, details)

    def log_toggle_status(self, task_id: int, task_title: str, old_status: str, new_status: str) -> None:
        """
        Log a task status toggle operation.

        Args:
            task_id: ID of the task
            task_title: Title of the task
            old_status: Previous status
            new_status: New status
        """
        details = f"Status changed: {old_status} → {new_status}"
        self._add_entry("TOGGLE_STATUS", task_id, task_title, details)

    def get_all_logs(self) -> list[AuditLogEntry]:
        """
        Retrieve all audit log entries.

        Returns:
            Copy of the log list to prevent external modification
        """
        return self._logs.copy()

    def get_logs_for_task(self, task_id: int) -> list[AuditLogEntry]:
        """
        Retrieve all log entries for a specific task.

        Args:
            task_id: The task ID to filter by

        Returns:
            List of log entries for the specified task
        """
        return [log for log in self._logs if log.task_id == task_id]

    def get_recent_logs(self, limit: int = 10) -> list[AuditLogEntry]:
        """
        Retrieve the most recent log entries.

        Args:
            limit: Maximum number of entries to return (default 10)

        Returns:
            List of recent log entries, newest first
        """
        return self._logs[-limit:][::-1]

    def _add_entry(
        self,
        operation: Literal["CREATE", "UPDATE", "DELETE", "TOGGLE_STATUS"],
        task_id: int,
        task_title: str,
        details: str
    ) -> None:
        """
        Add a new entry to the audit log.

        Args:
            operation: Type of operation
            task_id: ID of affected task
            task_title: Title of affected task
            details: Operation details
        """
        entry = AuditLogEntry(
            id=self._next_id,
            timestamp=datetime.now(),
            operation=operation,
            task_id=task_id,
            task_title=task_title,
            details=details
        )
        self._logs.append(entry)
        self._next_id += 1
