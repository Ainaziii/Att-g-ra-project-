import json
import os

FILE_NAME = "tasks.json"

def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    else:
        return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file)

tasks = load_tasks()

while True:
    print("\n--- To-Do List ---")
    print("1. Add task")
    print("2. Show tasks")
    print("3. Mark task as done")
    print("4. Delete task")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        task_title = input("Write your task: ")
        tasks.append({"title": task_title, "done": False})
        save_tasks(tasks)
        print("Task added!")

    elif choice == "2":
        if not tasks:
            print("No tasks yet.")
        else:
            print("\nYour tasks:")
            for idx, task in enumerate(tasks, start=1):
                status = "✔" if task["done"] else "✘"
                print(f"{idx}. {task['title']} [{status}]")

    elif choice == "3":
        if not tasks:
            print("No tasks to mark as done.")
        else:
            for idx, task in enumerate(tasks, start=1):
                status = "✔" if task["done"] else "✘"
                print(f"{idx}. {task['title']} [{status}]")
            try:
                number = int(input("Enter task number to mark as done: "))
                if 1 <= number <= len(tasks):
                    tasks[number - 1]["done"] = True
                    save_tasks(tasks)
                    print("Task marked as done.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

    elif choice == "4":
        if not tasks:
            print("No tasks to delete.")
        else:
            for idx, task in enumerate(tasks, start=1):
                status = "✔" if task["done"] else "✘"
                print(f"{idx}. {task['title']} [{status}]")
            try:
                number = int(input("Enter task number to delete: "))
                if 1 <= number <= len(tasks):
                    tasks.pop(number - 1)
                    save_tasks(tasks)
                    print("Task deleted.")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid option.")
