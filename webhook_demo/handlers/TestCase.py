from django.test import TestCase, Client
import hmac, hashlib, json
from django.urls import reverse

class WebhookTest(TestCase):
    def test_github_webhook_valid_signature(self):
        client = Client()
        payload = {"action":"ping"}
        body = json.dumps(payload).encode("utf-8")
        secret = "your_github_secret_here"
        sig = "sha256=" + hmac.new(secret.encode(), body, hashlib.sha256).hexdigest()
        res = client.post(reverse("webhook"), data=body,
                          content_type="application/json",
                          HTTP_X_HUB_SIGNATURE_256=sig)
        self.assertEqual(res.status_code, 200)
