from COMPONENTS.task import Task
from COMPONENTS.person import User
from COMPONENTS.project import Project
import pytest

def test_complete_task():

    task = Task("Build CLI")

    task.complete()
    assert task.status == "Complete"


def test_task_default_status():
    task = Task("Build CLI")

    assert task.status == "Pending"


def test_user_add():
    user = User(
        "Alex",
        "alex@email.com"
    )

    assert user.name == "Alex"
    assert user.email == "alex@email.com"

def test_project_add():

    project = Project(
        "CLI Tool",
        "Alex",
        "Python project"
    )

    assert project.title == "CLI Tool"
