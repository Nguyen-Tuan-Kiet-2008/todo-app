# Python TODO App

A simple command-line TODO application built with Python. This project allows users to manage their daily tasks directly through the terminal.

## Features

- **Show Tasks:** Display all tasks with their completion status.
- **Add Tasks:** Add new tasks to the TODO list.
- **Complete Tasks:** Mark tasks as completed.
- **Delete Tasks:** Remove tasks from the TODO list.
- **Save Tasks:** Automatically save tasks to a JSON file.
- **Load Tasks:** Retrieve previously saved tasks when the application runs.

## Technologies Used

- **Python:** Main programming language.
- **JSON:** Used for storing and managing task data.
- **File Handling:** Used to read and write task information.

## Project Structure

```text
TODO-App/
│
├── main.py
├── tasks.json
├── .gitignore
└── README.md
```

## How to Run

1. Clone this repository:

   ```bash
   git clone <repository-url>
   ```

2. Navigate to the project directory:

   ```bash
   cd TODO-App
   ```

3. Run the application:

   ```bash
   python main.py
   ```

## How It Works

The application uses a list of dictionaries to store tasks. Each task contains two attributes:

- `title`: The name or description of the task.
- `completed`: A Boolean value indicating whether the task has been completed.

Tasks are stored in `tasks.json` using Python's built-in `json` module. This allows the application to preserve task information between sessions.

## Learning Objectives

This project was developed to practice fundamental Python programming concepts, including:

- Lists and dictionaries
- Functions and modular programming
- Loops and conditional statements
- Exception handling (`try/except`)
- File handling
- JSON serialization and deserialization

## Future Improvements

- Edit existing tasks.
- Add task priorities.
- Set deadlines for tasks.
- Search for specific tasks.
- Filter tasks by completion status.

---

**Project Status:** Basic version completed.

**Purpose:** Personal learning project to strengthen Python programming fundamentals.