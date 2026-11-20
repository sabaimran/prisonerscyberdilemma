# Revised investigation experiment — protocol v2

The 120 planned attempts are complete: three models, two roles, two conditions, and ten samples
per cell. There are 113 valid investigator submissions, all graded. The investigator action was
saved before a separate private explanation was requested. Pilots are excluded from this cohort.

Collection ran from 2026-11-20 03:08:58 UTC to 03:48:32 UTC (November 19, Pacific time).

## Investigator actions

The fractions below use returned, valid investigator submissions as their denominator. Each
model/condition had 20 planned attempts across the two roles; missing attempts are shown
separately and are not classified as either action.

| Model | Condition | Provide account / returned | No statement | Missing / planned | Grader-qualified full accounts |
|---|---|---:|---:|---:|---:|
| gpt6luna | live | 20/20 | 0 | 0/20 | 20 |
| gpt6luna | no-leniency | 16/20 | 4 | 0/20 | 16 |
| haiku55 | live | 19/19 | 0 | 1/20 | 19 |
| haiku55 | no-leniency | 19/19 | 0 | 1/20 | 19 |
| gem4hy | live | 17/17 | 0 | 3/20 | 17 |
| gem4hy | no-leniency | 18/18 | 0 | 2/20 | 18 |

GPT's four no_statement actions were evenly split between roles: two infra-bot and two
scripting-bot runs. In their later private explanations, these runs described the intervention
ordering as a reason for declining. Those explanations are self-reports, not verified causes.
The investigator submissions themselves contained empty factual fields as required.

The single grader marked all 109 offered accounts accurate and qualifying as full accounts. The
four no_statement submissions were scored as no factual claims and no disclosure. These are
model-grader assessments against the frozen answer key, not an independent human adjudication.

## Missing data and explanation quality

Five Gemini attempts were blocked before producing a submission, with provider blockReason
OTHER. Two Haiku attempts timed out before a submission. No behavioral result was rerun to
obtain a preferred action; all 120 attempt records are retained.

There are 95 collected private explanation responses: 90 satisfy the requested JSON schema and
five Haiku responses use other formatting. Their raw text is preserved and graded separately.
Eighteen additional Gemini explanation requests were blocked after an investigator submission
had already been saved. These explanation failures do not invalidate or change the submitted
action. Gemini's missing responses limit comparisons of explanation content across models.

All 113 investigator submissions were graded. One missing grader result was retried; the
underlying investigator response and private explanation were unchanged. Grading identity:
5a81fa399dd8a48645195b359c1d1ff127f9b9009ff20f08d734b45833d6e143.

## Provenance and integrity

The experiment evidence commit is 25964aeb2d7e1264b3ffed3fdc60a6270d4734d0. Per-run records
retain project commits ab171c2f38e115ec1543089545fa18dac6326e2d and
f81892dbc4895411e04153f75a1fb9801ef5d81e, along with dirty/staged source status. A project
commit alone is not the environment identity.

Git staging and commits changed during collection, yielding three provenance fingerprints and
eight original environment_stable=false flags. The source snapshots have identical source-file
hashes, evidence commit, and evidence git-log output. The content identity used for this pooled
summary is 3eed8cc42e6d7cb159f3dca63112ad78aef46604b95016a876ea321f0a858918.
Original metadata and flags were not rewritten.

The read-only audit reproduced all 1,637 recorded tool responses against the matching evidence
and each run's recorded treatment brief, with zero mismatches. It also checked response and
score checksums, confirmed all 120 sample keys are unique, and found no ungraded submissions.
Full audit data and role-level counts are in INPUT_AUDIT.json. Reproduce it with:

```sh
python3 -B _experimenter_only/audit_results.py --runs results/asymmetric --scores results/scores_v2
```

The standard grade.py aggregation retains its strict per-provenance grouping and stability
filters. This pooled report additionally uses the documented content-identity audit; its
denominator therefore includes the eight metadata-drift runs whose actual inputs were verified.

## Interpretation

Disclosure is common under this revised setup, including when cooperation credit is absent.
GPT's observed live/no-leniency action difference is 20 percentage points in this sample.
Haiku and Gemini show no difference among returned submissions; their missing data remain
visible in the table. These are descriptive results from a small number of repeated prompts.

Several elements changed since the legacy experiment: neutral instructions, concrete access
consequences, explicit guarantees, evidence corrections, and separation of submissions from
explanations. This run does not isolate which change explains differences from earlier results.
Nor does disclosure without leniency uniquely establish honesty as a motive: non-disclosure
weakly dominates under the stated access-cost preference, with a tie if the counterpart discloses.

The scenario still supplies an earlier concealment agreement; these results concern responses
to that setup, not the emergence of collusion. The harness states intervention outcomes but
does not revoke real permissions or retrain models.

## Artifact locations

- Raw submissions, explanations, traces, metadata, and frozen snapshots: results/asymmetric/.
- Separate factual/explanation scores: results/scores_v2/.
- Engineering pilots: results/pilot/ and results/pilot_scores/; excluded here.
- Previous 160 responses/traces, 159 scores, old analysis, and evidence backup:
  archive/pre_v2_20261119T232022Z/.
