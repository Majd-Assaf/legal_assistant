from django.shortcuts import render

# Create your views here.


def chat_page(request):
    # The templates directory is configured as BASE_DIR / "chatbot" / "templates"
    # So the correct template reference is "chatbot/chat.html"
    return render(request, "chatbot/chat.html")
