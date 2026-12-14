from django.http import JsonResponse
from django.views.decorators.http import require_GET


@require_GET
def health(request):
    """GET /api/health -> {"status": "ok"}"""
    return JsonResponse({"status": "ok"})
