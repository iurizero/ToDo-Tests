# task_manager.py
class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task, priority, date):
        self.tasks.append({
            "task": task,
            "priority": priority,
            "date": date
        })

    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks.pop(index)

    def get_tasks(self):
        return self.tasks

