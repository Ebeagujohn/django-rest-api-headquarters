from typing import Any


class RequestLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        print(f"🚨[GUARD INTERCEPT]Incoming Visitor! Method: {request.method} | Path{request.path}")
        response = self.get_response(request)
        print(f"✅[GUARD EXIT] Visitor processed. Response Status Code: {response.status_code}")
        
        return response