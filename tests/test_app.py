import unittest
from urllib.parse import quote

from fastapi.testclient import TestClient

from src import app as app_module


class UnregisterFromActivityTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app_module.app)
        self.original_participants = app_module.activities["Chess Club"]["participants"][:]

    def tearDown(self):
        app_module.activities["Chess Club"]["participants"][:] = self.original_participants

    def test_unregister_removes_participant(self):
        email = "michael@mergington.edu"

        response = self.client.delete(
            f"/activities/Chess%20Club/participants/{quote(email, safe='')}"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json(),
            {"message": f"Unregistered {email} from Chess Club"},
        )
        self.assertNotIn(email, app_module.activities["Chess Club"]["participants"])
        self.assertIn("daniel@mergington.edu", app_module.activities["Chess Club"]["participants"])

    def test_unregister_returns_404_for_missing_participant(self):
        email = "not-registered@mergington.edu"
        response = self.client.delete(
            f"/activities/Chess%20Club/participants/{quote(email, safe='')}"
        )

        self.assertEqual(response.status_code, 404)
        self.assertEqual(
            response.json()["detail"],
            "Student is not signed up for this activity",
        )

    def test_unregister_returns_404_for_missing_activity(self):
        response = self.client.delete(
            "/activities/Unknown%20Club/participants/student%40mergington.edu"
        )

        self.assertEqual(response.status_code, 404)
        self.assertEqual(response.json()["detail"], "Activity not found")


if __name__ == "__main__":
    unittest.main()
