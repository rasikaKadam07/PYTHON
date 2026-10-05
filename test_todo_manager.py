import os
import tempfile
import unittest

from todo_manager import TaskManager


class TaskManagerValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.task_file = os.path.join(self.temp_dir.name, "tasks.json")
        self.manager = TaskManager(self.task_file)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_add_task_rejects_blank_title(self):
        with self.assertRaises(ValueError):
            self.manager.add_task("   ")

    def test_update_task_rejects_invalid_priority(self):
        task = self.manager.add_task("Write report")
        with self.assertRaises(ValueError):
            self.manager.update_task(task.id, priority="bogus")

    def test_update_task_rejects_invalid_status(self):
        task = self.manager.add_task("Review PR")
        with self.assertRaises(ValueError):
            self.manager.update_task(task.id, status="bogus")


if __name__ == "__main__":
    unittest.main()
