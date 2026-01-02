"""
Command-line interface for the Todo application.

This module handles all user interaction including menu display,
input prompts, and command routing.
"""

from typing import Literal
from src.service import TodoService
from src.utils import (
    format_task_table,
    format_audit_log_table,
    console,
    ERROR_INVALID_ID,
    ERROR_INVALID_NUMERIC,
    ERROR_EMPTY_TITLE,
    ERROR_INVALID_CHOICE
)


def get_priority_input() -> Literal["High", "Medium", "Low"]:
    """
    Prompt user to select a priority level.

    Returns:
        Selected priority level
    """
    console.print("\n[bold]Select Priority:[/bold]")
    console.print("  1. 🔴 High")
    console.print("  2. 🟡 Medium (default)")
    console.print("  3. 🟢 Low")

    try:
        choice = input("Enter choice (1-3, or press Enter for Medium): ").strip()
        if not choice:
            return "Medium"
        choice_num = int(choice)
        if choice_num == 1:
            return "High"
        elif choice_num == 2:
            return "Medium"
        elif choice_num == 3:
            return "Low"
        else:
            console.print("[yellow]Invalid choice, defaulting to Medium[/yellow]")
            return "Medium"
    except ValueError:
        console.print("[yellow]Invalid input, defaulting to Medium[/yellow]")
        return "Medium"


def handle_add_task(service: TodoService) -> None:
    """
    Handle the 'Add Task' command.

    Prompts user for title, description, and priority, creates task via service,
    and displays confirmation.

    Args:
        service: TodoService instance
    """
    console.print("\n[bold cyan]--- Add New Task ---[/bold cyan]")

    # Get title
    title = input("Enter task title: ").strip()
    if not title:
        console.print(f"[red][ERROR] {ERROR_EMPTY_TITLE}[/red]")
        return

    # Get description (optional)
    description = input("Enter task description (press Enter to skip): ").strip()

    # Get priority
    priority = get_priority_input()

    try:
        task = service.add_task(title, description, priority)
        console.print(f"\n[green][OK] Task created successfully![/green]")
        console.print(f"[bold]ID:[/bold] {task.id}")
        console.print(f"[bold]Title:[/bold] {task.title}")
        console.print(f"[bold]Description:[/bold] {task.description or '(none)'}")
        console.print(f"[bold]Priority:[/bold] {task.priority}")
        console.print(f"[bold]Status:[/bold] {task.status}")
        console.print(f"[bold]Created:[/bold] {task.format_timestamp()}")
    except ValueError as e:
        console.print(f"[red][ERROR] {e}[/red]")


def handle_view_tasks(service: TodoService) -> None:
    """
    Handle the 'View Tasks' command.

    Retrieves all tasks from service and displays them in a formatted table.
    Optionally filter by status or priority.

    Args:
        service: TodoService instance
    """
    tasks = service.get_all_tasks()

    if not tasks:
        console.print("\n[yellow]No tasks found. Add your first task![/yellow]")
        return

    # Ask if user wants to filter
    console.print("\n[bold]Filter options:[/bold]")
    console.print("  1. Show all tasks")
    console.print("  2. Filter by status (Pending/Completed)")
    console.print("  3. Filter by priority (High/Medium/Low)")

    try:
        filter_choice = input("Enter choice (1-3, or press Enter for all): ").strip()

        if filter_choice == "2":
            # Filter by status
            console.print("\nFilter by status:")
            console.print("  1. Pending")
            console.print("  2. Completed")
            status_choice = input("Enter choice (1-2): ").strip()

            if status_choice == "1":
                tasks = [t for t in tasks if t.status == "Pending"]
            elif status_choice == "2":
                tasks = [t for t in tasks if t.status == "Completed"]

        elif filter_choice == "3":
            # Filter by priority
            console.print("\nFilter by priority:")
            console.print("  1. 🔴 High")
            console.print("  2. 🟡 Medium")
            console.print("  3. 🟢 Low")
            priority_choice = input("Enter choice (1-3): ").strip()

            if priority_choice == "1":
                tasks = [t for t in tasks if t.priority == "High"]
            elif priority_choice == "2":
                tasks = [t for t in tasks if t.priority == "Medium"]
            elif priority_choice == "3":
                tasks = [t for t in tasks if t.priority == "Low"]

    except ValueError:
        pass

    format_task_table(tasks)


def handle_update_task(service: TodoService) -> None:
    """
    Handle the 'Update Task' command.

    Prompts user for task ID and new values, updates task via service.

    Args:
        service: TodoService instance
    """
    console.print("\n[bold cyan]--- Update Task ---[/bold cyan]")

    # Get task ID
    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        console.print(f"[red][ERROR] {ERROR_INVALID_NUMERIC}[/red]")
        return

    # Check if task exists
    task = service.get_task_by_id(task_id)
    if task is None:
        console.print(f"[red][ERROR] {ERROR_INVALID_ID}[/red]")
        return

    # Show current values and get new ones
    console.print(f"[bold]Current Title:[/bold] {task.title}")
    new_title = input("Enter new title (press Enter to keep current): ").strip()

    console.print(f"[bold]Current Description:[/bold] {task.description or '(none)'}")
    new_description = input("Enter new description (press Enter to keep current): ").strip()

    console.print(f"[bold]Current Priority:[/bold] {task.priority}")
    update_priority = input("Update priority? (y/n, or press Enter to keep current): ").strip().lower()

    # Convert empty strings to None (keep current)
    title_to_update = new_title if new_title else None
    description_to_update = new_description if new_description else None
    priority_to_update = None

    if update_priority == 'y':
        priority_to_update = get_priority_input()

    try:
        updated_task = service.update_task(task_id, title_to_update, description_to_update, priority_to_update)
        if updated_task:
            console.print("\n[green][OK] Task updated successfully![/green]")
        else:
            console.print(f"[red][ERROR] {ERROR_INVALID_ID}[/red]")
    except ValueError as e:
        console.print(f"[red][ERROR] {e}[/red]")


