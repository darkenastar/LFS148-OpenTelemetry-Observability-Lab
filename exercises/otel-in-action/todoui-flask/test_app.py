"""Checks that the list page stays up when the todo service misbehaves."""

import unittest
from unittest.mock import Mock, patch

import requests

import app as todo_app


class IndexFailureBannerTests(unittest.TestCase):
    def setUp(self):
        self.client = todo_app.app.test_client()

    @patch("app.requests.get")
    def test_lists_todos_when_backend_returns_json(self, mock_get):
        response = Mock(status_code=200, text='["write tests"]')
        response.json.return_value = ["write tests"]
        mock_get.return_value = response

        page = self.client.get("/")

        self.assertEqual(page.status_code, 200)
        self.assertIn(b"write tests", page.data)
        self.assertNotIn(b"unreachable", page.data)

    @patch("app.requests.get")
    def test_shows_status_when_backend_returns_an_error(self, mock_get):
        mock_get.return_value = Mock(status_code=503, text="unavailable")

        page = self.client.get("/")

        self.assertEqual(page.status_code, 200)
        self.assertIn(b"HTTP 503", page.data)
        self.assertNotIn(b"You have no ToDos", page.data)

    @patch("app.requests.get")
    def test_shows_message_when_backend_is_down(self, mock_get):
        mock_get.side_effect = requests.ConnectionError("connection refused")

        page = self.client.get("/")

        self.assertEqual(page.status_code, 200)
        self.assertIn(b"unreachable", page.data)
        self.assertNotIn(b"You have no ToDos", page.data)

    @patch("app.requests.get")
    def test_shows_message_when_body_is_not_a_list(self, mock_get):
        response = Mock(status_code=200, text='{"oops": true}')
        response.json.return_value = {"oops": True}
        mock_get.return_value = response

        page = self.client.get("/")

        self.assertEqual(page.status_code, 200)
        self.assertIn(b"could not read", page.data)


if __name__ == "__main__":
    unittest.main()
