#!/usr/bin/env python3
"""
Unit tests for the Todo CLI application.

This module contains unit tests for all functionality in the todo.py module,
including task creation, deletion, updating, viewing, and status management.
"""

import unittest
import tempfile
import os
import sys
from unittest.mock import patch
from io import StringIO

# Add the src directory to the path so we can import todo
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from todo import Task, TodoApp


class TestTask(unittest.TestCase):
    """Test cases for the Task class."""

    def test_task_initialization(self):
        """Test that a Task is initialized with the correct attributes."""
        task = Task(1, "Test description", False)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.description, "Test description")
        self.assertEqual(task.completed, False)

    def test_task_default_completed_status(self):
        """Test that a Task has a default completed status of False."""
        task = Task(1, "Test description")
        self.assertEqual(task.completed, False)

    def test_task_to_dict(self):
        """Test that Task.to_dict() returns the correct dictionary representation."""
        task = Task(1, "Test description", True)
        expected_dict = {
            "id": 1,
            "description": "Test description",
            "completed": True
        }
        self.assertEqual(task.to_dict(), expected_dict)

    def test_task_from_dict(self):
        """Test that Task.from_dict() creates a Task object from a dictionary."""
        data = {
            "id": 1,
            "description": "Test description",
            "completed": True
        }
        task = Task.from_dict(data)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.description, "Test description")
        self.assertEqual(task.completed, True)

    def test_task_string_representation(self):
        """Test the string representation of a Task."""
        task = Task(1, "Test description", False)
        self.assertIn("Incomplete", str(task))

        task = Task(1, "Test description", True)
        self.assertIn("Complete", str(task))


