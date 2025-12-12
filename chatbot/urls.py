from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# 👉 This renders your chatbot frontend on the homepage `/`
def chat_view(request):
    return render(request, 'chatbot/index.html')


# 👉 This handles API requests from your frontend
@csrf_exempt
def chat(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_message = data.get("message", "")

            # Temporary response (replace with your AI logic)
            bot_reply = f"Bihari AI says: You said → {user_message}"

            return JsonResponse({"response": bot_reply})

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

    return JsonResponse({"error": "Invalid request"}, status=400)
