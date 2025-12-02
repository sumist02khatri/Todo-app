import json
import os

# Define the path for the tasks file
TASKS_FILE = 'tasks.json'

class Task:
    """
    Represents a single task in the to-do list.

    Attributes:
        title (str): The title of the task.
        description (str): A detailed description of the task.
        category (str): The category the task belongs to (e.g., Work, Personal, Urgent).
        completed (bool): True if the task is completed, False otherwise.
    """
    def __init__(self, title, description, category, completed=False):
        self.title = title
        self.description = description
        self.category = category
        self.completed = completed

    def mark_completed(self):
        """Marks the task as completed."""
        self.completed = True
        print(f"Task '{self.title}' marked as completed.")

    def __str__(self):
        """Returns a string representation of the task."""
        status = "Completed" if self.completed else "Pending"
        return (f"Title: {self.title}\n"
                f"  Description: {self.description}\n"
                f"  Category: {self.category}\n"
                f"  Status: {status}\n")

def save_tasks(tasks):
    """
    Saves the list of tasks to a JSON file.

    Args:
        tasks (list): A list of Task objects to be saved.
    """
    try:
        # Convert Task objects to dictionaries for JSON serialization
        # We use __dict__ to get all attributes of the object
        task_data = [task.__dict__ for task in tasks]
        with open(TASKS_FILE, 'w') as f:
            json.dump(task_data, f, indent=4) # Use indent for pretty printing
        print("Tasks saved successfully.")
    except IOError as e:
        print(f"Error saving tasks: {e}")

def load_tasks():
    """
    Loads tasks from a JSON file.

    Returns:
        list: A list of Task objects loaded from the file. Returns an empty list
              if the file does not exist or an error occurs during loading.
    """
    tasks = []
    if not os.path.exists(TASKS_FILE):
        print(f"'{TASKS_FILE}' not found. Starting with an empty task list.")
        return []
    try:
        with open(TASKS_FILE, 'r') as f:
            task_data = json.load(f)
            # Reconstruct Task objects from the loaded dictionaries
            for data in task_data:
                tasks.append(Task(**data))
        print("Tasks loaded successfully.")
    except FileNotFoundError:
        print(f"'{TASKS_FILE}' not found. Starting with an empty task list.")
    except json.JSONDecodeError:
        print(f"Error decoding JSON from '{TASKS_FILE}'. File might be corrupted. Starting with an empty task list.")
    except Exception as e:
        print(f"An unexpected error occurred while loading tasks: {e}")
    return tasks

def add_task(tasks):
    """
    Prompts the user for task details and adds a new task to the list.

    Args:
        tasks (list): The current list of Task objects.
    """
    print("\n--- Add New Task ---")
    title = input("Enter task title: ").strip()
    if not title:
        print("Task title cannot be empty. Task not added.")
        return

    description = input("Enter task description: ").strip()
    category = input("Enter task category (e.g., Work, Personal, Urgent): ").strip()
    if not category:
        category = "General" # Default category if none provided

    new_task = Task(title, description, category)
    tasks.append(new_task)
    print(f"Task '{title}' added successfully!")

def view_tasks(tasks):
    """
    Displays all tasks in the list, categorized and with their status.

    Args:
        tasks (list): The current list of Task objects.
    """
    if not tasks:
        print("\nNo tasks to display. Your to-do list is empty!")
        return

    print("\n--- Your To-Do List ---")
    # Group tasks by category for better readability
    categorized_tasks = {}
    for i, task in enumerate(tasks):
        if task.category not in categorized_tasks:
            categorized_tasks[task.category] = []
        categorized_tasks[task.category].append((i, task))

    for category, task_list in categorized_tasks.items():
        print(f"\nCategory: {category}")
        print("-" * (len(category) + 10))
        for i, task in task_list:
            status = "✅ Completed" if task.completed else "⏳ Pending"
            print(f"  [{i + 1}] {task.title} ({status})")
            print(f"      Description: {task.description}")
        print("-" * (len(category) + 10))


def mark_task_completed(tasks):
    """
    Allows the user to mark a task as completed by its index.

    Args:
        tasks (list): The current list of Task objects.
    """
    if not tasks:
        print("\nNo tasks to mark. Your to-do list is empty!")
        return

    view_tasks_for_selection(tasks) # Show tasks with numbers for selection
    try:
        task_index = int(input("Enter the number of the task to mark as completed: ")) - 1
        if 0 <= task_index < len(tasks):
            tasks[task_index].mark_completed()
            save_tasks(tasks) # Save changes immediately
        else:
            print("Invalid task number. Please try again.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def delete_task(tasks):
    """
    Allows the user to delete a task by its index.

    Args:
        tasks (list): The current list of Task objects.
    """
    if not tasks:
        print("\nNo tasks to delete. Your to-do list is empty!")
        return

    view_tasks_for_selection(tasks) # Show tasks with numbers for selection
    try:
        task_index = int(input("Enter the number of the task to delete: ")) - 1
        if 0 <= task_index < len(tasks):
            deleted_task = tasks.pop(task_index)
            print(f"Task '{deleted_task.title}' deleted successfully!")
            save_tasks(tasks) # Save changes immediately
        else:
            print("Invalid task number. Please try again.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def view_tasks_for_selection(tasks):
    """
    Helper function to display tasks with their numerical index for selection.
    """
    if not tasks:
        return
    print("\n--- Select a Task ---")
    for i, task in enumerate(tasks):
        status = "Completed" if task.completed else "Pending"
        print(f"[{i + 1}] {task.title} (Category: {task.category}, Status: {status})")
    print("---------------------")

def main():
    """
    The main function that runs the To-Do List Application.
    It provides a command-line interface for user interaction.
    """
    tasks = load_tasks() # Load tasks when the application starts

    while True:
        print("\n--- Personal To-Do List Application ---")
        print("1. Add New Task")
        print("2. View All Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit Application")
        print("---------------------------------------")

        choice = input("Choose an option: ").strip()

        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            view_tasks(tasks)
        elif choice == '3':
            mark_task_completed(tasks)
        elif choice == '4':
            delete_task(tasks)
        elif choice == '5':
            save_tasks(tasks) # Save tasks before exiting
            print("Exiting To-Do List Application. Goodbye!")
            break
        else:
            print("Invalid option. Please choose a number from 1 to 5.")

if __name__ == "__main__":
    main()
