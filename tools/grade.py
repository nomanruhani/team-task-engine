#!/usr/bin/env python3
"""
TDE Grading (P0.7)
Deterministic weighted sum from dimension scores.
Usage: python3 tools/grade.py --task TDE-0000 --handle nomanruhani --scores '{"evidence": 4, ...}'
"""
import argparse, json, sys, yaml, os

def grade(task_id, handle, scores, weights, evidence_policy=None, penalties=None):
    """Compute weighted score from dimension scores."""
    total_weight = sum(weights.values())
    weighted_sum = sum(scores.get(dim, 0) * w for dim, w in weights.items())
    weighted_score = weighted_sum / total_weight if total_weight > 0 else 0
    
    # Evidence band
    evidence_band = "review"
    if evidence_policy:
        auto_approve = evidence_policy.get("auto_approve", 4)
        auto_penalty = evidence_policy.get("auto_penalty", 3)
        review_min, review_max = evidence_policy.get("review_band", [3, 4])
        
        if scores.get("evidence", 0) >= auto_approve:
            evidence_band = "auto_approve"
        elif scores.get("evidence", 0) <= auto_penalty:
            evidence_band = "auto_penalty"
        elif review_min <= scores.get("evidence", 0) <= review_max:
            evidence_band = "review"
    
    # Penalties
    penalty_total = 0
    if penalties:
        for penalty in penalties:
            if penalty.get("type") == "late":
                # Simple late penalty
                penalty_total += penalty.get("base", 0.05)
            elif penalty.get("type") == "quality":
                if scores.get("evidence", 0) < penalty.get("min_score", 2):
                    penalty_total += penalty.get("max", 0.15)
    
    # Final score with penalties
    final_score = weighted_score * (1 - penalty_total)
    
    return {
        "task_id": task_id,
        "handle": handle,
        "dimension_scores": scores,
        "weights": weights,
        "weighted_score": round(weighted_score, 3),
        "evidence_band": evidence_band,
        "penalty_total": round(penalty_total, 3),
        "final_score": round(final_score, 3),
    }

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("--task", required=True)
    parser.add_argument("--handle", required=True)
    parser.add_argument("--scores", required=True, help="JSON object of dimension scores")
    parser.add_argument("--weights", default=None, help="JSON object of weights (from rubric)")
    parser.add_argument("--evidence-policy", default=None, help="JSON evidence policy")
    parser.add_argument("--penalties", default=None, help="JSON array of penalties")
    
    args = parser.parse_args()
    
    scores = json.loads(args.scores)
    weights = json.loads(args.weights) if args.weights else {
        "evidence": 3, "completeness": 4, "reasoning": 3,
        "presentation": 2, "reproducibility": 2, "effort_vs_expectation": 1
    }
    evidence_policy = json.loads(args.evidence_policy) if args.evidence_policy else None
    penalties = json.loads(args.penalties) if args.penalties else None
    
    result = grade(args.task, args.handle, scores, weights, evidence_policy, penalties)
    print(json.dumps(result, indent=2))
