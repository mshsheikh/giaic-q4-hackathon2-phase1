#!/usr/bin/env python3
"""
Todo CLI App - Phase I: In-Memory Python CLI Todo application

This application provides 5 core features:
1. Add new tasks
2. Delete existing tasks
3. Update task descriptions
4. View all tasks
5. Mark tasks as complete/incomplete
"""

import argparse
import sys
import json
import os
from typing import List, Dict, Optional


class Task:
    """
    Represents a single task in the todo list.

    Attributes:
        id (int): Unique identifier for the task
        description (str): Description of the task
        completed (bool): Completion status of the task
    """

    def __init__(self, task_id: int, description: str, completed: bool = False):
        """
        Initialize a new Task instance.

        Args:
            task_id (int): Unique identifier for the task
            description (str): Description of the task
            completed (bool): Initial completion status (default: False)
        """
        self.id = task_id
        self.description = description
        self.completed = completed

    def to_dict(self):
        """
        Convert task to dictionary for JSON serialization.

        Returns:
            dict: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "description": self.description,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data):
        """
        Create task from dictionary for JSON deserialization.

        Args:
            data (dict): Dictionary containing task data

        Returns:
            Task: New Task instance created from the dictionary data
        """
        return cls(data["id"], data["description"], data["completed"])

    def __str__(self) -> str:
        """
        String representation of the task.

        Returns:
            str: Formatted string with task details
        """
        status = "Complete" if self.completed else "Incomplete"
        return f"ID={self.id}, Description={self.description}, Status={status}"


class TodoApp:
    """
    Main Todo application class managing in-memory task storage.

    This class handles all task operations including adding, deleting, updating,
    viewing, and marking tasks as complete. It also manages file-based persistence
    to maintain task data between application runs.
    """

    def __init__(self, data_file=".todo_data.json"):
        """
        Initialize the TodoApp instance.

        Args:
            data_file (str): Path to the JSON file for data persistence
        """
        self.data_file = data_file
        self.tasks: List[Task] = []
        self.next_id = 1
        self.load_tasks()

    def load_tasks(self):
        """
        Load tasks from the data file.

        This method reads the JSON file and reconstructs the task list.
        If the file doesn't exist or is corrupted, it initializes with an empty list.
        """
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    data = json.load(f)
                    self.tasks = [Task.from_dict(task_data) for task_data in data.get("tasks", [])]
                    self.next_id = data.get("next_id", 1)
            except (json.JSONDecodeError, KeyError):
                # If file is corrupted, start with empty task list
                self.tasks = []
                self.next_id = 1
        else:
            self.tasks = []
            self.next_id = 1

    def save_tasks(self):
        """
        Save tasks to the data file.

        This method serializes the current task list to the JSON file
        for persistence between application runs.
        """
        data = {
            "tasks": [task.to_dict() for task in self.tasks],
            "next_id": self.next_id
        }
        with open(self.data_file, 'w') as f:
            json.dump(data, f)

    def get_next_id(self) -> int:
        """
        Generate the next unique ID for a task.

        Returns:
            int: The next available unique ID for a new task
        """
        current_id = self.next_id
        self.next_id += 1
        return current_id

    def add_task(self, description: str) -> Optional[Task]:
        """
        Add a new task with the given description.

        Args:
            description (str): Description of the new task

        Returns:
            Optional[Task]: The newly created Task object if successful, None otherwise
        """
        if not description or not description.strip():
            print("Error: Task description cannot be empty. Please provide a valid description.", file=sys.stderr)
            return None

        task_id = self.get_next_id()
        task = Task(task_id, description.strip())
        self.tasks.append(task)
        self.save_tasks()  # Save after adding
        print(f"Task added successfully: ID={task.id}, Description={task.description}, Status={task.completed}")
        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (int): The ID of the task to delete

        Returns:
            bool: True if the task was successfully deleted, False otherwise
        """
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                self.tasks.pop(i)
                self.save_tasks()  # Save after deletion
                print(f"Task deleted successfully: ID={task_id}")
                return True

        print(f"Error: Task with ID {task_id} not found. Please check the ID and try again.", file=sys.stderr)
        return False

    def update_task(self, task_id: int, new_description: str) -> bool:
        """
        Update a task's description by its ID.

        Args:
            task_id (int): The ID of the task to update
            new_description (str): The new description for the task

        Returns:
            bool: True if the task was successfully updated, False otherwise
        """
        if not new_description or not new_description.strip():
            print("Error: New task description cannot be empty. Please provide a valid description.", file=sys.stderr)
            return False

        for task in self.tasks:
            if task.id == task_id:
                old_description = task.description
                task.description = new_description.strip()
                self.save_tasks()  # Save after update
                status_str = "Complete" if task.completed else "Incomplete"
                print(f"Task updated successfully: ID={task.id}, Description={task.description}, Status={task.completed}")
                return True

        print(f"Error: Task with ID {task_id} not found. Please check the ID and try again.", file=sys.stderr)
        return False

    def view_tasks(self) -> None:
        """
        Display all tasks in a formatted table.

        This method prints all tasks in a tabular format with columns for ID,
        Description, and Status.
        """
        if not self.tasks:
            print("No tasks in the list.")
            return

        print(f"{'ID':<4} | {'Description':<30} | {'Status':<10}")
        print("-" * 48)
        for task in self.tasks:
            status = "Complete" if task.completed else "Incomplete"
            description = task.description[:27] + "..." if len(task.description) > 30 else task.description
            print(f"{task.id:<4} | {description:<30} | {status:<10}")

    def mark_complete(self, task_id: int, status: Optional[bool] = None) -> bool:
        """
        Mark a task as complete or incomplete by its ID.

        Args:
            task_id (int): The ID of the task to update
            status (Optional[bool]): The status to set (True for complete, False for incomplete).
                                   If None, the status will be toggled.

        Returns:
            bool: True if the task was successfully updated, False otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                # If no status is provided, toggle the current status
                if status is None:
                    task.completed = not task.completed
                else:
                    task.completed = status

                status_str = "Complete" if task.completed else "Incomplete"
                self.save_tasks()  # Save after status update
                print(f"Task updated: ID={task.id}, Description={task.description}, Status={task.completed}")
                return True

        print(f"Error: Task with ID {task_id} not found. Please check the ID and try again.", file=sys.stderr)
        return False

    def find_task(self, task_id: int) -> Optional[Task]:
        """
        Find and return a task by its ID.

        Args:
            task_id (int): The ID of the task to find

        Returns:
            Optional[Task]: The task object if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None


