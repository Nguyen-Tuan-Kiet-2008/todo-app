
import json

tasks = []

def show_tasks():
    if not tasks:
        print("\nYour TODO list is empty!")
        return

    print("\n===== TODO LIST =====")
    for i, task in enumerate(tasks, start=1):
        status = "✓" if task["completed"] else " "
        print(f"{i}. [{status}] {task['title']}")

def add_task():
    title = input("Enter your task: ")
    tasks.append({
        "title": title,
        "completed": False
    })
    print("Task added successfully!")

def complete_task():
    show_tasks()
    if not tasks:
        return

    try:
        number = int(input("Enter task number: "))
        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            print("Task completed!")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number!")

def delete_task():
    show_tasks()
    if not tasks:
        return

    try:
        number = int(input("Enter task number: "))
        if 1 <= number <= len(tasks):
            removed = tasks.pop(number - 1)
            print(f"Deleted: {removed['title']}")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number!")

def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, indent=4)

def load_tasks():
    global tasks
    try:
        with open("tasks.json", "r") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        tasks = []

while True:
    load_tasks()

    print("\n===== TODO APP =====")
    print("1. Show tasks")
    print("2. Add task")
    print("3. Complete task")
    print("4. Delete task")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        show_tasks()
    elif choice == "2":
        add_task()
        save_tasks()
    elif choice == "3":
        complete_task()
        save_tasks()
    elif choice == "4":
        delete_task()
        save_tasks()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
