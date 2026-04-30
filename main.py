from tasks import Task
from storage import save_tasks, load_tasks


def show_menu():
    print("\n--- TO-DO APP ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Mark Task Done")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. Clear All Tasks")
    print("7. Exit")


def main():
    raw_tasks = load_tasks()
    tasks = [Task(*task) for task in raw_tasks]

    while True:
        show_menu()
        choice = input("Enter choice: ")

        if choice == "1":
            if not tasks:
                print("No tasks available.")
            for i, task in enumerate(tasks):
                print(f"{i + 1}. {task}")

        elif choice == "2":
            title = input("Enter task: ")
            priority = input("Enter priority (High/Low): ")
            tasks.append(Task(title, priority=priority))

        elif choice == "3":
            index = int(input("Enter task number: ")) - 1
            if 0 <= index < len(tasks):
                tasks[index].mark_done()

        elif choice == "4":
            index = int(input("Enter task number: ")) - 1
            if 0 <= index < len(tasks):
                tasks.pop(index)

        elif choice == "5":
            keyword = input("Enter keyword to search: ")
            for task in tasks:
                if keyword.lower() in task.title.lower():
                    print(task)

        elif choice == "6":
            confirm = input("Are you sure? (yes/no): ")
            if confirm.lower() == "yes":
                tasks.clear()
                print("All tasks deleted!")

        elif choice == "7":
            save_tasks(tasks)
            print("Tasks saved. Goodbye!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()