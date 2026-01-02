"""
Data models for the Todo application.

This module defines the Task dataclass representing a single todo item.
Uses Python 3.13+ dataclasses for clean, type-safe data structures.
"""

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
        priority: Task priority level ("High", "Medium", or "Low")
        created_at: Creation timestamp (immutable)
        updated_at: Last update timestamp
    """
    id: int
    title: str
    description: str
    status: Literal["Pending", "Completed"]
    priority: Literal["High", "Medium", "Low"]
    created_at: datetime
    updated_at: datetime

    def __str__(self) -> str:
        """Human-readable task representation."""
        status_icon = "✓" if self.status == "Completed" else "○"
        priority_icon = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}[self.priority]
        return f"[{self.id}] {status_icon} {priority_icon} {self.title}"

    def display_description(self, max_length: int = 50) -> str:
        """
        Return truncated description for list display.

        Args:
            max_length: Maximum characters to display (default 50)

        Returns:
            Truncated description with "..." if longer than max_length
        """
        if len(self.description) <= max_length:
            return self.description
        return self.description[:max_length] + "..."

    def format_timestamp(self) -> str:
        """
        Return ISO 8601 formatted timestamp.

        Returns:
            Timestamp string in format YYYY-MM-DDTHH:MM:SS
        """
        return self.created_at.strftime("%Y-%m-%dT%H:%M:%S")
