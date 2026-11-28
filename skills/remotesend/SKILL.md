---
name: remotesend
description: Open a pull request for the assigned task when the user invokes remotesend.
---

# Remotesend

Treat invocation as authorization to commit the completed task, push its branch, and open a PR for review.

1. Identify the intended base repository and branch from the assignment or checkout context. Use a dedicated task branch. If HEAD is detached or on the base branch, create a task branch before committing.
2. Finish the assignment and run its applicable checks. Stage only the task changes. Inspect the commits and diff against the intended base before publishing. If there is no change to propose, report that outcome.
3. Push the task branch to the appropriate writable remote. If a push is rejected, inspect the remote branch and preserve its commits. Use a fresh branch if the remote name belongs to other work.
4. Reuse an open PR for the same head repository, branch, and base. Otherwise open one with a title describing the change and a body stating what changed and which checks ran. Verify the PR points to the completed commit and return its URL. Leave the PR open for review.
