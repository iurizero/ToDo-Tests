# task_manager.py
class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task, priority, date):
        self.tasks.append({
            "task": task,
            "priority": priority,
            "date": date,
            "done": False
        })

    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)

    def toggle_done(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["done"] = not self.tasks[index]["done"]

    def clear_done(self):
        self.tasks = [t for t in self.tasks if not t.get("done", False)]

    def get_tasks(self):
        return self.tasks

