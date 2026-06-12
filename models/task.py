class Task:
    task_counter = 1

    def __init__(self, title, assigned_to):
        self.id = Task.task_counter
        Task.task_counter += 1
        self.title = title
        self.status = "Pending"
        self.assigned_to = assigned_to

    def complete_task(self):
        self.status = "Completed"

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to
        }

    def __str__(self):
        return f"{self.id}. {self.title} - {self.status}"