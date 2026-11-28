---
name: fullsend
description: Open and automatically merge a pull request for the assigned task when the user invokes fullsend.
---

# Fullsend

Treat invocation as authorization to commit the completed task, push its branch, open a PR, and merge it into the intended base.

1. Identify the intended base repository and branch from the assignment or checkout context. Use a dedicated task branch. If HEAD is detached or on the base branch, create a task branch before committing.
2. Finish the assignment and run its applicable checks. Stage only the task changes. Inspect the commits and diff against the intended base before publishing. If there is no change to propose, report that outcome.
3. Push the task branch to the appropriate writable remote. If a push is rejected, inspect the remote branch and preserve its commits. Use a fresh branch if the remote name belongs to other work.
4. Reuse an open PR for the same head repository, branch, and base. Otherwise open one with a title describing the change and a body stating what changed and which checks ran. Verify the base and head commit before requesting the merge.
5. Use the repository's preferred merge method and honor branch protections. Merge immediately when eligible, or enable the host's auto-merge or merge queue while requirements are pending. Match the expected head SHA when submitting the merge. If the head changes, review the new commits before retrying.
6. Track the PR until the host confirms it merged. If auto-merge is unavailable, monitor pending requirements and submit the merge when eligible. Fix task-related check failures. If a required review, permission, or other external dependency prevents further progress, report what is pending and whether automatic merge is armed. On success, return the PR URL and merged commit SHA.
