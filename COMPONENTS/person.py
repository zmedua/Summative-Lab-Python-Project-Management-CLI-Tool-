class Person:
    def __init__(self, name, email):
        self.name = name
        self.email = email
    def __str__(self):
        return f"{self.name} ({self.email})"
    

class User(Person):
    user_count = 0
    def __init__(self, name, email):
        super().__init__(name, email)

        User.user_count += 1
        self.id = User.user_count
        self.projects = []
    def add_project(self, project):
        self.projects.append(project)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }

    def __str__(self):
        return f"User {self.id}: {self.name}"
