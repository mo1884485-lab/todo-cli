MENU_MESSAGE = """
1- Add task to list
2- Mark task as complete
3- View tasks
4- Quit
"""

tasks = []


def add_task():
    """Add a new task to the tasks list."""
    task_name = input("Enter your task: ").strip()
    if not task_name:
        print("Task cannot be empty.")
        return

    task_info = {"task": task_name, "completed": False}
    tasks.append(task_info)
    print("Task added to the list successfully.")


def mark_task_complete():
    """Mark an incomplete task as completed."""
    if not tasks:
        print("You have not added any tasks to the list yet.")
        return

    incomplete_tasks = [task for task in tasks if not task["completed"]]

    if not incomplete_tasks:
        print("All tasks are already completed!")
        return

    for index, task in enumerate(incomplete_tasks, start=1):
        print(f"{index}- {task['task']}")
        print("-" * 30)

    try:
        task_number = int(input("Choose the task to complete: "))
        if 1 <= task_number <= len(incomplete_tasks):
            incomplete_tasks[task_number - 1]["completed"] = True
            print("Task marked as completed!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def view_tasks():
    """Display all tasks with their completion status."""
    if not tasks:
        print("You have not added any tasks to the list yet.")
        return

    for index, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Incomplete"
        print(f"{index}- {task['task']} [{status}]")
        print("-" * 30)


def main():
    """Run the main application loop."""
    while True:
        print(MENU_MESSAGE)
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            mark_task_complete()
        elif choice == "3":
            view_tasks()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()