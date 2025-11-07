import hmac
import hashlib

def verify_github_signature(request_body: bytes, header_signature: str, secret: str) -> bool:
    """
    header_signature example: 'sha256=...'
    """
    if not header_signature:
        return False
    try:
        algo, signature = header_signature.split("=", 1)
    except ValueError:
        return False
    if algo != "sha256":
        return False
    mac = hmac.new(secret.encode("utf-8"), msg=request_body, digestmod=hashlib.sha256)
    expected = mac.hexdigest()
    # Use constant time compare
    return hmac.compare_digest(expected, signature)
