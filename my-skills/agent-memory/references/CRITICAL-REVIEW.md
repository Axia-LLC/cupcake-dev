# Critical Review Reference

Detailed guide for reviewing learnings and promoting critical information to USERS.md and AGENTS.md.

## When to Review

- Every 50 chat turns (triggered by counter-check script)
- When user explicitly requests it
- When you notice a pattern appearing multiple times

## Purpose

The goal of critical review is to identify learnings that should be promoted to:
- **AGENTS.md:** Essential context for ANY agent working in this workspace
- **USERS.md:** Important information about the user's preferences and working style

These files help **cold-start agents** (zero-context, stateless) be immediately productive.

## Promotion Criteria

### For AGENTS.md

Ask: **"Do ALL zero-context, stateless agents need to know this about how they should work?"**

**Qualifies if:**
- Cross-project pattern (applies everywhere)
- Invariant rule (never changes)
- Critical workflow information (affects how work gets done)
- Essential tool/environment context (e.g., "This workspace uses Cursor with MCP")
- Core principles (e.g., "Never delete, always archive")

**Does NOT qualify if:**
- Project-specific implementation detail
- Temporary decision (might change soon)
- Obvious or universal practice (e.g., "Write clean code")
- Narrow technical trivia (e.g., specific API syntax)

**Good examples:**
```markdown
- **Archive policy:** Never delete files. Move to z_archive/ instead.
- **Checkbox rule:** Unchecked items must be resolved before proceeding. Never modify checked items.
- **Git workflow:** Always work on feature branches. Never commit directly to main.
- **Economy principle:** Prioritize brevity and eliminate redundancy in all documentation.
```

**Bad examples:**
```markdown
- Use SQLite for database (project-specific, not universal)
- Button component uses Tailwind classes (implementation detail)
- API returns JSON (too obvious/common)
- Python's __slots__ reduces memory (technical trivia, not workflow-critical)
```

### For USERS.md

Ask: **"Is this useful info about the user that agents should know?"**

