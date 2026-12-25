# CODSOFT TASK 1 – TO-DO LIST APPLICATION

## Project Description

The To-Do List Application is a Python-based console application developed as part of the CODSOFT Python Programming Internship.

This application helps users manage their daily tasks by allowing them to add, view, mark tasks as completed, and delete tasks.

The application uses JSON file storage to save task information, ensuring that tasks remain available even after closing and restarting the program.

## Features

- **Add Task:** Add new tasks to the To-Do List.
- **View Tasks:** Display all saved tasks with their completion status.
- **Mark as Completed:** Update a task's status from Pending to Completed.
- **Delete Task:** Remove unwanted tasks from the list.
- **Data Persistence:** Save and retrieve tasks using a JSON file.
- **Input Validation:** Handle empty task names and invalid task numbers.
- **Error Handling:** Handle empty or corrupted JSON files.

## Technologies Used

- Python 3
- JSON
- OS Module

## Project Structure

```text
Task_1 - To_Do_List/
│
├── main.py
├── tasks.json
└── README.md
```

## How to Run

1. Make sure Python 3 is installed on your system.
2. Open the project folder in VS Code or a terminal.
3. Run the following command:

```bash
python main.py
```

4. Select an option from the To-Do List menu.
5. Follow the instructions displayed on the screen.

## Menu Options

```text
1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Delete Task
5. Exit
```

## Data Storage

The application uses a JSON file named `tasks.json` to store task information.

Each task contains:

- Task description
- Completion status (`True` or `False`)

The application automatically loads previously saved tasks when it starts and updates the JSON file whenever tasks are added, completed, or deleted.

## Learning Outcomes

Through this project, I practised:

- Python functions
- Lists and dictionaries
- Loops and conditional statements
- User input handling
- Exception handling using `try-except`
- File handling
- JSON data storage and retrieval
- Basic CRUD operations

## Internship Details

**Internship:** CODSOFT Python Programming Internship  
**Batch:** DEC BATCH C41  
**Task:** Task 1 – To-Do List Application

## Author

**Ganesh Ala**

GitHub: [Ganesh-Ala](https://github.com/Ganesh-Ala)