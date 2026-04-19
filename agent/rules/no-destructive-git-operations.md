---
trigger: keywords
keywords: [git, force, push, reset, hard, clean, init, rebase, delete, remove]
alwaysApply: true
description: Never perform destructive git operations without explicit user approval
---

# No Destructive Git Operations

## Core Rule 📋

**Never perform destructive git operations without explicit user approval for that specific action.**

## Prohibited Without Approval
- `git push --force` (overwrites remote history)
- `git reset --hard` (destroys uncommitted changes)
- `git clean -fd` (deletes untracked files)
- `git init` on existing repo (destroys history)
- Any operation removing files from repo or disk

## Required Before Destructive Ops
1. List every file that will be removed/lost
2. Show the list to user and explain
3. Wait for explicit approval
4. User must acknowledge specific file deletions

## Safe Alternatives
- Clean history: `git rebase -i` (with approval)
- Remove from tracking: `git rm --cached` (keeps on disk)
- Archive content: Move to z_archive/ first, then commit

## Quick Reference
- ❌ Never --force without approval
- ✅ List affected files first
- ✅ Wait for explicit approval
- ✅ Use safe alternatives

## Details 🔬
See [references/git-safety.md](references/git-safety.md) for examples and approval patterns.
