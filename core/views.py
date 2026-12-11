import logging

from django.db import connection
from django.http import JsonResponse

logger = logging.getLogger(__name__)


def healthz(request):
    """Liveness/readiness probe: verifies the app can reach the database."""
    try:
        connection.ensure_connection()
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()
        return JsonResponse({"ok": True, "database": "ok"})
    except Exception:
        logger.exception("Health check failed")
        return JsonResponse({"ok": False, "database": "error"}, status=503)
