from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt, csrf_protect
from django.views.decorators.http import require_http_methods, require_GET, require_POST
from django.shortcuts import render, redirect
from django.views.decorators.cache import never_cache
from django.template.loader import render_to_string
from django.views.decorators.csrf import ensure_csrf_cookie
import json
import logging
from .groq_client import GroqClient

# Set up logging
logger = logging.getLogger(__name__)

@csrf_exempt
@require_http_methods(["POST"])
def chat(request):
    try:
        data = json.loads(request.body)
        user_message = data.get('message', '').strip()
        
        if not user_message:
            return JsonResponse(
                {"error": "Message is required"}, 
                status=400
            )
        
        groq_client = GroqClient()
        response = groq_client.get_chat_response(user_message)
        
        if 'error' in response:
            return JsonResponse(
                {"error": response['error']}, 
                status=500
            )
            
        return JsonResponse({"reply": response['reply']})
        
    except json.JSONDecodeError:
        return JsonResponse(
            {"error": "Invalid JSON"}, 
            status=400
        )
    except Exception as e:
        return JsonResponse(
            {"error": str(e)}, 
            status=500
        )

@never_cache
@ensure_csrf_cookie
def chat_view(request):
    """Render the main chat interface with proper viewport settings"""
    context = {
        'title': 'AI Bihari - Your Smart Assistant',
        'description': 'Smart AI with a Bihari Heart',
        'viewport': 'width=device-width, initial-scale=1.0, maximum-scale=5.0, user-scalable=yes',
    }
    response = render(request, 'chatbot/index.html', context)
    # Add security headers
    response['X-Content-Type-Options'] = 'nosniff'
    response['X-Frame-Options'] = 'SAMEORIGIN'
    response['X-XSS-Protection'] = '1; mode=block'
    return response
