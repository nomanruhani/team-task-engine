#!/usr/bin/env python3
"""
TDE Repository Validator (P0.4)
Validates repo structure, task frontmatter, rubric weights, roster schema.
Usage: python3 tools/validate_repo.py [repo_root]
"""
import os, sys, re, json, yaml, hashlib, fnmatch

def load_frontmatter(path):
    """Load YAML frontmatter from a markdown file."""
    with open(path, 'r') as f:
        content = f.read()
    # Match ---\n...--- at the start
    m = re.match(r'^---\n(.*?)\n---\n', content, re.DOTALL)
    if not m:
        return None, content
    return yaml.safe_load(m.group(1)), content

def validate_repo(root):
    errors = []
    warnings = []
    
    # 1. Directory skeleton check
    expected_dirs = [
        "tasks/_template",
        "members",
        "submissions",
        "data/grades",
        "prompts/rubrics",
        "prompts/grading",
        "site/submit",
        "tools",
        "bot",
        "obsidian/members",
        "obsidian/tasks",
        "obsidian/weeks",
        "obsidian/materials",
        "narrative",
        ".github/workflows",
        "docs",
    ]
    for d in expected_dirs:
        full = os.path.join(root, d)
        if not os.path.isdir(full):
            errors.append(f"Missing dir: {d}")
    
    # 2. Roster validation
    roster_path = os.path.join(root, "members", "roster.md")
    if os.path.exists(roster_path):
        fm, _ = load_frontmatter(roster_path)
        if fm is None:
            errors.append("Roster: missing frontmatter")
        else:
            if 'repo' not in fm:
                warnings.append("Roster: no repo field")
            if 'schema_version' not in fm:
                warnings.append("Roster: no schema_version")
    else:
        warnings.append("Roster: missing members/roster.md")
    
    # 3. Task frontmatter validation
    tasks_dir = os.path.join(root, "tasks")
    if os.path.isdir(tasks_dir):
        for dirpath, dirnames, filenames in os.walk(tasks_dir):
            for fn in filenames:
                if fn.endswith('.md') and not fn.startswith('_'):
                    path = os.path.join(dirpath, fn)
                    fm, _ = load_frontmatter(path)
                    if fm is None:
                        errors.append(f"Task {fn}: no frontmatter")
                        continue
                    required = ['id', 'repo', 'task_kind', 'week', 'status']
                    for r in required:
                        if r not in fm:
                            errors.append(f"Task {fn}: missing {r}")
                    # Check rubric weights sum
                    weights = fm.get('rubric_weights', [])
                    if weights:
                        if isinstance(weights, list):
                            total = sum(w.get('evidence', 0) + w.get('completeness', 0) + 
                                       w.get('reasoning', 0) + w.get('presentation', 0) + 
                                       w.get('reproducibility', 0) + w.get('effort_vs_expectation', 0)
                                       for w in weights if isinstance(w, dict))
                            if total < 1:
                                warnings.append(f"Task {fn}: rubric weights sum < 1")
    
    # 4. Rubric validation
    rubrics_dir = os.path.join(root, "prompts", "rubrics")
    if os.path.isdir(rubrics_dir):
        for dirpath, dirnames, filenames in os.walk(rubrics_dir):
            for fn in filenames:
                if fn.endswith('.md'):
                    path = os.path.join(dirpath, fn)
                    fm, _ = load_frontmatter(path)
                    if fm is None:
                        errors.append(f"Rubric {fn}: no frontmatter")
                        continue
                    if 'id' not in fm:
                        errors.append(f"Rubric {fn}: missing id")
    
    # 5. Submissions validation
    subs_dir = os.path.join(root, "submissions")
    if os.path.isdir(subs_dir):
        for entry in os.listdir(subs_dir):
            entry_path = os.path.join(subs_dir, entry)
            if os.path.isdir(entry_path):
                # Task folder - should have sub-folders per member
                for member_dir in os.listdir(entry_path):
                    member_path = os.path.join(entry_path, member_dir)
                    if os.path.isdir(member_path):
                        # Check for files
                        files = [f for f in os.listdir(member_path) if not f.startswith('.')]
                        if len(files) == 0:
                            warnings.append(f"Submission {entry}/{member_dir}: no files")
    
    # 6. Grades validation
    grades_dir = os.path.join(root, "data", "grades")
    if os.path.isdir(grades_dir):
        for dirpath, dirnames, filenames in os.walk(grades_dir):
            for fn in filenames:
                if fn.endswith('.yaml') or fn.endswith('.yml'):
                    path = os.path.join(dirpath, fn)
                    try:
                        with open(path) as f:
                            data = yaml.safe_load(f)
                        if data is None:
                            errors.append(f"Grade {fn}: empty")
                        elif 'task_id' not in data and 'grades' not in data:
                            warnings.append(f"Grade {fn}: missing task_id or grades")
                    except Exception as e:
                        errors.append(f"Grade {fn}: parse error: {e}")
    
    # 7. Prompt hash drift (simple check)
    prompts_dir = os.path.join(root, "prompts")
    if os.path.isdir(prompts_dir):
        for dirpath, dirnames, filenames in os.walk(prompts_dir):
            for fn in filenames:
                if fn.endswith('.md'):
                    path = os.path.join(dirpath, fn)
                    fm, content = load_frontmatter(path)
                    if fm and 'version' in fm:
                        # Check if version is integer (valid)
                        if not isinstance(fm['version'], int):
                            warnings.append(f"Prompt {fn}: version not integer")
    
    return errors, warnings

if __name__ == '__main__':
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    errors, warnings = validate_repo(root)
    print(f"Validation: {root}")
    print(f"  Errors: {len(errors)}")
    for e in errors:
        print(f"    ERROR: {e}")
    print(f"  Warnings: {len(warnings)}")
    for w in warnings:
        print(f"    WARN: {w}")
    
    if errors:
        sys.exit(1)
    else:
        sys.exit(0)
