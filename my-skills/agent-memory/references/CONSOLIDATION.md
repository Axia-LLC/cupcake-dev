# Consolidation Reference

Detailed guide for consolidating gleanings into learnings.

## When to Consolidate

- Every 15 chat turns (triggered by counter-check script)
- When user explicitly requests it
- When gleanings files are getting large (>10 entries)

## Consolidation Process

### Step 1: Gather All Gleanings

Read all `gleanings.md` files across the workspace:
```
my-projects/*/gleanings.md
my-skills/gleanings.md
my-dev/gleanings.md
gleanings.md (root)
```

### Step 2: Sort by Destination

For each gleaning, determine where it should be consolidated:

**Project learnings** → `my-projects/{project}/learnings.md`
- Project-specific decisions, findings, resolutions
- Only applies to that project
- Keep flat structure (no top/bottom register)

**Workspace learnings** → `my-learnings/learnings-primary.md`
- Cross-project patterns
- Workspace-level tools and configurations
- General principles and techniques
- Has 30-item cap on top register

**Category overflow** → `my-learnings/learning-categories/learnings-{category}.md`
- Items pushed from bottom register
- Archived learnings still worth keeping
- Organized by topic (git, python, architecture, etc.)

### Step 3: Merge and Deduplicate

Before adding to learnings files:

1. **Check for duplicates:** Does this already exist in some form?
2. **Check for mergers:** Can this be combined with an existing item?
3. **Check for updates:** Does this supersede an existing item?

