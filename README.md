# My Agent Skills

for getting shit done

## Skills

- [fanout](skills/fanout/SKILL.md) runs one T3 thread per assignment, limits concurrent worktrees, merges verified results into the parent branch, and automatically settles each accepted thread.
- [queue](skills/queue/SKILL.md) runs one T3 thread at a time, verifies each merge, and automatically settles the worker before starting the next assignment.
- [xstack-sync](skills/xstack-sync/SKILL.md) installs or refreshes every top-level xstack skill from GitHub.
- [xstack-sync-remote](skills/xstack-sync-remote/SKILL.md) runs xstack-sync on selected remote computers or all linked remote computers.
- [unslop](skills/unslop/SKILL.md): Cut AI tells from writing.
- [setup-jev-issue-labeler](skills/setup-jev-issue-labeler/SKILL.md): Add Jev issue labeling to a GitHub repository using the latest upstream workflow and setup instructions.
- [setup-jev-pr-labeler](skills/setup-jev-pr-labeler/SKILL.md): Add Jev pull-request labeling to a GitHub repository using the latest upstream workflow and setup instructions.
- [remotesend](skills/remotesend/SKILL.md) opens a pull request for review when the assigned task is complete.
- [fullsend](skills/fullsend/SKILL.md) opens a pull request and automatically merges it once repository requirements are met.
- [localsend](skills/localsend/SKILL.md) merges the completed task into its local parent branch.
