import base64
import csv
import io
import tempfile
import unittest
from pathlib import Path

from office_hours.app import connect_db, create_app


class GenderSurveyTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.database = str(Path(self.temp.name) / "bookings.sqlite3")
        app = create_app({
            "TESTING": True,
            "DATABASE": self.database,
            "UPLOAD_DIR": str(Path(self.temp.name) / "uploads"),
            "SIGNING_KEY": "a-test-secret-key-longer-than-thirty-two-chars",
            "ADMIN_PASSWORD": "owner-test-password",
        })
        self.client = app.test_client()
        self.answers = {
            "respondent_gender": "woman",
            "career_agree": "agree",
            "career_all": "60",
            "career_men": "25",
            "career_women": "80",
            "childcare_agree": "disagree",
            "childcare_all": "65",
            "childcare_men": "50",
            "childcare_women": "75",
        }

    def test_submit_stores_only_answers_and_estimates(self):
        response = self.client.post("/api/gender-survey/submit", data=self.answers)
        self.assertEqual(response.status_code, 303)
        self.assertEqual(response.headers["Location"], "/gender-survey-confirmed")
        with connect_db(self.database) as db:
            columns = {row["name"] for row in db.execute("PRAGMA table_info(gender_survey_responses)")}
            self.assertEqual(columns, set(self.answers))
            row = db.execute("SELECT * FROM gender_survey_responses").fetchone()
            self.assertEqual(tuple(row), ("woman", 1, 60, 25, 80, 0, 65, 50, 75))

    def test_invalid_values_and_cross_site_posts_are_rejected(self):
        invalid = dict(self.answers, career_men="101")
        self.assertEqual(self.client.post("/api/gender-survey/submit", data=invalid).status_code, 400)
        missing_overall = dict(self.answers)
        del missing_overall["career_all"]
        self.assertEqual(self.client.post("/api/gender-survey/submit", data=missing_overall).status_code, 400)
        self.assertEqual(self.client.post("/api/gender-survey/submit", data=self.answers,
                                          headers={"Origin": "https://other.example"}).status_code, 403)
        self.assertEqual(self.client.post("/api/gender-survey/submit", data=dict(self.answers, website="spam")).status_code, 400)
        with connect_db(self.database) as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM gender_survey_responses").fetchone()[0], 0)

    def test_export_requires_owner_password(self):
        self.client.post("/api/gender-survey/submit", data=self.answers)
        path = "/api/gender-survey/admin/export.csv"
        self.assertEqual(self.client.get(path).status_code, 401)
        auth = base64.b64encode(b"lukas:owner-test-password").decode()
        response = self.client.get(path, headers={"Authorization": f"Basic {auth}"})
        self.assertEqual(response.status_code, 200)
        rows = list(csv.DictReader(io.StringIO(response.get_data(as_text=True))))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["career_all"], "60")
        self.assertEqual(rows[0]["career_women"], "80")
        self.assertEqual(rows[0]["childcare_agree"], "0")


if __name__ == "__main__":
    unittest.main()