**Special handling for procedures:**
- Keep step-by-step workflows intact (don't over-summarize)
- Preserve numbered steps or sequential flow
- Include "when to use" conditions if present
- Note any gotchas or edge cases

**Example - Duplicate:**
```markdown
Existing: "Use SQLite for local dev (simpler setup)"
New: "Decided to use SQLite for development database"
Action: Skip (already captured)
```

**Example - Merger:**
```markdown
Existing: "API rate limit: 100 req/min"
New: "Implemented token bucket for API rate limiting"
Action: Merge → "API rate limit: 100 req/min via token bucket"
```

**Example - Update:**
```markdown
Existing: "Use Postgres for database"
New: "Switched from Postgres to SQLite (simpler for current scale)"
Action: Replace with new decision
```

### Step 4: Format for Learnings

Transform gleaning format into learnings format:

**Gleaning format:**
```markdown
## Decision - 2026-04-18 14:23
**Context:** Cupcake folder structure design
- **Decided:** Use FAKEROOT/ as literal package folder
```

**Learnings format (project-level):**
```markdown
- **[2026-04-18]** FAKEROOT/ is literal package folder for distribution (not conceptual)
```

**Learnings format (workspace-level top register):**
```markdown
1. **Git branches:** Always use feature/, fix/, refactor/ prefixes; never commit to main
2. **Archive policy:** Move to z_archive/ instead of deleting files
3. **Checkbox rule:** Checked = done (reference only); unchecked = must resolve before proceeding
```

**Procedural learnings format:**

Procedures need special formatting to preserve their step-by-step nature:

```markdown
**Gleaning:**
## Procedure - 2026-04-18
**Context:** Deploying to staging environment
- **Procedure:** Deploy: run tests → build → push → kubectl apply → verify

**Consolidated to learning:**
- **[Procedure]** Staging deploy: (1) run test suite, (2) docker build -t app:latest, (3) push to registry, (4) kubectl apply -f staging.yaml, (5) verify health endpoint. Always check logs before marking complete.
```

Key formatting for procedures:
- Tag with **[Procedure]** or **[How-to]** prefix for easy identification
- Preserve numbered steps or clear sequence
- Include verification/validation steps
- Note common gotchas if any

### Step 5: Enforce 30-Item Cap (Workspace Learnings Only)

If `my-learnings/learnings-primary.md` top register exceeds 30 items after adding new learnings:

#### Scoring Criteria

Score each item 1-10 on:

1. **Value to project** (HIGH weight, 40%)
   - 10: Essential for current work
   - 5: Useful but not critical
   - 1: Rarely relevant

2. **Criticality/Usefulness** (HIGH weight, 40%)
   - 10: Must-know information
   - 5: Nice-to-know
   - 1: Optional

3. **Complexity** (MEDIUM weight, 10%)
   - 10: Very hard to rediscover (obscure fix, non-obvious solution)
   - 5: Moderate difficulty
   - 1: Easy to look up or figure out

4. **Breadth of applicability** (MEDIUM weight, 10%)
   - 10: Applies to all projects
   - 5: Applies to several projects
   - 1: Specific to one project

**Weighted score formula:**
```
Score = (Value × 0.4) + (Criticality × 0.4) + (Complexity × 0.1) + (Breadth × 0.1)
```

#### Demotion Process

1. Score all items in top register
2. Sort by score (lowest to highest)
3. Move lowest-scoring items to bottom register until top register ≤ 30
4. Document why items were demoted (helps with future review)

**Example:**
```markdown
## Top Register (30/30)
1. **Git branches:** Always use feature/, fix/, refactor/ prefixes; never commit to main
   [Score: 9.5 - High value, critical for workflow, broadly applicable]
...

## Bottom Register
- **[Demoted 2026-04-18]** Python's `__slots__` reduces memory by 40% but prevents dynamic attributes
  [Score: 6.2 - Useful but narrow applicability, easy to look up]
```

### Step 6: Category Management

When adding to `learning-categories/`:

**Create new category if:**
- 3+ related learnings don't fit existing categories
- Topic is distinct enough to warrant separation
- Use kebab-case: `learnings-git-workflows.md`

**Merge categories if:**
- Two categories have similar content
- Category has <5 items and fits elsewhere
- Reduces cognitive overhead

**Category examples:**
```
learnings-git-workflows.md
learnings-python-patterns.md
learnings-api-design.md
learnings-cursor-tips.md
learnings-debugging-techniques.md
```

**Don't create categories for:**
- Single learnings (put in bottom register instead)
- Overly specific topics (merge into broader category)
- Temporary information (should be in project learnings)

### Step 7: Clean Up

After consolidation is complete:

1. **Delete all gleanings files:**
   ```bash
   rm gleanings.md
   rm my-projects/*/gleanings.md
   rm my-skills/gleanings.md
   rm my-dev/gleanings.md
   ```

2. **Verify learnings files are well-formed:**
   - Top register ≤ 30 items
   - No duplicate entries
   - Consistent formatting

3. **Update metadata:**
   ```markdown
   **Last consolidated:** 2026-04-18
   **Top register count:** 28/30
   ```

## Project Learnings Format

Project learnings are simple, flat files with no structure beyond chronological order:

```markdown
# Learnings - Cupcake Design

**Purpose:** Permanent record of key insights and decisions for this project

---

## Key Decisions

- **[2026-04-18]** FAKEROOT/ is literal package folder for distribution
- **[2026-04-18]** Use "my-" prefix for folders (differentiates from external projects)
- **[2026-04-18]** gleanings.md is temporary (pruned every 15 chats), learnings.md is permanent

## Technical Insights

- **[2026-04-18]** Counter system uses modulo to trigger periodic actions (5, 15, 50, 100)
- **[2026-04-18]** Scoring learnings on value+criticality (HIGH), complexity+breadth (MEDIUM)

## Process Notes

- **[2026-04-18]** Keep consolidation lightweight - use common sense over rigid rules
- **[2026-04-18]** No automatic expiry - manually archive if irrelevant
```

No need for top/bottom registers or 30-item caps in project learnings.

## Workspace Learnings Format

Workspace learnings use structured top/bottom register:

```markdown
# Learnings Primary

**Purpose:** The most critical and current learnings, organized by priority

---

## Top Register (Maximum 30 Items)

*The absolute most important learnings. When this hits 30 items, new entries push old ones to the bottom register.*

1. **Git branches:** Always use feature/, fix/, refactor/ prefixes; never commit to main
2. **Archive policy:** Move to z_archive/ instead of deleting files
3. **Checkbox rule:** Checked = done (reference only); unchecked = must resolve before proceeding
...

---

## Bottom Register (Infinite, Truncated)

*Secondary learnings that may be promoted or categorized. This section is linked to category files for deeper storage.*

### Recent Additions

- **[Demoted 2026-04-18]** Python's `__slots__` reduces memory by 40% but prevents dynamic attributes
- **[Added 2026-04-15]** VS Code settings sync via Settings Sync extension

### Archived References

*Links to categorized learnings in `learning-categories/`*

- Git workflows: See [learnings-git-workflows.md](learning-categories/learnings-git-workflows.md)
- Python patterns: See [learnings-python-patterns.md](learning-categories/learnings-python-patterns.md)

---

**Last consolidated:** 2026-04-18
**Top register count:** 28/30
```

## Tips

1. **Be aggressive about merging** - if two items are 70% similar, combine them
2. **Prioritize clarity** - rewrite awkward gleanings for better readability
3. **Maintain chronology** - keep [YYYY-MM-DD] timestamps for traceability
4. **Don't hoard** - if something doesn't meet scoring criteria, demote it
5. **Review category structure** - periodically check if categories need merging

## Common Issues

**Issue:** Gleanings are too verbose
**Solution:** Rewrite for concision during consolidation

**Issue:** Not sure if learning is project or workspace-level
**Solution:** Ask "Does this apply to other projects?" If yes → workspace; if no → project

**Issue:** Top register keeps exceeding 30
**Solution:** Be more aggressive with scoring; consider if items can be merged

**Issue:** Too many categories (>20)
**Solution:** Merge related categories during next deep consolidation

**Issue:** Can't decide between two items for demotion
**Solution:** Move both to bottom register; they can be promoted later if needed
