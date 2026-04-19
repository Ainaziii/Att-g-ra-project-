# Simple To-Do List Program

tasks = []

while True:
    # Show the menu
    print("\n--- To-Do List ---")
    print("1. Add task")
    print("2. Show tasks")
    print("3. Delete task")
    print("4. Exit")

    # Get user choice
    choice = input("Choose an option: ")

    # Add a new task
    if choice == "1":
        task = input("Write your task: ")
        tasks.append(task)
        print("Task added!")

    # Show all tasks
    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks yet.")
        else:
            print("\nYour tasks:")
            for task in tasks:
                print("-", task)

    # Delete a task by number
    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to delete.")
        else:
            for i, task in enumerate(tasks):
                print(i + 1, "-", task)

            number = int(input("Enter task number to delete: "))
            # Check that the number is valid
            if 1 <= number <= len(tasks):
                tasks.pop(number - 1)
                print("Task deleted.")
            else:
                print("Invalid task number.")

    # Exit the program
    elif choice == "4":
        print("Goodbye!")
        break

    # Invalid menu option
    else:
        print("Invalid option.")
