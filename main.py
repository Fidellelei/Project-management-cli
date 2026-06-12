import argparse
from rich import print
from models.user import User
from utils.storage import save_data

users = []


def add_user(args):
    user = User(args.name, args.email)
    users.append(user)
    save_data(users)
    print(f"[green]User {args.name} added successfully![/green]")


def list_users(args):
    for user in users:
        print(user)


def add_project(args):
    for user in users:
        if user.name == args.user:
            user.add_project(args.title, args.description, args.due_date)
            save_data(users)
            print("[blue]Project added successfully![/blue]")
            return
    print("[red]User not found![/red]")


def add_task(args):
    for user in users:
        for project in user.projects:
            if project.title == args.project:
                project.add_task(args.title, args.assigned_to)
                save_data(users)
                print("[yellow]Task added successfully![/yellow]")
                return
    print("[red]Project not found![/red]")


def main():
    parser = argparse.ArgumentParser(description="Project Management CLI Tool")
    subparsers = parser.add_subparsers()

    # add-user
    parser_add_user = subparsers.add_parser("add-user")
    parser_add_user.add_argument("--name", required=True)
    parser_add_user.add_argument("--email", required=True)
    parser_add_user.set_defaults(func=add_user)

    # list-users
    parser_list_users = subparsers.add_parser("list-users")
    parser_list_users.set_defaults(func=list_users)

    # add-project
    parser_add_project = subparsers.add_parser("add-project")
    parser_add_project.add_argument("--user", required=True)
    parser_add_project.add_argument("--title", required=True)
    parser_add_project.add_argument("--description", required=True)
    parser_add_project.add_argument("--due_date", required=True)
    parser_add_project.set_defaults(func=add_project)

    # add-task
    parser_add_task = subparsers.add_parser("add-task")
    parser_add_task.add_argument("--project", required=True)
    parser_add_task.add_argument("--title", required=True)
    parser_add_task.add_argument("--assigned_to", required=True)
    parser_add_task.set_defaults(func=add_task)

    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()