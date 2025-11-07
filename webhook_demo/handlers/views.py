from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .utils import verify_github_signature
from .models import ReceivedEvent
import json

GITHUB_SECRET = "mysecret123"  # load from env in production


@csrf_exempt
def webhook_endpoint(request):
    if request.method != "POST":
        return HttpResponse(status=405)

    signature = request.META.get("HTTP_X_HUB_SIGNATURE_256", "")
    body = request.body

    if not verify_github_signature(body, signature, GITHUB_SECRET):
        return JsonResponse({"error": "invalid signature"}, status=401)

    payload = json.loads(body.decode("utf-8"))
    delivery_id = request.META.get("HTTP_X_GITHUB_DELIVERY")

    # ✅ check DB for duplicate events
    if delivery_id:
        obj, created = ReceivedEvent.objects.get_or_create(
            event_id=delivery_id,
            defaults={"provider": "github", "payload": payload},
        )
        if not created:
            # already processed
            return JsonResponse({"status": "duplicate"}, status=200)

    print("Verified GitHub webhook:", payload)
    # Enqueue heavy tasks here (Celery, or spawn background worker)
    return JsonResponse({"status": "ok"}, status=200)
