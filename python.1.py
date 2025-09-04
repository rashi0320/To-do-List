# A simple To-Do List application in Python

def main():
    """Main function to run the To-Do List application."""
    tasks = []  # A list to store our tasks

    print("Welcome to your To-Do List!")

    while True:
        print("\nWhat would you like to do?")
        print("1. Add a task")
        print("2. View all tasks")
        print("3. Mark a task as complete")
        print("4. Delete a task")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            mark_complete(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            print("Goodbye! 👋")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

def add_task(tasks):
    """Adds a new task to the list."""
    task = input("Enter the task: ")
    tasks.append({"task": task, "completed": False})
    print(f"'{task}' has been added to your list.")

def view_tasks(tasks):
    """Displays all tasks in the list."""
    if not tasks:
        print("Your to-do list is empty. Time to add a task! 📝")
        return

    print("\n--- Your To-Do List ---")
    for i, item in enumerate(tasks):
        status = "✔️" if item["completed"] else "❌"
        print(f"{i + 1}. [{status}] {item['task']}")
    print("-----------------------")

def mark_complete(tasks):
    """Marks a task as complete."""
    view_tasks(tasks)
    try:
        task_num = int(input("Enter the number of the task to mark as complete: ")) - 1
        if 0 <= task_num < len(tasks):
            tasks[task_num]["completed"] = True
            print(f"Task '{tasks[task_num]['task']}' has been marked as complete. 🎉")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def delete_task(tasks):
    """Deletes a task from the list."""
    view_tasks(tasks)
    try:
        task_num = int(input("Enter the number of the task to delete: ")) - 1
        if 0 <= task_num < len(tasks):
            removed_task = tasks.pop(task_num)
            print(f"Task '{removed_task['task']}' has been deleted.🗑️")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

if __name__ == "__main__":
    main()