---
name: xstack-sync-remote
description: Run xstack-sync on named remote computers or on all linked remote computers when the user asks to sync xstack skills remotely.
---

# Sync xstack skills on remote computers

List the remote computers available through the user's configured connections. In T3, use `t3_environment_links`. If the user hasn't specified a computer, show the available names and ask which computers to sync. Wait for their answer, even if there is only one choice.

If the user says "all", select every configured remote computer. Include offline computers in the result so the user can see which ones still need a sync. For named targets, resolve each name to one computer, ask about ambiguous matches, and use T3's linking flow for an unlinked machine the user names. If the list is empty, ask which computer to connect.

Use the provider or skills directory the user requested. If they omitted the destination, ask once for the selected computers. If they specified only "T3", ask which provider. Resolve paths and provider settings on each remote computer.

Run the existing `xstack-sync` skill once on each distinct selected computer with its requested destination(s). In T3, use `delegate_task` with that computer's `target.environmentId` after checking orchestrator capabilities. Give the remote worker the destination and ask it to return the sync result. If the skill isn't installed there yet, use `skills/xstack-sync/SKILL.md` from a temporary checkout of the xstack repository on that machine.

Collect each result. If one machine fails, continue with the others. Report the destination, revision, and installed skill names for each successful sync, and the reason for each failure.
