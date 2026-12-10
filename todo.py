
tasks = []

while True:
    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter a new task: ")
        tasks.append({"task": task, "completed": False})
        print("Task added successfully!")

    elif choice == "2":
        if not tasks:
            print("No tasks available")
        else:
            for i, task in enumerate(tasks, 1):
                status = "Completed" if task["completed"] else "Pending"
                print(i, ".", task["task"], "-", status)

    elif choice == "3":
        for i, task in enumerate(tasks, 1):
            print(i, ".", task["task"])

        try:
            number = int(input("Enter task number: "))
            tasks[number - 1]["completed"] = True
            print("Task marked as completed!")
        except (ValueError, IndexError):
            print("Invalid task number")

    elif choice == "4":
        for i, task in enumerate(tasks, 1):
            print(i, ".", task["task"])

        try:
            number = int(input("Enter task number to delete: "))
            tasks.pop(number - 1)
            print("Task deleted successfully!")
        except (ValueError, IndexError):
            print("Invalid task number")

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice") 