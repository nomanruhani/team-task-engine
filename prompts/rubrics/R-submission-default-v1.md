---
id: R-submission-default-v1
repo: nomanruhani/team-task-engine
version: 1
applies_to:
  task_kind: assignment
  submission_type: file
weights:
  evidence: 3
  completeness: 4
  reasoning: 3
  presentation: 2
  reproducibility: 2
  effort_vs_expectation: 1
scale: 0-5
evidence_policy:
  auto_approve: 4
  review_band: [3, 4]
  auto_penalty: 3
  owner_override: true
penalty_policy:
  late:
    type: relative
    base: 0.05
    per_day: 0.02
    max: 0.20
  quality:
    type: relative
    min_score: 2
    max: 0.15
  overlap:
    type: relative
    min_overlapping: 0.5
    max: 0.10
  severity_floor: 0.25
---

# Default Submission Rubric

## Dimensions

- **evidence** (x3): Does the submission show actual evidence?
- **completeness** (x4): Are all deliverables present?
- **reasoning** (x3): Is the reasoning sound?
- **presentation** (x2): Is it well-organized?
- **reproducibility** (x2): Can it be reproduced?
- **effort_vs_expectation** (x1): Relative effort?
