# Update Task Feature Specification

## Objective
Enable users to modify the description of an existing task by specifying its ID and the new description.

## Input/Output
- Input: Task ID as integer and new description as string
- Output: Confirmation message with updated task details or error if ID not found

## Requirements
- Validate that both task ID and new description are provided
- Check that the task ID exists in the task list
- Update the description of the specified task
- Preserve the task's ID and status during update
- Display confirmation message with updated task details
- Handle empty or invalid inputs appropriately

## Example
```
$ python todo.py update 1 "Buy groceries and cook dinner"
Task updated successfully: ID=1, Description=Buy groceries and cook dinner, Status=Incomplete
```

## Error Handling
- Validate that both task ID and new description are provided
- Check that the task ID exists in the current task list
- Handle non-integer ID input appropriately
- Provide clear error messages for invalid inputs

## Success Criteria
- Task description is updated in the task list
- Task ID and status remain unchanged
- User receives confirmation of successful update
- Application continues to run after update
- No effect on other tasks in the list