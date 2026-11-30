import json
from pathlib import Path

class TaskTracker:
    """Local task tracker backed by a JSON list."""
    def __init__(self, path):
        self.path = Path(path)

    def _read(self):
        if not self.path.exists():
            return []
        return json.loads(self.path.read_text(encoding="utf-8"))

    def _write(self, tasks):
        self.path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")

    def add(self, title):
        # Mitigation M2: fail fast for invalid task titles.
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Task title must not be blank")
        tasks = self._read()
        # Mitigation M1: never reuse IDs after a deletion.
        next_id = max((task["id"] for task in tasks), default=0) + 1
        task = {"id": next_id, "title": title.strip(), "done": False}
        tasks.append(task)
        self._write(tasks)
        return task

    def list_tasks(self):
        return self._read()

    def complete(self, task_id):
        tasks = self._read()
        for task in tasks:
            if task["id"] == task_id:
                task["done"] = True
                self._write(tasks)
                return True
        return False

    def delete(self, task_id):
        tasks = self._read()
        new_tasks = [task for task in tasks if task["id"] != task_id]
        self._write(new_tasks)
        return len(new_tasks) != len(tasks)
