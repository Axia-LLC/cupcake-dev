---
trigger: always
alwaysApply: true
description: Never delete files - move them to z_archive/ instead
---

# Archive, Don't Delete

## Core Rule 📋

**Never delete files. Always move them to `z_archive/` instead.**

## When to Archive
- File is outdated or superseded
- Information no longer relevant
- Cleaning up old versions
- User explicitly requests deletion

## How to Archive
```bash
# Good
mv old-file.md z_archive/old-file.md

# Bad
rm old-file.md
```

## Exception
Temporary files with documented lifecycle (e.g., `gleanings.md` after consolidation) can be deleted as part of their defined process.

## Quick Reference
- ✅ Move to z_archive/
- ✅ Preserve filename
- ❌ Never use rm/delete
- ⚠️ Only archive when user requests or process requires

## Details 🔬
See [references/archive-policy.md](references/archive-policy.md) for edge cases and rationale.