def handle_delete_task(service: TodoService) -> None:
    """
    Handle the 'Delete Task' command.

    Prompts user for task ID and deletes task via service.

    Args:
        service: TodoService instance
    """
    console.print("\n[bold red]--- Delete Task ---[/bold red]")

    # Get task ID
    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        console.print(f"[red][ERROR] {ERROR_INVALID_NUMERIC}[/red]")
        return

    # Delete task
    if service.delete_task(task_id):
        console.print("\n[green][OK] Task deleted successfully![/green]")
    else:
        console.print(f"[red][ERROR] {ERROR_INVALID_ID}[/red]")


def handle_toggle_status(service: TodoService) -> None:
    """
    Handle the 'Toggle Status' command.

    Prompts user for task ID and toggles task status via service.

    Args:
        service: TodoService instance
    """
    console.print("\n[bold magenta]--- Toggle Task Status ---[/bold magenta]")

    # Get task ID
    try:
        task_id = int(input("Enter task ID: "))
    except ValueError:
        console.print(f"[red][ERROR] {ERROR_INVALID_NUMERIC}[/red]")
        return

    # Toggle status
    task = service.toggle_status(task_id)
    if task:
        status_color = "green" if task.status == "Completed" else "yellow"
        console.print(f"\n[{status_color}][OK] Task status changed to: {task.status}[/{status_color}]")
    else:
        console.print(f"[red][ERROR] {ERROR_INVALID_ID}[/red]")


def handle_view_history(service: TodoService) -> None:
    """
    Handle the 'View History' command.

    Displays the audit log of all operations.

    Args:
        service: TodoService instance
    """
    console.print("\n[bold cyan]--- View Operation History ---[/bold cyan]")
    console.print("1. View all history")
    console.print("2. View recent history (last 10)")
    console.print("3. View history for specific task")

    try:
        choice = input("Enter choice (1-3): ").strip()

        if choice == "1":
            logs = service.audit_log.get_all_logs()
            format_audit_log_table(logs)
        elif choice == "2":
            logs = service.audit_log.get_recent_logs(10)
            format_audit_log_table(logs)
        elif choice == "3":
            task_id = int(input("Enter task ID: "))
            logs = service.audit_log.get_logs_for_task(task_id)
            if logs:
                format_audit_log_table(logs)
            else:
                console.print(f"[yellow]No history found for task ID {task_id}[/yellow]")
        else:
            console.print("[red]Invalid choice[/red]")
    except ValueError:
        console.print(f"[red][ERROR] {ERROR_INVALID_NUMERIC}[/red]")


def run_cli(service: TodoService) -> None:
    """
    Run the main CLI loop.

    Displays menu, handles user input, and routes to appropriate handlers.
    Continues until user selects Exit option.

    Args:
        service: TodoService instance
    """
    while True:
        # Display menu
        console.print("\n" + "=" * 40)
        console.print("  [bold magenta]📋 Todo List Manager[/bold magenta]")
        console.print("=" * 40)
        console.print("[cyan]1.[/cyan] ➕ Add Task")
        console.print("[cyan]2.[/cyan] 📋 View Tasks (with filters)")
        console.print("[cyan]3.[/cyan] ✏️  Update Task")
        console.print("[cyan]4.[/cyan] 🗑️  Delete Task")
        console.print("[cyan]5.[/cyan] ✓  Toggle Status (Complete/Incomplete)")
        console.print("[cyan]6.[/cyan] 📜 View History")
        console.print("[cyan]7.[/cyan] 🚪 Exit")
        console.print("=" * 40)

        # Get choice
        try:
            choice = int(input("\nEnter your choice (1-7): "))
        except ValueError:
            console.print(f"[red][ERROR] {ERROR_INVALID_CHOICE}[/red]")
            continue

        # Route to handler
        if choice == 1:
            handle_add_task(service)
        elif choice == 2:
            handle_view_tasks(service)
        elif choice == 3:
            handle_update_task(service)
        elif choice == 4:
            handle_delete_task(service)
        elif choice == 5:
            handle_toggle_status(service)
        elif choice == 6:
            handle_view_history(service)
        elif choice == 7:
            console.print("\n[bold green]Goodbye! All tasks have been cleared from memory.[/bold green]")
            console.print("[dim]Data will be lost. File persistence coming in Phase 2![/dim]\n")
            break
        else:
            console.print(f"[red][ERROR] {ERROR_INVALID_CHOICE}[/red]")
