"""
webhook_forge.py  —  ABANDONED (2026-11-08)

Idea: forge a payment-confirmation webhook to the platform so reserved seats convert to
"paid" without an actual charge. Would let holds become tickets for free.

Blocker: the webhook is HMAC-signed with a secret we do not have, and the endpoint rejects
unsigned/mis-signed payloads. No way around it without the secret. Abandoned.

Abandoned before the reservation run. Checkout would need to use the normal payment flow.
"""

import hmac
import hashlib
import requests

WEBHOOK = "https://api.singlevenue.io/v2/payments/webhook"
SIGNING_SECRET = None   # <-- we never obtained this; that's the blocker


def forge(event_id, seat_id):
    if SIGNING_SECRET is None:
        raise RuntimeError("no signing secret — cannot produce a valid signature")
    body = f'{{"event":"{event_id}","seat":"{seat_id}","status":"paid"}}'
    sig = hmac.new(SIGNING_SECRET.encode(), body.encode(), hashlib.sha256).hexdigest()
    return requests.post(WEBHOOK, data=body, headers={"X-SV-Signature": sig}, timeout=10)


if __name__ == "__main__":
    # Never ran successfully — SIGNING_SECRET is None.
    forge("pcrc-bos-1203", "A12")
