---
name: xstack-sync
description: Install or refresh top-level xstack skills from GitHub in the user's chosen agent or skills directory.
---

# Sync xstack skills

Use the destination the user specifies. For a bare request like “install” or “sync my skills”, ask “Where should I install the skills: Codex, Grok, Antigravity, or another skills directory?” Wait for their answer before running the sync. If they say only “T3”, ask which T3 provider they mean.

For a named provider, use its configured user skills directory. The usual locations are:

- Codex: `$CODEX_HOME/skills`, or `~/.codex/skills` when unset.
- Grok: `~/.grok/skills`.
- Antigravity: `~/.gemini/config/skills`.

An explicit directory takes precedence. Resolve relative paths against the user's working directory. From this skill's directory, run `python3 scripts/sync.py --dest "<selected skills directory>"` for each requested destination.

The script requires Git. It fetches the current default branch and installs skills by folder name. For example, if the destination already contains `unslop/`, sync replaces that folder, adds any missing xstack skills, and preserves every unrelated skill and file in the destination. Only direct children of `skills/` containing a `SKILL.md` qualify. Keep on-demand and repository-specific skills in nested directories.

Report the destination, Git revision, and installed skill names.
