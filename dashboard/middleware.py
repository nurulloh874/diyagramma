from django.utils import timezone

class ClientTrackingMiddleware:
    """
    Agar request.user authenticated bo'lsa, uning Client profiliga last_ip va last_login_at yozadi.
    Add this middleware near the end of MIDDLEWARE in settings.py.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        try:
            if request.user.is_authenticated:
                profile = getattr(request.user, "client_profile", None)
                if profile:
                    ip = request.META.get("HTTP_X_FORWARDED_FOR")
                    if ip:
                        ip = ip.split(",")[0].strip()
                    else:
                        ip = request.META.get("REMOTE_ADDR")
                    profile.last_ip = ip
                    profile.last_login_at = timezone.now()
                    profile.save(update_fields=["last_ip", "last_login_at"])
        except Exception:
            pass
        return response
