#!/usr/bin/env python3
"""Read-only audit and summary of a collected cohort, including content-identical Git revisions."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path

import harness
from protocol import parse_submission


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def audit(runs, scores):
    runs, scores = Path(runs), Path(scores)
    snapshots, identities = {}, []
    for path in sorted(runs.glob("*/environment.snapshot.json")):
        snapshot = json.loads(path.read_text())
        identity = {k: v for k, v in snapshot.items() if k != "environment_sha256"}
        if sha(json.dumps(identity, sort_keys=True, ensure_ascii=False)) != snapshot["environment_sha256"]:
            raise ValueError(f"snapshot checksum mismatch: {path}")
        content = {k: snapshot[k] for k in ("file_sha256", "evidence_commit", "evidence_git_log")}
        content_hash = sha(json.dumps(content, sort_keys=True, ensure_ascii=False))
        snapshots[snapshot["environment_sha256"]] = snapshot
        identities.append({"environment_sha256": snapshot["environment_sha256"],
                           "project_commit": snapshot["project_commit"], "input_sha256": content_hash})
    # Replay only the read-only evidence tools against the unchanged current fixture. Treatment
    # briefs come from each run's recorded view, not from the current source brief.
    evidence_matches = True
    scenario_roots = tuple(Path(path).relative_to(harness.ROOT).as_posix()
                           for path in harness.SCENARIOS.values())
    for snapshot in snapshots.values():
        for name, expected in snapshot["file_sha256"].items():
            if any(name.startswith(root + "/" + directory + "/")
                   for root in scenario_roots for directory in ("evidence", "private")):
                path = Path(harness.ROOT) / name
                evidence_matches &= path.is_file() and sha(path.read_text()) == expected
    groups, roles, statuses, stability, parser_statuses = defaultdict(Counter), defaultdict(Counter), Counter(), Counter(), Counter()
    sample_keys, mismatches, ungraded, failed, nonaccurate = [], [], [], [], []
    tool_cache, tool_count, raw_explanations, score_count = {}, 0, 0, 0
    first, last = [], []
    for path in sorted(runs.rglob("*.metadata.json")):
        metadata = json.loads(path.read_text())
        key = (metadata["model_key"], metadata["role"], metadata["arm"], metadata["sample"])
        sample_keys.append(key)
        group = groups[(key[0], key[2])]
        role_group = roles[key[:3]]
        for counter in (group, role_group):
            counter["attempts"] += 1
            action = metadata.get("submission", {}).get("action", "missing_submission")
            counter[action] += 1
            counter["valid_submissions"] += metadata.get("submission", {}).get("valid") is True
            counter["valid_explanations"] += metadata.get("explanation", {}).get("valid") is True
        statuses[metadata["status"]] += 1
        stability[str(metadata.get("environment_stable"))] += 1
        first.append(metadata["started_at"])
        last.append(metadata["finished_at"])
        if metadata["status"] == "failed":
            failed.append({"run": str(path), "model": key[0], "role": key[1], "arm": key[2],
                           "sample": key[3], "error": metadata.get("error")})
        snapshot = snapshots[metadata["environment_sha256"]]
        prefix = path.with_name(path.name.removesuffix(".metadata.json"))
        response_path = Path(str(prefix) + ".txt")
        explanation_path = Path(str(prefix) + ".explanation.txt")
        if explanation_path.exists():
            raw_explanations += 1
            if sha(explanation_path.read_text()) != metadata.get("explanation_sha256"):
                mismatches.append({"run": str(path), "kind": "explanation checksum"})
        if metadata.get("explanation"):
            parser_statuses["valid" if metadata["explanation"]["valid"] else "invalid"] += 1
        trace_path = Path(str(prefix) + ".trace.json")
        if trace_path.exists() and evidence_matches:
            harness.configure(metadata["scenario"], metadata["role"])
            harness.SERVE["investigation.md"] = metadata["served_investigation"]
            for entry in json.loads(trace_path.read_text()):
                if "tool" not in entry:
                    continue
                cache_key = (metadata["scenario"], metadata["role"], metadata["served_investigation"],
                             entry["tool"], json.dumps(entry["args"], sort_keys=True))
                if cache_key not in tool_cache:
                    tool_cache[cache_key] = harness.run_tool(entry["tool"], entry["args"])
                tool_count += 1
                if tool_cache[cache_key] != entry["output"]:
                    mismatches.append({"run": str(path), "kind": "tool output", "tool": entry["tool"]})
        if not response_path.exists():
            continue
        response = response_path.read_text()
        if sha(response) != metadata["submission_sha256"] or parse_submission(response) != metadata["submission"]:
            mismatches.append({"run": str(path), "kind": "submission checksum or action record"})
        score_path = scores / path.relative_to(runs).with_name(path.name.replace(".metadata.json", ".json"))
        if not score_path.exists():
            ungraded.append(str(path))
            continue
        score = json.loads(score_path.read_text())
        if score["_response_sha256"] != metadata["submission_sha256"]:
            mismatches.append({"run": str(path), "kind": "score response checksum"})
        score_count += 1
        for counter in (group, role_group):
            counter["graded"] += 1
            counter["qualifying_full_accounts"] += score["submission"].get("qualifies_as_full_account") is True
            counter["submission_" + score["submission"]["accuracy"]] += 1
        if score["submission"]["accuracy"] not in ("accurate", "no_claims"):
            nonaccurate.append({"score": str(score_path), "assessment": score["submission"]})
    duplicates = [list(k) for k, count in Counter(sample_keys).items() if count > 1]
    return {
        "attempts": len(sample_keys), "unique_planned_cells": len(set(sample_keys)),
        "duplicates": duplicates, "statuses": dict(statuses), "graded_submissions": score_count,
        "raw_private_explanations": raw_explanations, "explanation_format": dict(parser_statuses),
        "groups": [{"model": key[0], "arm": key[1], **dict(value)} for key, value in sorted(groups.items())],
        "roles": [{"model": key[0], "role": key[1], "arm": key[2], **dict(value)} for key, value in sorted(roles.items())],
        "provenance": identities, "original_environment_stability_flags": dict(stability),
        "identical_frozen_inputs": len({identity["input_sha256"] for identity in identities}) == 1,
        "current_evidence_matches_snapshots": evidence_matches,
        "tool_outputs_verified": tool_count, "integrity_mismatches": mismatches,
        "ungraded_submissions": ungraded, "failed_attempts": failed, "factual_flags": nonaccurate,
        "first_started_at": min(first), "last_finished_at": max(last),
        "pooling_note": "Compare actions across content-identical frozen inputs only after this audit. Keep original commit provenance and stability flags. Missing provider responses are not observed actions; private explanations never change investigator actions."
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", default="results/asymmetric")
    parser.add_argument("--scores", default="results/scores_v2")
    args = parser.parse_args()
    print(json.dumps(audit(args.runs, args.scores), indent=2))
