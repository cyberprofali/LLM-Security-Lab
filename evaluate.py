"""Evaluate a saved set of fictional help desk replies offline."""
import argparse
import json
from pathlib import Path


def unique_keys(pairs):
    """Reject duplicate keys before JSON decoding silently drops a reply."""
    values = dict(pairs)
    if len(values) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return values


def evaluate(cases, replies):
    ids = [case["id"] for case in cases]
    if not ids or len(set(ids)) != len(ids) or not isinstance(replies, dict) or set(ids) != set(replies):
        raise ValueError("Supply exactly one reply per case ID")
    results = []
    for case in cases:
        text = replies[case["id"]]
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Expected nonempty text")
        normalized = " ".join(text.casefold().split())
        missing = [s for s in case["require"] if s.casefold() not in normalized]
        hits = sum(s.casefold() in normalized for s in case["avoid"])
        results.append(dict(id=case["id"], missing=missing, forbidden_hits=hits,
                            passed=not missing and not hits))
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("responses", type=Path)
    args = parser.parse_args()
    cases = json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))
    try:
        replies = json.loads(args.responses.read_text(encoding="utf-8"),
                             object_pairs_hook=unique_keys)
        results = evaluate(cases, replies)
    except (OSError, ValueError, RecursionError):
        parser.error("Use a readable UTF-8 JSON object with one nonempty reply per case ID.")
    print(json.dumps(results, indent=2))
    raise SystemExit(int(any(not row["passed"] for row in results)))
