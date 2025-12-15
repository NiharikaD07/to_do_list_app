import os
print(f"Current working directory: {os.getcwd()}") 

TODO_FILE = "todo.txt"

def load_tasks():
    """Reads tasks from the todo.txt file."""
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, 'r') as f:
            # Each line represents a task
            return [line.strip() for line in f.readlines()]
    return []

def save_tasks(tasks):
    """Writes the current list of tasks to the todo.txt file."""
    with open(TODO_FILE, 'w') as f:
        for task in tasks:
            f.write(f"{task}\n")

def display_tasks(tasks):
    """Prints all current tasks to the console in a readable format."""
    print("\n--- Current To-Do List ---")
    if not tasks:
        print("Your list is empty! Enjoy the free time.")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")
    print("--------------------------")

def add_task(tasks):
    """Prompts the user to add a new task."""
    new_task = input("Enter a new task: ").strip()
    if new_task:
        tasks.append(f"[ ] {new_task}") # Add a checkbox marker
        save_tasks(tasks)
        print(f"Added task: '{new_task}'")
    else:
        print("Task description cannot be empty.")

def complete_task(tasks):
    """Marks a task as completed by changing the marker."""
    display_tasks(tasks)
    try:
        task_num = int(input("Enter the number of the task to mark as complete: "))
        if 1 <= task_num <= len(tasks):
            # Change the status marker from '[ ]' to '[X]'
            task_index = task_num - 1
            if "[ ]" in tasks[task_index]:
                tasks[task_index] = tasks[task_index].replace("[ ]", "[X]", 1)
                save_tasks(tasks)
                print(f"Task {task_num} marked as complete.")
            else:
                print(f"Task {task_num} is already completed.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def delete_task(tasks):
    """Removes a task entirely from the list."""
    display_tasks(tasks)
    try:
        task_num = int(input("Enter the number of the task to delete: "))
        if 1 <= task_num <= len(tasks):
            removed_task = tasks.pop(task_num - 1)
            save_tasks(tasks)
            print(f"Deleted task: '{removed_task}'")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def main_cli():
    """The main command-line interface loop."""
    tasks = load_tasks()
    while True:
        print("\n===== To-Do List Manager =====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark Task Complete")
        print("4. Delete Task")
        print("5. Quit")
        print("==============================")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == '1':
            display_tasks(tasks)
        elif choice == '2':
            add_task(tasks)
        elif choice == '3':
            complete_task(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            print("Goodbye! Your tasks are saved.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

if __name__ == "__main__":
    main_cli()
