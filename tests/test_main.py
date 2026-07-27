import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from main import completion_percentage, status_counts, tasks_by_priority


class TaskTrackerTests(unittest.TestCase):
    def setUp(self):
        self.tasks = [
            {"title": "Plan", "status": "done", "priority": "high"},
            {"title": "Build", "status": "in_progress", "priority": "high"},
            {"title": "Test", "status": "todo", "priority": "medium"},
            {"title": "Document", "status": "done", "priority": "low"},
        ]

    def test_status_counts(self):
        result = status_counts(self.tasks)
        self.assertEqual(result["done"], 2)
        self.assertEqual(result["in_progress"], 1)
        self.assertEqual(result["todo"], 1)

    def test_completion_percentage(self):
        self.assertEqual(completion_percentage(self.tasks), 50.0)
        self.assertEqual(completion_percentage([]), 0.0)

    def test_priority_filter(self):
        result = tasks_by_priority(self.tasks, "high")
        self.assertEqual(len(result), 2)


if __name__ == "__main__":
    unittest.main()
