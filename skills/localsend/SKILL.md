---
name: localsend
description: Merge the completed task branch into its local parent when the user invokes localsend.
---

# Localsend

Treat invocation as authorization to commit the completed task and merge it into its parent branch locally. Keep all Git operations local.

1. Record the parent branch from the assignment or worktree creation context. For an existing checkout, consult branch creation and checkout reflogs if necessary. Several branches can share the same starting commit. Ask which branch to use if the evidence is ambiguous.
2. Finish the task and run its applicable checks. Give a detached HEAD a task branch, commit only the assigned changes, and record the task tip. Review the commits the parent would gain. If they include unrelated work, isolate the task commits on a branch based on the parent before merging.
3. Locate the parent's checkout with `git worktree list --porcelain`. If the parent has no checkout, create a temporary worktree for that branch. Merge the reviewed tip there, fast-forwarding when possible and using a merge commit when the histories diverge. Preserve existing edits and staged content in the parent checkout. If they would be overwritten or included in a merge commit, stop before merging and identify the affected files.
4. Resolve conflicts when the assignment determines the resolution. If a conflict needs a user decision, abort your merge and report the conflicting paths. Verify success with `git merge-base --is-ancestor <reviewed-tip> <parent>`, then report the parent branch and its resulting commit. Remove any clean temporary worktree you created for the merge.
