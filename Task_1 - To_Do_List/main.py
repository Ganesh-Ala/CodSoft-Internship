
# CODSOFT TASK 1 - TO-DO LIST

import json
import os

# JSON file path
FILE_NAME = os.path.join(os.path.dirname(__file__), "tasks.json")


# Load existing tasks
if os.path.exists(FILE_NAME):
    try:
        with open(FILE_NAME, "r") as file:
            tasks = json.load(file)

    except (json.JSONDecodeError, OSError):
        tasks = []

else:
    tasks = []


# Save tasks into JSON file
def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)


# Add a new task
def add_task():
    print("\n===== ADD TASK =====")

    task = input("Enter your task: ")

    if not task.strip():
        print("\nTask cannot be empty!")
        return

    tasks.append({
        "task": task,
        "completed": False
    })

    print("\nTask Added Successfully!")
    save_tasks()


# View all tasks
def view_tasks():
    print("\n===== YOUR TO-DO LIST =====")

    if not tasks:
        print("No Tasks Found!")

    else:
        for index, task in enumerate(tasks, start=1):

            if task["completed"]:
                status = "Completed"
            else:
                status = "Pending"

            print(index, ".", task["task"], "-", status)


# Mark a task as completed
def complete_task():
    print("\n===== MARK TASK AS COMPLETED =====")

    view_tasks()

    if not tasks:
        return

    try:
        choice = int(input("\nEnter task number: "))

    except ValueError:
        print("\nPlease enter a valid number!")
        return

    if 1 <= choice <= len(tasks):

        tasks[choice - 1]["completed"] = True

        print("\nTask Marked as Completed!")
        save_tasks()

    else:
        print("\nInvalid Task Number!")


# Delete a task
def delete_task():
    print("\n===== DELETE TASK =====")

    view_tasks()

    if not tasks:
        return

    try:
        choice = int(input("\nEnter task number to delete: "))

    except ValueError:
        print("\nPlease enter a valid number!")
        return

    if 1 <= choice <= len(tasks):

        deleted_task = tasks.pop(choice - 1)

        print("\nTask Deleted:", deleted_task["task"])
        save_tasks()

    else:
        print("\nInvalid Task Number!")


# Main menu
print("===== TO-DO LIST APPLICATION =====")

while True:

    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        complete_task()

    elif choice == "4":
        delete_task()

    elif choice == "5":
        print("\nThank you for using To-Do List!")
        break

    else:
        print("\nInvalid Choice! Please select between 1 and 5.")
