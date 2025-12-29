# Mark Complete Feature Specification

## Objective
Allow users to change the status of a task to complete or incomplete by specifying its ID and desired status.

## Input/Output
- Input: Task ID as integer and status (complete/incomplete or true/false)
- Output: Confirmation message with updated task status or error if ID not found

## Requirements
- Validate that a task ID is provided
- Accept status parameter to set task as complete or incomplete
- Toggle status if no status parameter provided (default behavior)
- Update the status of the specified task in memory
- Display confirmation message with updated task details
- Handle invalid inputs gracefully

## Example
```
$ python todo.py mark 1 complete
Task updated: ID=1, Status=Complete

$ python todo.py mark 1 incomplete
Task updated: ID=1, Status=Incomplete

$ python todo.py mark 1  # Toggles status
Task updated: ID=1, Status=Complete
```

## Error Handling
- Validate that the task ID is provided and exists
- Handle invalid status values appropriately
- Handle non-integer ID input
- Provide clear error messages for invalid inputs

## Success Criteria
- Task status is updated in the task list
- User receives confirmation of successful status change
- Application continues to run after update
- No effect on other tasks in the list
- Toggle behavior works when no status specified