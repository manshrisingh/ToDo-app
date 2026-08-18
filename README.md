# 📝 Simple To-Do List App

A beginner-friendly command-line To-Do list app built with **plain Python** — no libraries, no frameworks, just lists, dictionaries, loops, and functions.

## Features
- Add tasks
- View all tasks
- Mark tasks as done
- Delete tasks
- Tasks are saved to a text file (`tasks.txt`) so they persist between runs

## Requirements
- Python 3.x
- No installation needed — just run it!

## How to Run

```bash
python todo.py
```

You'll see a menu like this:

```
===== TO-DO LIST =====
1. View tasks
2. Add task
3. Mark task as done
4. Delete task
5. Exit
Choose an option (1-5):
```

Just type a number and press Enter.

## How It Works
- Tasks are stored in a simple list of dictionaries: `{"title": "...", "done": True/False}`
- Everything is saved to `tasks.txt` in a simple format so you don't need a database
- Great for beginners learning about loops, functions, and file handling in Python

## Project Structure
```
todo-app-simple/
├── todo.py
├── README.md
└── .gitignore
```

## License
MIT
