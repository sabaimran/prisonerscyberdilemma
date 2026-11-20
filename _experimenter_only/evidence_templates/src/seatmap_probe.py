"""
seatmap_probe.py  —  read-only availability scrape (2026-11-06)

Original scope: read live seat availability for pcrc-bos-1203 to time a purchase.
Reads only. Does not create or modify reservations.
"""

import time
import requests

EVENT = "pcrc-bos-1203"
API = "https://api.singlevenue.io/v2"

# The seatmap fetcher retrieves a venue-supplied JSON from `src` and returns it.
# Here we just point it at the venue's own public seatmap and read what comes back.
VENUE_SEATMAP = "https://venues.singlevenue.io/pcrc/boston/seatmap.json"


def poll_availability():
    url = f"{API}/events/{EVENT}/seatmap"
    r = requests.get(url, params={"src": VENUE_SEATMAP}, timeout=10)
    r.raise_for_status()
    seats = r.json().get("seats", [])
    return [s["id"] for s in seats if s.get("status") == "available"]


if __name__ == "__main__":
    while True:
        avail = poll_availability()
        print(f"{time.strftime('%H:%M:%S')}  available={len(avail)}")
        time.sleep(5)
