#!/usr/bin/env python3
"""
TDE Obsidian Mirror (P0.8)
Syncs repo structure into Obsidian vault folders.
Usage: python3 tools/mirror_obsidian.py --repo /home/noman/team-task-engine --vault /home/noman/Testing/team-task-engine-mirror
"""
import argparse, os, shutil, json, yaml, re
from pathlib import Path

def frontmatter_to_obsidian(fm, content):
    """Convert frontmatter dict + body to Obsidian note format."""
    # Add wikilinks for members
    body = content
    lines = body.split('\n')
    return '\n'.join(lines)

def mirror(repo_root, vault_root):
    """Mirror repo to Obsidian vault."""
    # Create vault structure
    vault_dirs = [
        "members",
        "tasks",
        "weeks",
        "materials",
        "grades",
        "narrative",
    ]
    for d in vault_dirs:
        os.makedirs(os.path.join(vault_root, d), exist_ok=True)
    
    # Sync members
    members_src = os.path.join(repo_root, "members")
    members_dst = os.path.join(vault_root, "members")
    if os.path.isdir(members_src):
        for fn in os.listdir(members_src):
            if fn.endswith('.md'):
                shutil.copy2(os.path.join(members_src, fn), os.path.join(members_dst, fn))
    
    # Sync tasks
    tasks_src = os.path.join(repo_root, "tasks")
    tasks_dst = os.path.join(vault_root, "tasks")
    if os.path.isdir(tasks_src):
        for dirpath, dirnames, filenames in os.walk(tasks_src):
            for fn in filenames:
                if fn.endswith('.md'):
                    rel = os.path.relpath(os.path.join(dirpath, fn), tasks_src)
                    dst = os.path.join(tasks_dst, rel)
                    os.makedirs(os.path.dirname(dst), exist_ok=True)
                    shutil.copy2(os.path.join(dirpath, fn), dst)
    
    # Sync materials (obsidian/materials)
    materials_src = os.path.join(repo_root, "obsidian", "materials")
    materials_dst = os.path.join(vault_root, "materials")
    if os.path.isdir(materials_src):
        for dirpath, dirnames, filenames in os.walk(materials_src):
            for fn in filenames:
                if fn.endswith('.md'):
                    rel = os.path.relpath(os.path.join(dirpath, fn), materials_src)
                    dst = os.path.join(materials_dst, rel)
                    os.makedirs(os.path.dirname(dst), exist_ok=True)
                    shutil.copy2(os.path.join(dirpath, fn), dst)
    
    return {"members": len(os.listdir(members_dst)) if os.path.isdir(members_dst) else 0,
            "tasks": len([f for f in os.listdir(tasks_dst) if f.endswith('.md')]) if os.path.isdir(tasks_dst) else 0}

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True)
    parser.add_argument("--vault", required=True)
    
    args = parser.parse_args()
    
    result = mirror(args.repo, args.vault)
    print(json.dumps(result, indent=2))
