from django.urls import path
from . import views, api

urlpatterns = [
    path("", views.chat_page, name="chat_page"),
    path("api/ingest/", api.ingest, name="api_ingest"),
    path("api/chat/", api.chat, name="api_chat"),
]
