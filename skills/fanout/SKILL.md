---
name: fanout
description: Run one T3 thread per assignment from a count or list, throttle concurrent worktrees, and merge verified results into the parent branch. Use only when the user explicitly invokes fanout.
---

# Fanout

The current thread owns the queue, shared changes, and local merges. Each assignment gets one top-level T3 thread. A request for 31 cars means 31 threads over the run, even if only a few run at once. Start only on explicit invocation.

## Prepare the queue

1. Give every list entry a stable numbered ID. For a count, define that many distinct assignments within the brief. Preserve requested variants and duplicates. Resolve any material mismatch between a stated total and a supplied list before launching affected work.
2. Record the parent checkout, branch, HEAD, and existing edits. Children need the parent's committed baseline. Commit only necessary task-owned prerequisites first. Keep shared files such as a level registry in the parent where possible. Queue dependent items until their prerequisites have merged.
3. Keep a resumable ledger in the parent thread. Track each ID, scope, dependencies, state, launch request ID, thread link and IDs, branch, worktree, base, reviewed tip, checks, merge result, and settlement status as they become known. After interruption, reconcile the ledger with T3 and Git before launching or merging again.

## Choose how many to run

Check available CPU, memory pressure, disk space for worktrees and builds, GPU demand where relevant, existing jobs, and provider limits. Reserve room for the parent to test and merge. Set a concurrency limit that fits the tightest resource and any user ceiling. If capacity is unclear, start with one heavy item or a small batch of light items and measure before increasing.

For ten interactive 3D levels, if four fit, launch four and keep six queued in the parent. When level 3 merges and passes checks, launch level 5 from the updated parent even if levels 1, 2, and 4 are still running. Four is an example, not a fixed limit.

Reassess after each result. Reduce new starts on memory pressure, rate limits, slow builds, or a review backlog. Increase gradually when capacity permits. Count launches in progress, running threads, repairs, and results awaiting integration against the limit. A finished run still holds its slot until verified integration. Park a terminal failure separately once work has stopped so independent items can proceed. Keep its dependents blocked.

## Launch one ready item per free slot

Use `t3_thread_launch` with a unique title, stable `clientRequestId`, and a self-contained `message`. For repository work, bind each thread to its own worktree at launch with a unique branch. Use the current local parent as the base for this stacked work unless the user specifies another base.

```json
{
  "workspaceStrategy": {
    "type": "worktree",
    "baseRef": "<local-parent-branch>",
    "startFromOrigin": false,
    "branch": "fanout/<batch-id>/<item-id>"
  }
}
```

Omit `modelSelection` and mode overrides to inherit the parent's provider, model, speed, and reasoning effort. For explicit overrides, inspect `orchestrator_capabilities` for supported options and preserve all unspecified settings. Check the returned model selection against known settings. Report unavailable settings or mismatches before continuing with a different configuration. Never silently substitute a different model or a shared checkout. If T3 thread launch is unavailable, report the missing capability.

Give each worker its exact item, relevant context, owned paths, shared interfaces, acceptance criteria, and checks. Require it to commit only its work on its assigned branch and return its commit SHA, changed paths, check results, and blockers. Tell it to leave integration to the parent, avoid publishing, and launch no further threads.

Record the launch response immediately. Retry a lost launch response with the same request ID. Use `t3_thread_read` to confirm the branch and worktree and inspect results. Use returned links verbatim when mentioning threads.

## Integrate and refill

1. Inspect active runs for ready results. When none are ready, use `t3_thread_wait` with a bounded timeout and follow its continuation instructions. Recheck the active set between waits so one slow item cannot hold up the queue.
2. Review the actual commits and diff against the recorded base. Confirm scope, completeness, and checks. For missing work or failed tests, send a specific correction to the same thread with `t3_thread_send`. Track its new run. Park persistent blockers with the reason instead of retrying indefinitely.
3. Merge one reviewed SHA at a time in the recorded parent checkout. Recheck the branch and local changes first. Preserve unrelated edits and staged files. Fast-forward when possible and merge divergent histories with a merge commit. Resolve conflicts only when the intended result is clear. Otherwise abort your own merge, record the conflicting paths, and continue independent work where safe.
4. Apply any parent-owned integration changes. Verify `git merge-base --is-ancestor <reviewed-tip> HEAD` in the parent and run focused checks on the combined result. Fix integration failures before counting the item as merged. Record the resulting parent SHA.
5. For tasks without repository changes, collect and verify each deliverable in the parent instead of creating empty commits.
6. After verifying the merge or accepting the deliverable, have the parent call `t3_thread_organize` with `{"action":"settle","threadId":"<worker-thread-id>"}`. Use the ID from that item's launch response. Omitting it would settle the parent. Leave workers with blockers or pending follow-up open.
7. Record the settlement result. If T3 cannot settle the worker, report its link and the reason without repeating the merge or delaying other items. Release the slot and immediately fill available capacity with ready assignments.

Continue until every item is accounted for and no more work can proceed. Run combined checks and compare the outputs with the original list or count. Report the parent branch and final SHA when applicable, totals accepted and outstanding, verification results, and any blocked items with reasons. Keep delivery local unless the user requests publication.
