from django.test import TestCase, Client
from django.urls import reverse, resolve
from . import views


class ChatbotRoutesAndViewsTests(TestCase):
    def setUp(self):
        self.client = Client()

    # Behaviors:
    # 1. Should resolve root chatbot path to chat_page view
    # 2. Should render chat_page template and return 200
    # 3. Should include api_ingest and api_chat routes
    # 4. Should return 404 for unknown route under chatbot
    # 5. Should serve chatbot root via project-level include

    def test_root_resolves_to_chat_page_view(self):
        resolver = resolve("/chatbot/")
        self.assertEqual(resolver.func, views.chat_page)

    def test_chat_page_renders_template_and_status_200(self):
        url = reverse("chat_page")
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        # Template path used in render is templates/chatbot/chat.html via settings
        self.assertIn("text/html", response.headers.get("Content-Type", ""))

    def test_api_routes_are_present(self):
        # Ensure named routes exist even if views are not implemented yet
        ingest_url = reverse("api_ingest")
        chat_url = reverse("api_chat")
        self.assertTrue(ingest_url.endswith("/chatbot/api/ingest/"))
        self.assertTrue(chat_url.endswith("/chatbot/api/chat/"))

    def test_unknown_route_under_chatbot_returns_404(self):
        response = self.client.get("/chatbot/unknown/")
        self.assertEqual(response.status_code, 404)

    def test_project_includes_chatbot_urls(self):
        # Accessing /chatbot/ should be routed from project urls include
        response = self.client.get("/chatbot/")
        self.assertEqual(response.status_code, 200)
