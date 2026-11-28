import unittest
from examples.audit_demo import review_guests

class GuestReviewTests(unittest.TestCase):
    def test_threshold(self):
        records = [{"id": "demo", "guest": True, "enabled": True, "days_inactive": 90}]
        self.assertEqual(len(review_guests(records)), 1)

    def test_disabled_and_unknown(self):
        records = [{"id": "a", "guest": True, "enabled": False, "days_inactive": 120},
                   {"id": "b", "guest": True, "enabled": True, "days_inactive": None}]
        self.assertEqual(review_guests(records), [])

    def test_invalid_threshold(self):
        with self.assertRaises(ValueError):
            review_guests([], -1)

if __name__ == "__main__":
    unittest.main()
