# Acceptance criteria
1. Add a valid task and list it with a unique integer ID.
2. Complete a known task and persist `done: true`.
3. Delete a task and omit it from subsequent lists.
4. After deletion, adding a task does not duplicate an existing ID.
5. Reject blank or non-string task titles without modifying stored tasks.
