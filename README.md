# 📝 To-Do List Application

## 📋 Project Overview
A polished Python task manager with both a command-line interface and a graphical user interface. It helps users organize tasks by priority, status, due date, and category while saving everything in a local JSON file.

## ✨ Features

- ✅ Create, update, delete, and review tasks
- 🎯 Priority levels: High, Medium, and Low
- 📊 Status tracking: Pending, In Progress, and Completed
- 📅 Optional due dates and category grouping
- 🔍 Search and filter by status, priority, or category
- 📈 Statistics for completion rate and priority distribution
- 💾 Automatic local persistence using JSON

## 🚀 Quick Start

### Requirements
- Python 3.8+
- Tkinter is included with most Python desktop installs

### Run the app
```bash
cd "path/to/project"
python todo_gui.py
```

Or for the terminal version:

```bash
cd "path/to/project"
python todo_cli.py
```

### Linux note
If Tkinter is missing:

```bash
sudo apt-get install python3-tk
```

## 📁 Project Structure

```text
Task_1_to_do_list/
├── todo_manager.py   # Core task logic and JSON persistence
├── todo_cli.py       # Terminal interface
├── todo_gui.py       # Desktop GUI
├── test_todo_manager.py
├── tasks.json        # Auto-created when tasks are saved
├── requirements.txt
├── README.md
└── todo_app.py      # Optional launcher entrypoint
```

## 🧪 Validation
The project includes automated checks for invalid task input and enum validation:

```bash
python -m unittest -v
```

## 💻 Usage

### GUI version
- Click Add Task to create a task
- Select a task to edit details on the right panel
- Use the status and priority controls to update task state
- Filter using the search box and dropdown
- View statistics from the statistics panel

### CLI version
Main menu options:
1. Add task
2. View tasks
3. Update task
4. Delete task
5. Filter tasks
6. View statistics
7. Manage categories
8. Save and exit

## 🔧 Technical Details
- Python standard library only
- Dataclasses for structured task data
- Enum-based priority and status validation
- JSON persistence with robust error handling
- Input validation to prevent empty titles or invalid enum values

## 📌 Notes
This project is designed to be easy to extend, and the core logic is kept in the task manager layer so the CLI and GUI stay consistent.
