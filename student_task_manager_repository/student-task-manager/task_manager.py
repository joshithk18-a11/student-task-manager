"""
Student Task Manager
A simple command-line project to add, view, complete, and delete tasks.
Run with: python task_manager.py
"""

tasks = []


def show_menu():
    print("\n===== STUDENT TASK MANAGER =====")
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Mark a task as completed")
    print("4. Delete a task")
    print("0. Exit")


def add_task():
    title = input("Enter task: ").strip()
    if not title:
        print("Task cannot be empty.")
        return
    tasks.append({"title": title, "done": False})
    print("Task added successfully.")


def view_tasks():
    if not tasks:
        print("No tasks added yet.")
        return

    print("\nYour tasks:")
    for number, task in enumerate(tasks, start=1):
        status = "Completed" if task["done"] else "Pending"
        print(f"{number}. [{status}] {task['title']}")


def mark_completed():
    view_tasks()
    if not tasks:
        return

    try:
        number = int(input("Enter task number to complete: "))
        if 1 <= number <= len(tasks):
            tasks[number - 1]["done"] = True
            print("Task marked as completed.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def delete_task():
    view_tasks()
    if not tasks:
        return

    try:
        number = int(input("Enter task number to delete: "))
        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            print(f"Deleted: {removed['title']}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def main():
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            mark_completed()
        elif choice == "4":
            delete_task()
        elif choice == "0":
            print("Good luck with your studies!")
            break
        else:
            print("Please choose a valid option.")


if __name__ == "__main__":
    main()
