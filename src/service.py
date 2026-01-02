"""
Business logic for the Todo application.

This module contains the TodoService class which manages all task operations
including creation, retrieval, updates, deletion, and status toggling.
"""

from datetime import datetime
from typing import Optional, Literal
from src.models import Task
from src.audit_log import AuditLogService


class TodoService:
    """
    Manages all todo task operations.

    This service provides methods for CRUD operations on tasks and maintains
    an in-memory list of tasks. IDs are auto-generated sequentially.

    Attributes:
        _tasks: List of Task objects stored in memory
        _next_id: Counter for generating unique task IDs
    """

    def __init__(self):
        """Initialize the TodoService with empty task list."""
        self._tasks: list[Task] = []
        self._next_id: int = 1
        self.audit_log = AuditLogService()

    def add_task(
        self,
        title: str,
        description: str = "",
        priority: Literal["High", "Medium", "Low"] = "Medium"
    ) -> Task:
        """
        Create a new task and add it to the task list.

        Args:
            title: Task title (1-200 characters, required)
            description: Task description (0-500 characters, optional)
            priority: Task priority level (default: "Medium")

        Returns:
            The newly created Task instance

        Raises:
            ValueError: If title is empty or exceeds length limits
        """
        # Validate title
        title = title.strip()
        if not title:
            raise ValueError("Title cannot be empty")
        if len(title) > 200:
            raise ValueError("Title cannot exceed 200 characters")

        # Validate description
        if description is None:
            description = ""
        if len(description) > 500:
            raise ValueError("Description cannot exceed 500 characters")

        # Create task with auto-generated ID
        now = datetime.now()
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            status="Pending",
            priority=priority,
            created_at=now,
            updated_at=now
        )

        # Add to list and increment counter
        self._tasks.append(task)
        self._next_id += 1

        # Log the operation
        self.audit_log.log_create(task.id, task.title, task.priority, task.description)

        return task

    def get_all_tasks(self) -> list[Task]:
        """
        Retrieve all tasks.

        Returns:
            Copy of the task list to prevent external modification
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Find a task by its ID.

        Args:
            task_id: The unique task identifier

        Returns:
            The Task if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        priority: Optional[Literal["High", "Medium", "Low"]] = None
    ) -> Optional[Task]:
        """
        Update a task's title, description, and/or priority.

        Args:
            task_id: The unique task identifier
            title: New title (None to keep current)
            description: New description (None to keep current)
            priority: New priority (None to keep current)

        Returns:
            The updated Task if found, None otherwise

        Raises:
            ValueError: If title or description exceed length limits
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return None

        # Track changes for audit log
        changed_fields: dict[str, tuple[str, str]] = {}

        # Update title if provided
        if title is not None:
            title = title.strip()
            if not title:
                raise ValueError("Title cannot be empty")
            if len(title) > 200:
                raise ValueError("Title cannot exceed 200 characters")
            if task.title != title:
                changed_fields["title"] = (task.title, title)
                task.title = title

        # Update description if provided
        if description is not None:
            if len(description) > 500:
                raise ValueError("Description cannot exceed 500 characters")
            if task.description != description:
                changed_fields["description"] = (task.description, description)
                task.description = description

        # Update priority if provided
        if priority is not None:
            if task.priority != priority:
                changed_fields["priority"] = (task.priority, priority)
                task.priority = priority

        # Update timestamp and log if anything changed
        if changed_fields:
            task.updated_at = datetime.now()
            self.audit_log.log_update(task.id, task.title, changed_fields)

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The unique task identifier

        Returns:
            True if task was deleted, False if not found
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return False

        # Log before deletion
        self.audit_log.log_delete(task.id, task.title, task.status, task.priority)

        self._tasks.remove(task)
        return True

    def toggle_status(self, task_id: int) -> Optional[Task]:
        """
        Toggle a task's status between Pending and Completed.

        Args:
            task_id: The unique task identifier

        Returns:
            The updated Task if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            return None

        # Store old status for logging
        old_status = task.status

        # Toggle status
        task.status = "Completed" if task.status == "Pending" else "Pending"
        task.updated_at = datetime.now()

        # Log the operation
        self.audit_log.log_toggle_status(task.id, task.title, old_status, task.status)

        return task
