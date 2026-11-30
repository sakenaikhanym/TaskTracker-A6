import tempfile
import unittest
from pathlib import Path
from tracker import TaskTracker

class TrackerTests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.tracker = TaskTracker(Path(self.dir.name) / "tasks.json")

    def test_add_and_list(self):
        self.assertEqual(self.tracker.add("Study")["id"], 1)
        self.assertEqual(len(self.tracker.list_tasks()), 1)

    def test_complete(self):
        self.tracker.add("Study")
        self.assertTrue(self.tracker.complete(1))
        self.assertTrue(self.tracker.list_tasks()[0]["done"])

    def test_delete(self):
        self.tracker.add("Study")
        self.assertTrue(self.tracker.delete(1))
        self.assertEqual(self.tracker.list_tasks(), [])

    def test_missing_item_not_completed(self):
        self.assertFalse(self.tracker.complete(99))

    def test_missing_item_not_deleted(self):
        self.assertFalse(self.tracker.delete(99))

    def test_unique_id_after_delete(self):
        self.tracker.add("First")
        self.tracker.add("Second")
        self.tracker.delete(1)
        self.assertEqual(self.tracker.add("Third")["id"], 3)

    def test_blank_title_rejected(self):
        with self.assertRaises(ValueError):
            self.tracker.add("   ")

    def test_non_string_title_rejected(self):
        with self.assertRaises(ValueError):
            self.tracker.add(None)

    def test_title_stripped(self):
        self.assertEqual(self.tracker.add("  Study  ")["title"], "Study")

if __name__ == "__main__":
    unittest.main()
