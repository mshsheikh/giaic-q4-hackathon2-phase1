# Data Model: Todo CLI App

## Entities

### Task
Represents a single todo item in the system.

**Attributes**:
- `id`: Integer (unique identifier, sequential)
- `description`: String (task description text)
- `completed`: Boolean (completion status, default: false)

**Validation Rules**:
- `id` must be unique within the system
- `description` must not be empty or whitespace-only
- `completed` must be a boolean value

**State Transitions**:
- Default state: `completed = false` when created
- Can transition from `false` to `true` (incomplete → complete)
- Can transition from `true` to `false` (complete → incomplete)

### Task List
Collection of Task entities stored in memory and persisted to file.

**Attributes**:
- `tasks`: Array/List of Task entities
- `next_id`: Integer (next available ID for new tasks)

**Validation Rules**:
- All task IDs must be unique
- No duplicate IDs allowed
- IDs should be sequential integers starting from 1

## Relationships
- Task List contains multiple Task entities
- Each Task belongs to exactly one Task List