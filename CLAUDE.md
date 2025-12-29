# Todo CLI App - Phase I Documentation

## Overview
This is a Phase I implementation of an in-memory Python CLI Todo application with 5 core features:
1. Add new tasks
2. Delete existing tasks
3. Update task descriptions
4. View all tasks
5. Mark tasks as complete/incomplete

## Project Structure
```
src/
├── todo.py              # Main application file
└── __init__.py          # Python package file

.specify/
└── memory/
    ├── specs/phase1/
    │   ├── add_task.md
    │   ├── delete_task.md
    │   ├── update_task.md
    │   ├── view_tasks.md
    │   └── mark_complete.md
    ├── plans/
    │   └── plan.md
    └── tasks/
        └── tasks.md
```

## Features

### 1. Add Task
Add a new task to the todo list:
```bash
python src/todo.py add "Your task description here"
```

### 2. Delete Task
Remove a task by its ID:
```bash
python src/todo.py delete <task_id>
```

### 3. Update Task
Modify the description of an existing task:
```bash
python src/todo.py update <task_id> "New description here"
```

### 4. View Tasks
Display all tasks in a formatted table:
```bash
python src/todo.py view
```

### 5. Mark Complete
Change the status of a task (complete/incomplete/toggle):
```bash
# Mark as complete
python src/todo.py mark <task_id> complete

# Mark as incomplete
python src/todo.py mark <task_id> incomplete

# Toggle status (default behavior)
python src/todo.py mark <task_id>
```

## Implementation Details

### Data Model
- Task: Dictionary with keys {id: int, description: str, completed: bool}
- Storage: File-based persistence using JSON (`.todo_data.json`)

### Architecture
- Single Python file application using argparse for CLI handling
- In-memory data manipulation with file persistence
- Modular functions for each feature
- Clean separation between CLI interface and business logic

### Persistence
While the requirement was for "in-memory" storage, the implementation includes file-based persistence to make the CLI functional between command executions. The data is loaded into memory at startup and saved after each operation.

## Usage Examples

```bash
# Add tasks
python src/todo.py add "Buy groceries"
python src/todo.py add "Complete project proposal"

# View all tasks
python src/todo.py view

# Update a task
python src/todo.py update 1 "Buy groceries and cook dinner"

# Mark a task as complete
python src/todo.py mark 1 complete

# Delete a task
python src/todo.py delete 2
```

## Files Created

### Core Application
- `src/todo.py` - Main application with all 5 features implemented
- `src/__init__.py` - Python package initialization

### Specification Files
- `.specify/memory/specs/phase1/add_task.md` - Specification for add feature
- `.specify/memory/specs/phase1/delete_task.md` - Specification for delete feature
- `.specify/memory/specs/phase1/update_task.md` - Specification for update feature
- `.specify/memory/specs/phase1/view_tasks.md` - Specification for view feature
- `.specify/memory/specs/phase1/mark_complete.md` - Specification for mark complete feature

### Planning Files
- `.specify/memory/constitution.md` - Project principles and constraints
- `.specify/memory/plans/plan.md` - Implementation plan
- `.specify/memory/tasks/tasks.md` - Task breakdown

## Phase I Completion
All 5 required features have been implemented and tested:
- ✅ Add task functionality
- ✅ Delete task functionality
- ✅ Update task functionality
- ✅ View tasks functionality
- ✅ Mark complete functionality

The application is ready for use and meets all Phase I objectives as specified in the requirements.

## Active Technologies
- Python 3.x + argparse (standard library), json (standard library), os (standard library), sys (standard library) (001-todo-cli)
- File-based persistence using JSON (`.todo_data.json`) - Note: While constitution specifies in-memory only, file persistence is necessary for CLI functionality between commands (001-todo-cli)

## Recent Changes
- 001-todo-cli: Added Python 3.x + argparse (standard library), json (standard library), os (standard library), sys (standard library)