def main():
    """
    Main function to run the Todo CLI application.

    This function sets up the argument parser, processes command-line arguments,
    and routes them to the appropriate methods in the TodoApp class.
    """
    app = TodoApp()

    parser = argparse.ArgumentParser(
        description="Todo CLI App - Manage your tasks from the command line"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", nargs="*", help="Task description")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="Task ID to delete")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update a task description")
    update_parser.add_argument("id", type=int, help="Task ID to update")
    update_parser.add_argument("description", nargs="*", help="New task description")

    # View command
    view_parser = subparsers.add_parser("view", help="View all tasks")

    # Mark command
    mark_parser = subparsers.add_parser("mark", help="Mark a task as complete/incomplete")
    mark_parser.add_argument("id", type=int, help="Task ID to update")
    mark_parser.add_argument(
        "status",
        nargs="?",
        choices=["complete", "incomplete", "toggle"],
        default="toggle",
        help="Status to set (complete/incomplete) or toggle (default)"
    )

    args = parser.parse_args()

    if args.command == "add":
        if not args.description:
            print("Error: Description is required for adding a task", file=sys.stderr)
            sys.exit(1)
        description = " ".join(args.description)
        app.add_task(description)

    elif args.command == "delete":
        app.delete_task(args.id)

    elif args.command == "update":
        if not args.description:
            print("Error: New description is required for updating a task", file=sys.stderr)
            sys.exit(1)
        description = " ".join(args.description)
        app.update_task(args.id, description)

    elif args.command == "view":
        app.view_tasks()

    elif args.command == "mark":
        if args.status == "complete":
            app.mark_complete(args.id, True)
        elif args.status == "incomplete":
            app.mark_complete(args.id, False)
        elif args.status == "toggle":
            app.mark_complete(args.id)

    elif args.command is None:
        parser.print_help()
        sys.exit(1)

    else:
        print(f"Unknown command: {args.command}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()