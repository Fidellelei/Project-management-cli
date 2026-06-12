from models.person import Person
from models.project import Project


class User(Person):
    user_counter = 1

    def __init__(self, name, email):
        super().__init__(name, email)
        self.id = User.user_counter
        User.user_counter += 1
        self.projects = []

    @property
    def user_name(self):
        return self.name

    @user_name.setter
    def user_name(self, value):
        if len(value) < 2:
            raise ValueError("Name too short")
        self.name = value

    def add_project(self, title, description, due_date):
        project = Project(title, description, due_date)
        self.projects.append(project)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "projects": [project.to_dict() for project in self.projects]
        }

    def __str__(self):
        return f"{self.id}. {self.name} ({self.email})"