import unittest
from pydantic import ValidationError
from app import ActionItem, Extraction, validate_evidence, issue_key, open_db, reserve


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.item = ActionItem(title="Fix timeout", description="Add timeout", owner=None,
                               due_date=None, evidence="I will fix timeout.")

    def test_evidence(self):
        result = Extraction(items=[self.item])
        self.assertEqual(validate_evidence(result, "I will fix timeout."), result)
        with self.assertRaises(ValueError):
            validate_evidence(result, "Unrelated")

    def test_invalid_date(self):
        with self.assertRaises(ValidationError):
            ActionItem(**{**self.item.model_dump(), "due_date": "tomorrow"})

    def test_duplicate_reservation(self):
        with open_db(":memory:") as db:
            key = issue_key("owner/repo", "m1", self.item)
            self.assertTrue(reserve(db, key))
            self.assertFalse(reserve(db, key))

    def test_meeting_isolation(self):
        self.assertNotEqual(issue_key("owner/repo", "m1", self.item),
                            issue_key("owner/repo", "m2", self.item))


if __name__ == "__main__":
    unittest.main()
