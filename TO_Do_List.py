# Make a To - Do - List :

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
        task = input("Enter your task: ")
        tasks.append({"task": task, "status": "Not Done"})
        print("Task Added Successfully!")

    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks available!")
        else:
            print("\nYour Tasks:")
            for i, t in enumerate(tasks):
                print(i + 1, ":", t["task"], "-", t["status"])

    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to update!")
        else:
            num = int(input("Enter task number to mark completed: "))
            if 1 <= num <= len(tasks):
                tasks[num - 1]["status"] = "Completed"
                print("Task marked as completed!")
            else:
                print("Invalid task number!")

    elif choice == "4":
        if len(tasks) == 0:
            print("No tasks to delete!")
        else:
            num = int(input("Enter task number to delete: "))
            if 1 <= num <= len(tasks):
                tasks.pop(num - 1)
                print("Task deleted successfully!")
            else:
                print("Invalid task number!")

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")