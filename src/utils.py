"""
Utility functions for the Todo application.

This module provides helper functions for formatting, validation,
and display of task information.
"""

from src.models import Task
from src.audit_log import AuditLogEntry
from rich.console import Console
from rich.table import Table
from rich.text import Text

console = Console()


# Error message constants
ERROR_INVALID_ID = "Task not found. Please enter a valid ID."
ERROR_INVALID_NUMERIC = "Please enter a valid numeric ID."
ERROR_EMPTY_TITLE = "Title cannot be empty. Please enter a title."
ERROR_INVALID_CHOICE = "Invalid choice. Please enter 1-6."

# Display formatting constants
COLUMN_WIDTHS = {
    'id': 4,
    'title': 25,
    'description': 52,
    'status': 10,
    'created': 20
}
SEPARATOR = "-" * 115


def format_task_table(tasks: list[Task]) -> None:
    """
    Display a list of tasks as a rich table.

    Args:
        tasks: List of Task objects to display
    """
    if not tasks:
        console.print("\n[yellow]No tasks found. Add your first task![/yellow]")
        return

    # Create table
    table = Table(title="📋 All Tasks", show_header=True, header_style="bold magenta")

    # Add columns
    table.add_column("ID", style="cyan", justify="center", width=4)
    table.add_column("Priority", justify="center", width=8)
    table.add_column("Title", style="white", width=30)
    table.add_column("Description", style="dim", width=40)
    table.add_column("Status", justify="center", width=12)
    table.add_column("Created", style="dim", justify="center", width=19)

    # Add rows
    for task in tasks:
        # Priority with color
        priority_colors = {"High": "red", "Medium": "yellow", "Low": "green"}
        priority_icons = {"High": "🔴", "Medium": "🟡", "Low": "🟢"}
        priority_text = Text(f"{priority_icons[task.priority]} {task.priority}")
        priority_text.stylize(priority_colors[task.priority])

        # Status with color
        status_color = "green" if task.status == "Completed" else "yellow"
        status_icon = "✓" if task.status == "Completed" else "○"
        status_text = Text(f"{status_icon} {task.status}")
        status_text.stylize(status_color)

        # Truncate description
        desc = task.display_description(38)

        # Truncate title if too long
        title = task.title[:28] + "..." if len(task.title) > 28 else task.title

        table.add_row(
            str(task.id),
            priority_text,
            title,
            desc,
            status_text,
            task.format_timestamp()
        )

    console.print("\n")
    console.print(table)
    console.print(f"\n[bold]Total tasks:[/bold] {len(tasks)}\n")


def validate_title_length(title: str) -> bool:
    """
    Validate that title is within acceptable length.

    Args:
        title: The title string to validate

    Returns:
        True if valid, False otherwise
    """
    return 1 <= len(title.strip()) <= 200


def validate_description_length(description: str) -> bool:
    """
    Validate that description is within acceptable length.

    Args:
        description: The description string to validate

    Returns:
        True if valid, False otherwise
    """
    return len(description) <= 500


def format_audit_log_table(logs: list[AuditLogEntry]) -> None:
    """
    Display audit log entries as a rich table.

    Args:
        logs: List of AuditLogEntry objects to display
    """
    if not logs:
        console.print("\n[yellow]No history found. Perform some operations first![/yellow]")
        return

    # Create table
    table = Table(title="📜 Operation History", show_header=True, header_style="bold cyan")

    # Add columns
    table.add_column("ID", style="cyan", justify="center", width=4)
    table.add_column("Timestamp", style="dim", width=19)
    table.add_column("Operation", justify="center", width=14)
    table.add_column("Task ID", style="cyan", justify="center", width=8)
    table.add_column("Task Title", style="white", width=25)
    table.add_column("Details", style="yellow", width=45)

    # Add rows
    for log in logs:
        # Operation with color
        operation_colors = {
            "CREATE": "green",
            "UPDATE": "blue",
            "DELETE": "red",
            "TOGGLE_STATUS": "magenta"
        }
        operation_text = Text(log.operation)
        operation_text.stylize(operation_colors.get(log.operation, "white"))

        # Truncate title and details if too long
        title = log.task_title[:23] + "..." if len(log.task_title) > 23 else log.task_title
        details = log.details[:43] + "..." if len(log.details) > 43 else log.details

        table.add_row(
            str(log.id),
            log.format_timestamp(),
            operation_text,
            str(log.task_id),
            title,
            details
        )

    console.print("\n")
    console.print(table)
    console.print(f"\n[bold]Total operations:[/bold] {len(logs)}\n")
