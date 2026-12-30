---
id: P-grading-v1
version: 1
---

# Grading Prompt

Grade one submission against its rubric.

## Input

- Submission content (file or text).
- Rubric dimensions and weights.
- Evidence policy thresholds.

## Output

JSON:
```json
{
  "task_id": "TDE-0000-example",
  "handle": "nomanruhani",
  "dimension_scores": {
    "evidence": 4,
    "completeness": 3,
    "reasoning": 4,
    "presentation": 3,
    "reproducibility": 4,
    "effort_vs_expectation": 3
  },
  "weighted_score": 3.7,
  "evidence_band": "review",
  "justification": "Concise reason for the score.",
  "flags": ["missing-repro"],
  "prompt_version": "P-grading-v1"
}
```
