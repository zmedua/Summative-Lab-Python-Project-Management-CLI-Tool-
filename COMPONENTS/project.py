class Project:

    project_count = 0

    def __init__(self, title, owner, description="", finish_date=""):
        Project.project_count += 1
        
        self.id =Project.project_count
        self.title = title
        self.owner = owner
        self.description = description
        self.finish_date = finish_date
        self.tasks = []
    
    def add_task(self, task):
        self.tasks.append(task)
    
    def to_dict(self):
        return {
            "id":self.id,
            "title": self.title,
            "owner": self.owner,
            "description": self.description,
            "tasks": []
        }
    
    def __str__(self):
        return f"Project {self.id}: {self.title}"