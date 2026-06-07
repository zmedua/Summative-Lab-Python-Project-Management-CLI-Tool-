import argparse
from UTILS.storage import load_data, save_data
from COMPONENTS.person import User
from COMPONENTS.project import Project
from COMPONENTS.task import Task
from rich import print


parser = argparse.ArgumentParser(
    description="Project CLI"
)

subparsers = parser.add_subparsers(dest="command")

add_user = subparsers.add_parser("add-user")
add_user.add_argument("--name", required=True)
add_user.add_argument("--email", required=True)



add_project = subparsers.add_parser("add-project")

add_project.add_argument("--user", required=True)
add_project.add_argument("--title", required=True)
add_project.add_argument("--description", default="")


add_task = subparsers.add_parser("add-task")
add_task.add_argument("--project", required=True)
add_task.add_argument("--title", required=True)

complete_task = subparsers.add_parser("complete-task")
complete_task.add_argument("--project", required=True)
complete_task.add_argument("--task", required=True)



list_users = subparsers.add_parser(
    "list-users",
    help="Display all users"
)
args = parser.parse_args()
if args.command == "add-user":

    data = load_data()

    user = User (
     args.name,
     args.email
    )

    data["users"].append(user.to_dict())

    save_data(data)

    print(f"[green]User {args.name} created.[/green]")

elif args.command == "list-users":

    data = load_data()
    for user in data["users"]:
        print(f"{user['name']} - {user['email']}")

elif args.command == "add-project":
    data = load_data()

    project = Project(
        args.title,
        args.user,
        args.description

    )
    data["projects"].append(
        project.to_dict()
    )

    save_data(data)
    print(f"[green]Project created[/green]")

elif args.command == "add-task":
    
    data = load_data()
    for project in data["projects"]:
        if project["title"] == args.project:
            task = Task(
                args.title
            )

            project["tasks"].append(
                task.to_dict()
            )

            save_data(data)
            print(f"[green]Task added[/green]")

elif args.command == "complete-task":
    data = load_data()

    for project in data["projects"]:
        if project["title"] == args.project:
            for task in project["tasks"]:
                if task["title"] == args.task:

                    task["status"] = "Complete"
                    save_data(data)

                    print("[green]Task completed[/green]")
