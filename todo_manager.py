"""
Task Manager Module - Handles all task operations
"""

import json
import os
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional, Union


class Priority(Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class Status(Enum):
    PENDING = "Pending"
    IN_PROGRESS = "In Progress"
    COMPLETED = "Completed"


@dataclass
class Task:
    """Task data structure"""

    id: int
    title: str
    description: str
    priority: Priority
    status: Status
    created_date: str
    due_date: Optional[str]
    category: str

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority.value,
            "status": self.status.value,
            "created_date": self.created_date,
            "due_date": self.due_date,
            "category": self.category,
        }

    @classmethod
    def from_dict(cls, data):
        raw_priority = data.get("priority")
        raw_status = data.get("status")

        return cls(
            id=data["id"],
            title=data.get("title", ""),
            description=data.get("description", ""),
            priority=Priority(raw_priority) if raw_priority else Priority.MEDIUM,
            status=Status(raw_status) if raw_status else Status.PENDING,
            created_date=data.get("created_date", datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
            due_date=data.get("due_date"),
            category=data.get("category", "General"),
        )


class TaskManager:
    """Manages all task operations"""

    def __init__(self, filename: str = "tasks.json"):
        self.filename = self._resolve_path(filename)
        self.tasks: List[Task] = []
        self.next_id = 1
        self.load_tasks()

    @staticmethod
    def _resolve_path(filename: str) -> str:
        if os.path.isabs(filename):
            return filename
        project_dir = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(project_dir, filename)

    @staticmethod
    def _normalize_title(title: str) -> str:
        normalized = str(title or "").strip()
        if not normalized:
            raise ValueError("Task title cannot be empty.")
        return normalized

    @staticmethod
    def _normalize_category(category: str) -> str:
        normalized = str(category or "General").strip()
        return normalized or "General"

    @staticmethod
    def _normalize_enum_name(value: Union[str, Enum], enum_type: type) -> str:
        if isinstance(value, enum_type):
            return value.value
        if value is None:
            raise ValueError(f"{enum_type.__name__} value cannot be empty.")

        normalized = str(value).strip().replace("_", " ")
        normalized = " ".join(part.capitalize() for part in normalized.split())

        if enum_type is Priority:
            if normalized == "High":
                return "High"
            if normalized == "Medium":
                return "Medium"
            if normalized == "Low":
                return "Low"
        if enum_type is Status:
            if normalized == "Pending":
                return "Pending"
            if normalized == "In Progress":
                return "In Progress"
            if normalized == "Completed":
                return "Completed"

        raise ValueError(f"'{value}' is not a valid {enum_type.__name__}")

    @staticmethod
    def _coerce_priority(value: Union[str, Priority]) -> Priority:
        return Priority(TaskManager._normalize_enum_name(value, Priority))

    @staticmethod
    def _coerce_status(value: Union[str, Status]) -> Status:
        return Status(TaskManager._normalize_enum_name(value, Status))

    @staticmethod
    def _validate_due_date(due_date: Optional[str]) -> Optional[str]:
        if due_date is None:
            return None

        cleaned = str(due_date).strip()
        if not cleaned:
            return None

        try:
            datetime.strptime(cleaned, "%Y-%m-%d")
        except ValueError as exc:
            raise ValueError("Due date must be in YYYY-MM-DD format.") from exc

        return cleaned

    def load_tasks(self):
        """Load tasks from JSON file"""
        if not os.path.exists(self.filename):
            return

        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, list):
                self.tasks = []
                self.next_id = 1
                return

            self.tasks = [Task.from_dict(task) for task in data]
            if self.tasks:
                self.next_id = max(task.id for task in self.tasks) + 1
            else:
                self.next_id = 1

        except (json.JSONDecodeError, FileNotFoundError, TypeError, ValueError):
            self.tasks = []
            self.next_id = 1

    def save_tasks(self):
        """Save tasks to JSON file"""
        directory = os.path.dirname(self.filename)
        if directory:
            os.makedirs(directory, exist_ok=True)

        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump([task.to_dict() for task in self.tasks], file, indent=2)

    def add_task(
        self,
        title: str,
        description: str = "",
        priority: Union[str, Priority] = Priority.MEDIUM,
        due_date: Optional[str] = None,
        category: str = "General",
    ) -> Task:
        """Add a new task"""
        normalized_title = self._normalize_title(title)
        normalized_description = str(description or "").strip()
        normalized_priority = self._coerce_priority(priority)
        normalized_due_date = self._validate_due_date(due_date)
        normalized_category = self._normalize_category(category)

        task = Task(
            id=self.next_id,
            title=normalized_title,
            description=normalized_description,
            priority=normalized_priority,
            status=Status.PENDING,
            created_date=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            due_date=normalized_due_date,
            category=normalized_category,
        )
        self.tasks.append(task)
        self.next_id += 1
        self.save_tasks()
        return task

    def update_task(self, task_id: int, **kwargs) -> bool:
        """Update task attributes"""
        task = self.get_task(task_id)
        if not task:
            return False

        for key, value in kwargs.items():
            if key == "priority":
                task.priority = self._coerce_priority(value)
            elif key == "status":
                task.status = self._coerce_status(value)
            elif key == "title":
                task.title = self._normalize_title(value)
            elif key == "description":
                task.description = str(value or "").strip()
            elif key == "due_date":
                task.due_date = self._validate_due_date(value)
            elif key == "category":
                task.category = self._normalize_category(value)
            elif hasattr(task, key):
                setattr(task, key, value)

        self.save_tasks()
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID"""
        task = self.get_task(task_id)
        if task:
            self.tasks.remove(task)
            self.save_tasks()
            return True
        return False

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get task by ID"""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def get_tasks_by_status(self, status: Status) -> List[Task]:
        """Get tasks filtered by status"""
        return [task for task in self.tasks if task.status == status]

    def get_tasks_by_priority(self, priority: Priority) -> List[Task]:
        """Get tasks filtered by priority"""
        return [task for task in self.tasks if task.priority == priority]

    def get_tasks_by_category(self, category: str) -> List[Task]:
        """Get tasks filtered by category"""
        return [task for task in self.tasks if task.category.lower() == category.lower()]

    def get_all_tasks(self, sort_by: str = "priority") -> List[Task]:
        """Get all tasks with sorting"""
        if sort_by == "priority":
            priority_order = {Priority.HIGH: 0, Priority.MEDIUM: 1, Priority.LOW: 2}
            return sorted(self.tasks, key=lambda t: priority_order[t.priority])
        if sort_by == "date":
            return sorted(self.tasks, key=lambda t: t.created_date, reverse=True)
        if sort_by == "due_date":
            return sorted(self.tasks, key=lambda t: t.due_date if t.due_date else "9999-12-31")
        return self.tasks

    def get_statistics(self) -> Dict:
        """Get task statistics"""
        total = len(self.tasks)
        completed = len(self.get_tasks_by_status(Status.COMPLETED))
        pending = len(self.get_tasks_by_status(Status.PENDING))
        in_progress = len(self.get_tasks_by_status(Status.IN_PROGRESS))

        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "in_progress": in_progress,
            "completion_rate": (completed / total * 100) if total > 0 else 0,
        }