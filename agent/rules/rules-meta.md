---
trigger: always
alwaysApply: true
description: Rules must be brief (30-50 lines), atomic, with progressive disclosure
---

# Rules About Rules

## Core Rule 📋

**Rules are for agents, not documents. Keep them brief (30-50 lines), atomic, with progressive disclosure.**

## Rule Format

```markdown
---
trigger: always | keywords
keywords: [if keyword-triggered]
alwaysApply: true/false
description: One-line summary
---

# Rule Name

## Core Rule 📋 (2-3 sentences)
Brief statement of what to do.

## Quick Reference 📋 (bullets)
- ✅ Do X
- ❌ Don't Y

## Details 🔬 (link)
See [references/RULENAME.md] for details.
```

## Three Principles

1. **Atomic** - One concept per rule
2. **Brief** - 30-50 lines ideal, 100 lines max
3. **Progressive** - Brief rule → link to details

## YAML Frontmatter

**trigger:**
- `always` - Applied to every interaction
- `keywords` - Applied when keywords present

**keywords:**
- List of words that trigger this rule
- Agent scans context for these

**alwaysApply:**
- `true` - Load in every session
- `false` - Load on-demand only

## Quick Reference
- ✅ 30-50 lines per rule
- ✅ YAML frontmatter with triggers
- ✅ Link to references/ for details
- ❌ 100+ line rules (violates economy)

## Details 🔬
See [references/rules-meta.md](references/rules-meta.md) for rule lifecycle and patterns.
