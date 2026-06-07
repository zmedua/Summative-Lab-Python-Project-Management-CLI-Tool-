class Task:
    task_count = 0
    def __init__(self, title, assigned_task = None):
        Task.task_count += 1

        self.id = Task.task_count
        self.title = title
        self.assigned_task = assigned_task
        self.status = "Pending"
    @property
    def status(self):
        return self._status
    @status.setter
    def status(self, value):
        progress = ["Pending", "In Progress", "Complete"]

        if value not in progress:
            raise ValueError("Invalid")
        
        self._status = value

    def complete(self):
        self.status = "Complete"
    
    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status
        }

    def __str__(self):
        return f"{(self.status)} {self.title}"
    
