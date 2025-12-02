Personal To-Do List Application
This is a simple command-line interface (CLI) application that allows users to manage their personal to-do tasks. Tasks can be added, viewed, marked as completed, and deleted. All tasks are persistently stored in a local JSON file, so your progress is saved between sessions.

Features
Add Task: Create new tasks with a title, description, and category.

View Tasks: Display all existing tasks, showing their title, description, category, and completion status. Tasks are grouped by category for better organization.

Mark Task Completed: Easily mark a task as finished.

Delete Task: Remove tasks from your list.

Categorization: Organize tasks into different categories (e.g., Work, Personal, Urgent).

Persistence: All tasks are automatically saved to tasks.json and loaded when the application starts, ensuring your data is never lost.

Project Structure
/todo_app
├── todo.py         # Main application logic and task management
├── tasks.json      # Stores your tasks data (created automatically if not present)
└── README.md       # This documentation file

How to Run the Application
Prerequisites:

Ensure you have Python 3.x installed on your machine. You can download it from python.org.

Clone or Download:

Download the todo.py and README.md files into a directory on your computer.

Navigate to the Directory:

Open your terminal or command prompt.

Navigate to the directory where you saved the files using the cd command:

cd path/to/your/todo_app

(Replace path/to/your/todo_app with the actual path to your project folder.)

Run the Application:

Execute the todo.py file using Python:

python todo.py

Usage Instructions
Once the application is running, you will see a menu of options:

--- Personal To-Do List Application ---
1. Add New Task
2. View All Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit Application
---------------------------------------
Choose an option:

To Add a Task:

Enter 1 and press Enter.

Follow the prompts to enter the task title, description, and category.

To View All Tasks:

Enter 2 and press Enter.

All your tasks will be listed, grouped by category, showing their status.

To Mark a Task as Completed:

Enter 3 and press Enter.

The application will display a numbered list of tasks.

Enter the number corresponding to the task you wish to mark as completed.

To Delete a Task:

Enter 4 and press Enter.

The application will display a numbered list of tasks.

Enter the number corresponding to the task you wish to delete.

To Exit the Application:

Enter 5 and press Enter.

All your current tasks will be saved to tasks.json before the application closes.

File Handling
The application uses a file named tasks.json to store your task data. This file is automatically created in the same directory as todo.py if it doesn't exist. Please do not manually edit tasks.json while the application is running, as this may lead to data corruption.

Contributing
Feel free to fork this project, suggest improvements, or report issues!

License
This project is open-source and available under the MIT License.