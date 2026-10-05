"""Launcher for the To-Do List desktop application."""

import tkinter as tk

from todo_gui import TodoGUI


def main() -> None:
    root = tk.Tk()
    app = TodoGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
