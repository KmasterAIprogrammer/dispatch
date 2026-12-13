import unittest
from unittest.mock import patch
from fastapi.testclient import TestClient
from app import app


class ApiTests(unittest.TestCase):
    client = TestClient(app)

    def ask(self, q, **kwargs):
        response = self.client.post("/api", json=dict(q=q, **kwargs))
        self.assertEqual(response.status_code, 200)
        return response.json()

    def test_home(self):
        self.assertIn("<form", self.client.get("/").text)
        self.assertEqual(self.client.get("/ui/app.js").status_code, 200)

    def test_empty(self):
        self.assertEqual(self.client.post("/api", json={"q": ""}).status_code, 422)

    def test_amount(self):
        self.assertIn("267.00", self.ask("Please quote 3 chairs")["draft"])

    def test_shortage(self):
        self.assertFalse(self.ask("Quote 20 lamps")["ready"])

    def test_uncertainty(self):
        self.assertFalse(self.ask("xyz")["ready"])

    def test_multiple(self):
        self.assertFalse(self.ask("Quote 2 chairs and 2 lamps")["ready"])
