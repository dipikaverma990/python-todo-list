work = ["cleaning", "cooking", "breakfast"]

while True:
    print("\n--- TO DO LIST ---")
    print("1. View Tasks")
    print("2. Complete Task")
    print("3. Exit")

    choice = input("Enter your choice: ").lower( )
   

    if choice == "1":
        if work:
            print("Tasks:", work)
        else:
            print("No tasks remaining!")

    elif choice == "2":
        task = input("Enter completed task: ").lower()

        if task in work:
            work.remove(task)
            print(f"{task} completed successfully!")
        else:
            print("Task not found!")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")

    if len(work) == 0:
        print("🎉 All tasks completed!")
        break