**Qualifies if:**
- User preference (how they like to work)
- User constraint (limitations or requirements)
- Communication style (how they prefer to interact)
- Domain expertise (what they know/don't know)
- Working context (their role, goals, typical tasks)

**Does NOT qualify if:**
- Generic information (could apply to anyone)
- Temporary state (changes frequently)
- Project-specific context (belongs in project learnings)
- Obvious from conversation (agents can infer)

**Good examples:**
```markdown
- **Name:** Sam
- **Role:** Developer / Designer
- **Communication:** Direct and pragmatic; appreciates economy of words
- **Naming conventions:** Prefers kebab-case for files, feature/ prefix for branches
- **Process preference:** Lightweight, repeatable, common-sense approach (avoid over-process)
```

**Bad examples:**
```markdown
- User likes software (too generic)
- Currently working on Cupcake (temporary state, belongs in project context)
- Knows what a function is (too obvious)
- Asked about folder structure today (transient, not a pattern)
```

## Review Process

### Step 1: Read All Learnings

Review learnings from:
- `my-learnings/learnings-primary.md` (top and bottom register)
- `my-learnings/learning-categories/*.md` (all category files)
- `my-projects/*/learnings.md` (recent projects only, last 3-6 months)

### Step 2: Identify Patterns

Look for:
- **Repeated themes:** Same concept appears in multiple projects
- **Workflow patterns:** Consistent way of doing things
- **User preferences:** Choices made multiple times
- **Invariants:** Things that never change

### Step 3: Evaluate Against Criteria

For each potential promotion candidate:

1. **Apply the key question:**
   - AGENTS.md: "Do ALL agents need to know this?"
   - USERS.md: "Is this useful info about the user?"

2. **Check for universality:**
   - Does this apply across all projects?
   - Or is it specific to one domain/project?

3. **Check for permanence:**
   - Is this likely to stay true?
   - Or is it a temporary decision?

4. **Check for cold-start value:**
   - Would a brand-new agent benefit from knowing this?
   - Or is it something they'd figure out quickly?

### Step 4: Write Clear Entries

When promoting to AGENTS.md or USERS.md:

**Be concise and direct:**
```markdown
✓ **Archive policy:** Never delete. Move to z_archive/ instead.
✗ **Archive policy:** We have a policy where instead of deleting files, which can cause data loss, we prefer to move them to a folder called z_archive so they can be recovered later if needed.
```

**Be specific and actionable:**
```markdown
✓ **Branch naming:** Use feature/, fix/, refactor/ prefixes
✗ **Branch naming:** Use descriptive branch names
```

**Group related information:**
```markdown
✓ **Git workflow:**
   - Always work on feature branches (feature/, fix/, refactor/)
   - Never commit directly to main
   - Create PR for all changes
✗ **Git workflow:** Always work on feature branches
   **Git workflow:** Never commit directly to main
   **Git workflow:** Create PR for all changes
```

### Step 5: Update Files

Add promoted learnings to appropriate sections in AGENTS.md or USERS.md:

**AGENTS.md structure:**
```markdown
## Core Principles
[Universal principles that apply to all work]

## Rules
[Invariant rules loaded from agent/rules/]

## Key Files
[Critical files agents should know about]

## Workflow Patterns
[How work gets done in this workspace]
```

**USERS.md structure:**
```markdown
## User Profile
[Basic info: name, role]

## Preferences
[How user likes to work]

## Communication Style
[How user prefers to interact]

## Critical Context
[Essential background for effective collaboration]
```

### Step 6: Remove from Learnings

After promoting to AGENTS.md or USERS.md:
- **Remove from learnings-primary.md** (it's now in the global context)
- **Add reference note** if needed: "See AGENTS.md for git workflow details"

## Examples

### Example 1: Archive Policy

**Learning (appears in multiple projects):**
```markdown
- **[2026-04-10]** Moved old config files to z_archive/ instead of deleting
- **[2026-04-15]** Archived deprecated components rather than removing
- **[2026-04-18]** Archive policy: never delete, always move to z_archive/
```

**Evaluation:**
- ✓ Appears multiple times (pattern)
- ✓ Applies to all projects (universal)
- ✓ Invariant rule (never changes)
- ✓ Critical for workflows (affects file management)

**Promotion → AGENTS.md:**
```markdown
## Core Principles
- **Archive policy:** Never delete files. Move to z_archive/ instead. Only user can request permanent deletion.
```

### Example 2: User Communication Preference

**Learning (appears in conversation patterns):**
```markdown
- **[2026-04-18]** User prefers concise explanations without verbose justifications
- **[2026-04-18]** Use "my-" prefix (direct answer, no drawn-out rationale)
- **[2026-04-18]** "Keep it lightweight" - user values simplicity over process
```

**Evaluation:**
- ✓ Consistent communication pattern
- ✓ Affects agent behavior (how to respond)
- ✓ Useful for cold-start agents (immediate value)

**Promotion → USERS.md:**
```markdown
## Communication Style
- Direct and pragmatic
- Appreciates economy of words
- Prefers "what to do" over "why it's good"
- Values lightweight, common-sense approaches
```

### Example 3: Project-Specific (NOT Promoted)

**Learning (appears in one project):**
```markdown
- **[2026-04-18]** Use SQLite for Cupcake database (simpler than Postgres for this use case)
```

**Evaluation:**
- ✗ Project-specific (only applies to Cupcake)
- ✗ Implementation detail (not workflow-critical)
- ✗ Might change (database could be swapped)

**Action:** Keep in `my-projects/cupcake-design/learnings.md`, do NOT promote

## Tips

1. **Err on the side of NOT promoting** - AGENTS.md and USERS.md should be lean
2. **Look for n≥3 pattern** - if something appears 3+ times, it's likely a pattern
3. **Think "cold start"** - would a brand new agent need this immediately?
4. **Be aggressive about grouping** - combine related items under one header
5. **Review AGENTS.md/USERS.md** - remove stale entries during this review

## Common Issues

**Issue:** Not sure if learning is universal enough
**Solution:** Ask "Would this apply to a completely different project?" If no → don't promote

**Issue:** AGENTS.md/USERS.md getting too long
**Solution:** Merge related items; remove items that haven't been referenced in 100+ chats

**Issue:** Learning is important but project-specific
**Solution:** Keep in project learnings.md, don't promote (agents will read project context)

**Issue:** Can't tell if something is a pattern or one-off
**Solution:** Wait for next review cycle (50 more chats) - patterns will strengthen

## What NOT to Promote

- Temporary project decisions
- Implementation details (unless they're workspace-wide standards)
- Obvious or universal practices
- Information that's easy to infer from context
- Debugging notes or one-off fixes
- Tool syntax or API documentation (unless workspace-specific configuration)
