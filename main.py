"""
Todo Evolution - Phase 1 Entry Point

Main entry point for the in-memory CLI todo application.
Run this file to start the todo list manager.

Usage:
    python main.py

Author: Hina Salman (with Claude + Spec-Kit Plus)
Date: 28-12-2025
Phase: 1 of 8 (In-Memory CLI)
"""

from src.service import TodoService
from src.cli import run_cli


def main() -> None:
    """
    Main application entry point.

    Initializes the TodoService and starts the CLI loop.
    """
    # Create service instance
    service = TodoService()

    # Welcome message
    print("\n" + "=" * 50)
    print("  Welcome to Todo Evolution - Phase 1")
    print("  In-Memory CLI Todo Application")
    print("=" * 50)
    print("\n[!] Note: All tasks are stored in memory only.")
    print("    Data will be lost when you exit the application.")
    print("    (File persistence coming in Phase 2!)\n")

    # Start CLI
    run_cli(service)


if __name__ == "__main__":
    main()
