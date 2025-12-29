# Quickstart Guide: Todo CLI App

## Prerequisites
- Python 3.x installed on your system

## Installation
No installation required - the application runs directly with Python:
```bash
python src/todo.py [command] [arguments]
```

## Basic Usage

### Add a new task
```bash
python src/todo.py add "Task description here"
```

### View all tasks
```bash
python src/todo.py view
```

### Update a task description
```bash
python src/todo.py update [task_id] "New description here"
```

### Delete a task
```bash
python src/todo.py delete [task_id]
```

### Mark a task as complete/incomplete
```bash
# Mark as complete
python src/todo.py mark [task_id] complete

# Mark as incomplete
python src/todo.py mark [task_id] incomplete

# Toggle status (default behavior)
python src/todo.py mark [task_id]
```

## Example Workflow
```bash
# Add tasks
python src/todo.py add "Buy groceries"
python src/todo.py add "Walk the dog"

# View tasks
python src/todo.py view

# Update a task
python src/todo.py update 1 "Buy groceries and cook dinner"

# Mark a task as complete
python src/todo.py mark 2 complete

# View updated list
python src/todo.py view
```

## Help
Get help for any command:
```bash
python src/todo.py --help
python src/todo.py add --help
python src/todo.py view --help
```