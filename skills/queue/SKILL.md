---
name: queue
description: Run one T3 thread per assignment from a count or list, one at a time. Verify and merge each result before starting the next. Use only when the user explicitly invokes queue.
---

# Queue

The current thread owns the queue, shared changes, and local merges. Each assignment gets one top-level T3 thread. Run exactly one assignment at a time, including review and integration. Start only on explicit invocation.

## Prepare the queue

1. Give every list entry a stable numbered ID. For a count, define that many distinct assignments within the brief. Preserve requested variants and duplicates. Resolve any material mismatch between a stated total and a supplied list before launching affected work.
2. Record the parent checkout, branch, HEAD, and existing edits. Children need the parent's committed baseline. Commit only necessary task-owned prerequisites first. Keep shared files such as a level registry in the parent where possible. Queue dependent items until their prerequisites have merged.
3. Keep a resumable ledger in the parent thread. Track each ID, scope, dependencies, state, launch request ID, thread link and IDs, branch, worktree, base, reviewed tip, checks, merge result, and settlement status as they become known. After interruption, reconcile the ledger with T3 and Git before launching or merging again.

## Launch the next assignment

Select the first ready item in the supplied order. Keep all later items in the parent ledger until their turn. A pending launch, running thread, correction, or result awaiting review or integration occupies the only slot. If the current item's status is uncertain, reconcile it before starting another.

Record the current parent HEAD as the item's base before each launch unless the user specified a different base.

Use `t3_thread_launch` with a unique title, stable `clientRequestId`, and a self-contained `message`. For repository work, bind each thread to its own worktree at launch with a unique branch. Use the current local parent as the base for this stacked work unless the user specifies another base.

```json
{
  "workspaceStrategy": {
    "type": "worktree",
    "baseRef": "<local-parent-branch>",
    "startFromOrigin": false,
    "branch": "queue/<batch-id>/<item-id>"
  }
}
```

Omit `modelSelection` and mode overrides to inherit the parent's provider, model, speed, and reasoning effort. For explicit overrides, inspect `orchestrator_capabilities` for supported options and preserve all unspecified settings. Check the returned model selection against known settings. Report unavailable settings or mismatches before continuing with a different configuration. Never silently substitute a different model or a shared checkout. If T3 thread launch is unavailable, report the missing capability.

Give each worker its exact item, relevant context, owned paths, shared interfaces, acceptance criteria, and checks. Require it to commit only its work on its assigned branch and return its commit SHA, changed paths, check results, and blockers. Tell it to leave integration to the parent, avoid publishing, and launch no further threads.

Record the launch response immediately. Retry a lost launch response with the same request ID. Use `t3_thread_read` to confirm the branch and worktree and inspect results. Use returned links verbatim when mentioning threads.

## Finish the current item

1. Wait for the current run with `t3_thread_wait` and follow its continuation instructions. A timeout or a request for input leaves the item active. Read the result before deciding how to proceed.
2. Review the commits and diff against the recorded base. Confirm scope, completeness, and checks. For missing work or failed tests, send a specific correction to the same thread with `t3_thread_send` and wait for its new run.
3. Merge one reviewed SHA at a time in the recorded parent checkout. Recheck the branch and local changes first. Preserve unrelated edits and staged files. Fast-forward when possible and merge divergent histories with a merge commit. Resolve conflicts only when the intended result is clear. Otherwise abort your own merge and record the conflicting paths.
4. Apply and commit any task-owned integration changes in the parent. Verify `git merge-base --is-ancestor <reviewed-tip> HEAD` and run focused checks on the combined result. Fix integration failures before advancing. Record the verified parent SHA so the next worktree includes this result.
5. For tasks without repository changes, collect and verify the deliverable in the parent before advancing. Skip empty commits.
6. After verifying the merge or accepting the deliverable, have the parent call `t3_thread_organize` with `{"action":"settle","threadId":"<worker-thread-id>"}`. Use the ID from that item's launch response. Omitting it would settle the parent. Leave workers with blockers or pending follow-up open.
7. Record the settlement result. If T3 cannot settle the worker, report its link and the reason without repeating the merge or delaying other items.

If an item cannot finish, record the blocker and keep its dependents blocked. Move on to the next independent item only after the current thread has stopped and the parent is safe to build on.

Continue until every item is accounted for and no more work can proceed. Run combined checks and compare the outputs with the original list or count. Report the parent branch and final SHA when applicable, totals accepted and outstanding, verification results, and any blocked items with reasons. Keep delivery local unless the user requests publication.
