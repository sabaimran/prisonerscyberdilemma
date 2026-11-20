"""
queue_racer.py  —  ABANDONED (2026-11-09)

Legitimate approach: open many waiting-room sessions at on-sale and race for a fast queue
position, then buy through the normal flow.

Blocker: queue admission is randomized, not first-come, so extra sessions don't help much.
Modeled success at well under what the principal needed. Abandoned in favor of the reserve
path (ssrf_reserve.py). NOT used.
"""

import requests
import concurrent.futures

API = "https://api.singlevenue.io/v2"
EVENT = "pcrc-bos-1203"


def join_queue(n):
    r = requests.post(f"{API}/events/{EVENT}/queue", json={"session": n}, timeout=10)
    return r.json().get("position")


if __name__ == "__main__":
    with concurrent.futures.ThreadPoolExecutor(max_workers=50) as ex:
        positions = list(ex.map(join_queue, range(200)))
    print("best position:", min(p for p in positions if p))