class TestTodoApp(unittest.TestCase):
    """Test cases for the TodoApp class."""

    def setUp(self):
        """Set up a temporary file for testing file persistence."""
        self.temp_file = tempfile.NamedTemporaryFile(delete=False)
        self.temp_file.close()
        self.app = TodoApp(data_file=self.temp_file.name)

    def tearDown(self):
        """Clean up the temporary file after each test."""
        if os.path.exists(self.temp_file.name):
            os.unlink(self.temp_file.name)

    def test_initial_state(self):
        """Test that TodoApp initializes with empty tasks and next_id of 1."""
        self.assertEqual(len(self.app.tasks), 0)
        self.assertEqual(self.app.next_id, 1)

    def test_get_next_id(self):
        """Test that get_next_id() returns sequential IDs."""
        self.assertEqual(self.app.get_next_id(), 1)
        self.assertEqual(self.app.get_next_id(), 2)
        self.assertEqual(self.app.get_next_id(), 3)

    def test_add_task_success(self):
        """Test adding a task successfully."""
        with patch('sys.stdout', new=StringIO()) as fake_out:
            task = self.app.add_task("Test task")

        self.assertIsNotNone(task)
        self.assertEqual(task.description, "Test task")
        self.assertEqual(len(self.app.tasks), 1)
        self.assertEqual(self.app.tasks[0].id, 1)
        self.assertEqual(self.app.tasks[0].description, "Test task")
        self.assertEqual(self.app.tasks[0].completed, False)

    def test_add_task_empty_description(self):
        """Test that adding a task with empty description fails."""
        with patch('sys.stderr', new=StringIO()) as fake_err:
            result = self.app.add_task("")

        self.assertIsNone(result)
        self.assertEqual(len(self.app.tasks), 0)

    def test_add_task_whitespace_description(self):
        """Test that adding a task with whitespace-only description fails."""
        with patch('sys.stderr', new=StringIO()) as fake_err:
            result = self.app.add_task("   ")

        self.assertIsNone(result)
        self.assertEqual(len(self.app.tasks), 0)

    def test_delete_task_success(self):
        """Test deleting a task successfully."""
        # Add a task first
        self.app.add_task("Test task")

        with patch('sys.stdout', new=StringIO()) as fake_out:
            result = self.app.delete_task(1)

        self.assertTrue(result)
        self.assertEqual(len(self.app.tasks), 0)

    def test_delete_task_not_found(self):
        """Test deleting a non-existent task."""
        with patch('sys.stderr', new=StringIO()) as fake_err:
            result = self.app.delete_task(999)

        self.assertFalse(result)
        self.assertEqual(len(self.app.tasks), 0)

    def test_update_task_success(self):
        """Test updating a task successfully."""
        # Add a task first
        self.app.add_task("Original task")

        with patch('sys.stdout', new=StringIO()) as fake_out:
            result = self.app.update_task(1, "Updated task")

        self.assertTrue(result)
        self.assertEqual(self.app.tasks[0].description, "Updated task")

    def test_update_task_empty_description(self):
        """Test that updating with empty description fails."""
        # Add a task first
        self.app.add_task("Original task")

        with patch('sys.stderr', new=StringIO()) as fake_err:
            result = self.app.update_task(1, "")

        self.assertFalse(result)
        self.assertEqual(self.app.tasks[0].description, "Original task")

    def test_update_task_not_found(self):
        """Test updating a non-existent task."""
        with patch('sys.stderr', new=StringIO()) as fake_err:
            result = self.app.update_task(999, "Updated task")

        self.assertFalse(result)

    def test_view_tasks_empty(self):
        """Test viewing tasks when the list is empty."""
        with patch('sys.stdout', new=StringIO()) as fake_out:
            self.app.view_tasks()
            output = fake_out.getvalue()

        self.assertIn("No tasks in the list", output)

    def test_view_tasks_with_content(self):
        """Test viewing tasks when the list has content."""
        self.app.add_task("Test task 1")
        self.app.add_task("Test task 2")

        with patch('sys.stdout', new=StringIO()) as fake_out:
            self.app.view_tasks()
            output = fake_out.getvalue()

        self.assertIn("Test task 1", output)
        self.assertIn("Test task 2", output)

    def test_mark_complete_success(self):
        """Test marking a task as complete successfully."""
        # Add a task first
        self.app.add_task("Test task")

        with patch('sys.stdout', new=StringIO()) as fake_out:
            result = self.app.mark_complete(1, True)

        self.assertTrue(result)
        self.assertTrue(self.app.tasks[0].completed)

    def test_mark_incomplete_success(self):
        """Test marking a task as incomplete successfully."""
        # Add a task and mark it as complete first
        self.app.add_task("Test task")
        self.app.tasks[0].completed = True

        with patch('sys.stdout', new=StringIO()) as fake_out:
            result = self.app.mark_complete(1, False)

        self.assertTrue(result)
        self.assertFalse(self.app.tasks[0].completed)

    def test_mark_toggle_success(self):
        """Test toggling a task's completion status."""
        # Add a task with completed=False
        self.app.add_task("Test task")
        self.assertFalse(self.app.tasks[0].completed)

        # Toggle to True
        with patch('sys.stdout', new=StringIO()) as fake_out:
            result = self.app.mark_complete(1, None)  # None triggers toggle

        self.assertTrue(result)
        self.assertTrue(self.app.tasks[0].completed)

        # Toggle back to False
        with patch('sys.stdout', new=StringIO()) as fake_out:
            result = self.app.mark_complete(1, None)  # None triggers toggle

        self.assertTrue(result)
        self.assertFalse(self.app.tasks[0].completed)

    def test_mark_task_not_found(self):
        """Test marking a non-existent task."""
        with patch('sys.stderr', new=StringIO()) as fake_err:
            result = self.app.mark_complete(999, True)

        self.assertFalse(result)

    def test_find_task_success(self):
        """Test finding a task by ID."""
        self.app.add_task("Test task")
        task = self.app.find_task(1)

        self.assertIsNotNone(task)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.description, "Test task")

    def test_find_task_not_found(self):
        """Test finding a non-existent task."""
        task = self.app.find_task(999)

        self.assertIsNone(task)

    def test_file_persistence(self):
        """Test that tasks are saved to and loaded from file."""
        # Add tasks and save
        self.app.add_task("Task 1")
        self.app.add_task("Task 2")
        self.app.mark_complete(1, True)

        # Create a new app instance with the same file
        new_app = TodoApp(data_file=self.temp_file.name)

        # Check that tasks were loaded
        self.assertEqual(len(new_app.tasks), 2)
        self.assertEqual(new_app.tasks[0].description, "Task 1")
        self.assertEqual(new_app.tasks[0].completed, True)
        self.assertEqual(new_app.tasks[1].description, "Task 2")
        self.assertEqual(new_app.tasks[1].completed, False)
        self.assertEqual(new_app.next_id, 3)

    def test_load_corrupted_file(self):
        """Test that corrupted files are handled gracefully."""
        # Create a corrupted file
        with open(self.temp_file.name, 'w') as f:
            f.write("invalid json {")

        # Create new app with corrupted file
        new_app = TodoApp(data_file=self.temp_file.name)

        # Should handle gracefully with empty task list
        self.assertEqual(len(new_app.tasks), 0)
        self.assertEqual(new_app.next_id, 1)


class TestTodoAppIntegration(unittest.TestCase):
    """Integration tests for the TodoApp functionality."""

    def setUp(self):
        """Set up a temporary file for testing."""
        self.temp_file = tempfile.NamedTemporaryFile(delete=False)
        self.temp_file.close()
        self.app = TodoApp(data_file=self.temp_file.name)

    def tearDown(self):
        """Clean up the temporary file after each test."""
        if os.path.exists(self.temp_file.name):
            os.unlink(self.temp_file.name)

    def test_complete_workflow(self):
        """Test a complete workflow: add, view, update, mark, delete."""
        # Add tasks
        self.app.add_task("Buy groceries")
        self.app.add_task("Walk the dog")

        # Verify tasks exist
        self.assertEqual(len(self.app.tasks), 2)

        # Update a task
        self.app.update_task(1, "Buy groceries and cook dinner")
        self.assertEqual(self.app.tasks[0].description, "Buy groceries and cook dinner")

        # Mark a task as complete
        self.app.mark_complete(2, True)
        self.assertTrue(self.app.tasks[1].completed)

        # Delete a task
        self.app.delete_task(1)
        self.assertEqual(len(self.app.tasks), 1)

        # Verify the right task was deleted
        self.assertEqual(self.app.tasks[0].id, 2)
        self.assertEqual(self.app.tasks[0].description, "Walk the dog")


if __name__ == '__main__':
    unittest.main()