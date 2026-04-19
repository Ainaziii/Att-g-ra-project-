tasks = []

while True:
    print("\n--- To-Do List ---")
    print("1. Add task")
    print("2. Show tasks")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        task = input("Write your task: ")
        tasks.append(task)
        print("Task added!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks yet.")
        else:
            print("\nYour tasks:")
            for task in tasks:
                print("-", task)

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option.")
