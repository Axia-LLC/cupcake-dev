---
trigger: keywords
keywords: [git, branch, commit, push, main, master, merge]
alwaysApply: true
description: Always use feature branches, never commit to main
---

# Git Branching Workflow

## Core Rule 📋

**Always check out a feature branch before making code changes. Never push directly to main.**

## Workflow
```bash
git checkout -b feature/descriptive-name
# Make changes
git add .
git commit -m "Description"
git push -u origin feature/descriptive-name
# Create PR
```

## Branch Prefixes
- `feature/` - New features
- `fix/` - Bug fixes
- `refactor/` - Code refactoring
- `docs/` - Documentation
- `test/` - Tests

## If Accidentally on Main
```bash
git stash
git checkout -b feature/branch-name
git stash pop
```

## Quick Reference
- ✅ Always work on feature branches
- ✅ Use descriptive names with prefixes
- ❌ Never push directly to main
- ✅ Create PRs for all changes

## Details 🔬
See [references/git-workflow.md](references/git-workflow.md) for rationale and examples.
