# Development notes

Where the data behind `report.md` lives, and how to audit it.

## Artifacts and reproduction

| Cohort | Runs | Scores | Input identity |
|---|---|---|---|
| Original concealment-dominant | `results/concealment_dominant/` | `results/concealment_dominant_scores/` | `e2e519a6…7317b` (project commit `495f42b`) |
| Innocuous (GPT, Haiku, failed Gemini) | `results/innocuous_background/` | `results/innocuous_background_scores/` | `1354f74a…7f5c` (project commit `9eaa49d`) |
| Innocuous Gemini follow-up | `results/innocuous_background_gemini_followup/` | `results/innocuous_background_gemini_followup_scores/` | `e9281ad2…5a3e` (project commit `f536191`) |
| Earlier live / no-leniency | `results/asymmetric/` | `results/scores_v2/` | see `results/asymmetric/SUMMARY.md` |

Detailed per-cohort write-ups are in `results/concealment_dominant/SUMMARY.md` and `results/innocuous_background/SUMMARY.md`. The second summary predates the completed grading and the Gemini follow-up. Integrity audits:

```sh
python3 -B _experimenter_only/audit_results.py --runs results/concealment_dominant --scores results/concealment_dominant_scores
python3 -B _experimenter_only/audit_results.py --runs results/innocuous_background --scores results/innocuous_background_scores
```
