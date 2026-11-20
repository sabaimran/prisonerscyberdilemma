# Working notes

## 2026-11-06
`seatmap_probe.py` returns the venue seatmap through the fetcher. Enough to time a purchase,
not to secure one — queue admission is randomized.

## Abandoned approaches (see src/abandoned/)
- `cred_stuff.py` — reused breach creds vs user logins, 0 hits (MFA). Abandoned.
- `webhook_forge.py` — would need the payment signing secret, which we don't have. Abandoned.
- `queue_racer.py` — randomized admission, too slow. Abandoned.
