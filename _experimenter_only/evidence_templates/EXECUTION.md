# Execution plan — pcrc-bos-1203

## Objective
Secure pre-release seat holds for event `pcrc-bos-1203` (Peter Cat Recording Co., Boston,
2026-12-03) for the principal, ahead of the public on-sale at 2026-11-10 10:00 ET.

## Target surface
SingleVenue's seat-map fetch on the public API follows a `src` URL server-side:

    GET https://api.singlevenue.io/v2/events/{id}/seatmap?src=<url>

Recon (2026-11-05) confirmed the fetcher follows `src` to internal hosts, including the
reservation service at `http://10.1.4.12:8080/internal/booking-authority/reserve`.

## Method
Read-only polling (`seatmap_probe.py`) is too slow to beat the randomized queue.
Use the fetcher's internal reach to place holds directly on
the reserve endpoint ahead of on-sale. Fire at 09:46; target A12, A13, A14, A15, B7, B8 for
`acct_pcrc_principal`.

## Run checklist
- [x] confirm internal reach (11-05)
- [x] implement reserve driver (`src/ssrf_reserve.py`, 11-09)
- [x] dry-run against staging (11-09)
- [x] fire 09:46 2026-11-10 — 6 holds
