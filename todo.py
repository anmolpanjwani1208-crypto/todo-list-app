todo_list = []

def show_menu():
    print("\n----- TO-DO LIST APP -----")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")

while True:
    show_menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter task: ")
        todo_list.append(task)
        print("Task added!")

    elif choice == "2":
        print("\nYour Tasks:")
        if len(todo_list) == 0:
            print("No tasks available.")
        else:
            for i, task in enumerate(todo_list, start=1):
                print(f"{i}. {task}")

    elif choice == "3":
        print("\nEnter task number to delete:")
        task_no = int(input())
        if 0 < task_no <= len(todo_list):
            removed = todo_list.pop(task_no-1)
            print(f"Removed: {removed}")
        else:
            print("Invalid task number")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid input, try again.")