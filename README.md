# Team Task Engine

Weekly task assignment, reminders, rubric grading, contributions/penalties, GitHub Pages dashboard + Discord.

## Structure

```
team-task-engine/
├── tasks/           # Task definitions (frontmatter + body)
│   └── _template/   # Template for new tasks
├── members/         # Roster (roster.md)
├── submissions/     # Submission inbox (per task, per member)
├── data/grades/     # Grade records (YAML)
├── prompts/         # Prompt templates
│   ├── rubrics/     # Rubric definitions
│   └── grading/     # Grading prompts
├── site/            # GitHub Pages dashboard
│   └── submit/      # Static submission form
├── tools/           # Python scripts (validate, grade, mirror, engine)
├── bot/             # Discord bot
├── obsidian/         # Obsidian mirror structure
├── narrative/       # Weekly narratives
├── .github/workflows/ # CI/CD
└── docs/            # Documentation
```

## Quick Start

1. **Add a member**: Edit `members/roster.md`
2. **Create a task**: Copy `tasks/_template/task.md`, fill frontmatter
3. **Submit**: Create `submissions/<TASK-ID>/<handle>/` with files
4. **Grade**: Run `python3 tools/grade.py --task TDE-0000 --handle nomanruhani --scores '...'`
5. **Mirror**: Run `python3 tools/mirror_obsidian.py --repo . --vault /path/to/vault`

## Scripts

| Script | Purpose |
|--------|---------|
| `tools/validate_repo.py` | Validate repo structure + frontmatter |
| `tools/grade.py` | Deterministic weighted grading |
| `tools/evidence.py` | Evidence band determination |
| `tools/engine_client.py` | Talk to local model (strata) |
| `tools/mirror_obsidian.py` | Sync repo → Obsidian vault |

## Environment

```bash
export STRATA_URL=http://localhost:8080/v1
export STRATA_MODEL=qwen4-35b-a3b-ad-uncensored-iq2_xxs
export DISCORD_BOT_TOKEN=...
export DISCORD_CHANNEL_ID=...
```

## License

MIT
