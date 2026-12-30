#!/usr/bin/env python3
"""
TDE Evidence Policy (P0.7)
Determines evidence band from scores.
Usage: python3 tools/evidence.py --scores '{"evidence": 4, ...}' --policy '{"auto_approve": 4, ...}'
"""
import argparse, json, sys

def evidence_band(scores, policy):
    """Determine evidence band."""
    auto_approve = policy.get("auto_approve", 4)
    auto_penalty = policy.get("auto_penalty", 3)
    review_min, review_max = policy.get("review_band", [3, 4])
    
    evidence_score = scores.get("evidence", 0)
    
    if evidence_score >= auto_approve:
        return "auto_approve"
    elif evidence_score <= auto_penalty:
        return "auto_penalty"
    elif review_min <= evidence_score <= review_max:
        return "review"
    else:
        return "review"  # default

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("--scores", required=True)
    parser.add_argument("--policy", default=None)
    
    args = parser.parse_args()
    
    scores = json.loads(args.scores)
    policy = json.loads(args.policy) if args.policy else {
        "auto_approve": 4, "review_band": [3, 4], "auto_penalty": 3
    }
    
    band = evidence_band(scores, policy)
    print(json.dumps({"band": band, "evidence_score": scores.get("evidence", 0)}))
