# Deep Consolidation Reference

Detailed guide for aggressive pruning and reorganization of all learning files.

## When to Deep Consolidate

- Every 100 chat turns (triggered by counter-check script)
- When learnings feel cluttered or disorganized
- After major project completion
- When user explicitly requests workspace cleanup

## Purpose

Deep consolidation is the most aggressive maintenance cycle. The goal is to:
- **Prune outdated or irrelevant learnings**
- **Merge similar items across files**
- **Reorganize categories** (merge small ones, split large ones)
- **Optimize top register** in learnings-primary.md
- **Archive stale information**
- **Update AGENTS.md and USERS.md** with critical changes

Think of this as "spring cleaning" for the knowledge base.

## Process

### Step 1: Read Everything

Load all learning files into context:
```
my-learnings/learnings-primary.md
my-learnings/learning-categories/*.md
my-projects/*/learnings.md (all projects)
AGENTS.md
USERS.md
```

### Step 2: Identify Candidates for Pruning

Look for:

**Outdated information:**
- Technology/tool no longer used
- Decisions that were reversed
- Information superseded by newer learnings

**Irrelevant information:**
- No longer applies to current work
- One-off fixes that won't recur
- Overly specific trivia with no applicability

**Redundant information:**
- Same concept stated multiple ways
- Duplicates across files
- Similar items that should be merged

**Low-value information:**
- Obvious observations
- Information easily found elsewhere
- Temporary workarounds no longer needed

### Step 3: Score and Categorize

For each learning across ALL files, assign to one of these categories:

**KEEP (Top Register)** - Score 8-10:
- Essential for current work
- Frequently relevant
- Hard to rediscover
- Broadly applicable

**KEEP (Bottom Register)** - Score 5-7:
- Useful but not critical
- Occasionally relevant
- Moderate applicability

**KEEP (Category)** - Score 3-4:
- Worth preserving
- Narrow applicability
- Rarely referenced but valuable when needed

**ARCHIVE** - Score 1-2:
- Outdated
- Irrelevant
- Redundant

Use the same scoring criteria as consolidation:
- Value to project (40%)
- Criticality/Usefulness (40%)
- Complexity (10%)
- Breadth of applicability (10%)

### Step 4: Reorganize Categories

Review all files in `my-learnings/learning-categories/`:

**Merge small categories:**
If a category has <5 items, consider merging into related category or moving to bottom register.

Example:
```
learnings-bash-scripting.md (3 items)
learnings-shell-tips.md (4 items)
→ Merge into learnings-command-line.md (7 items)
```

**Split large categories:**
If a category has >30 items, consider splitting into subcategories.

Example:
```
learnings-python.md (45 items)
→ Split into:
   learnings-python-basics.md (15 items)
   learnings-python-async.md (12 items)
   learnings-python-performance.md (18 items)
```

**Rename unclear categories:**
If a category name is vague or misleading, rename it.

Example:
```
learnings-misc.md → learnings-workspace-tips.md
learnings-stuff.md → DELETE (redistribute items)
```

**Remove empty categories:**
Delete any category file with 0 items after pruning.

### Step 5: Merge Similar Items

Look for learnings that say the same thing in different ways:

**Example 1:**
```markdown
Before:
- Git branch naming: Use feature/ prefix for features
- When creating branches, always use feature/, fix/, or refactor/ prefix
- Branch naming convention: feature/*, fix/*, refactor/*

After:
- **Branch naming:** Use feature/, fix/, refactor/ prefixes (never generic names)
```

**Example 2:**
```markdown
Before:
- SQLite is simpler than Postgres for local dev
- Use SQLite over Postgres when you don't need advanced features
- Local development databases should use SQLite for simplicity

After:
- **Local DB:** Use SQLite over Postgres (simpler setup, sufficient for most needs)
```

### Step 6: Optimize Top Register

For `my-learnings/learnings-primary.md` top register:

1. **Ensure it's ≤ 30 items** (move excess to bottom)
2. **Order by importance** (most critical first)
3. **Group related items** (all git items together, etc.)
4. **Verify each item is truly top-tier** (rescore if needed)

**Optimal top register structure:**
```markdown
## Top Register (30/30)

### Core Principles (5 items)
1. **Archive policy:** Never delete. Move to z_archive/ instead.
2. **Economy principle:** Prioritize brevity, eliminate redundancy.
...

### Git Workflow (4 items)
6. **Branch naming:** Use feature/, fix/, refactor/ prefixes
7. **No direct commits:** Always work on feature branches, never commit to main
...

### Cursor/IDE (3 items)
11. **MCP tools:** Use CallMcpTool for external integrations
...

### Development Practices (8 items)
...
```

### Step 7: Archive Pruned Items

For learnings marked as ARCHIVE:

1. **Move to z_archive/ in appropriate location:**
   ```
   my-learnings/z_archive/2026-04-archived-learnings.md
   my-projects/{project}/z_archive/archived-learnings.md
   ```

2. **Document why archived:**
   ```markdown
   ## Archived 2026-04-18
   
   ### Outdated
   - ~~Use Webpack for bundling~~ (now using Vite)
   
   ### No Longer Relevant
   - ~~Python 2.7 compatibility fixes~~ (Python 2 EOL)
   
   ### Redundant
   - ~~Git commit messages should be descriptive~~ (obvious/generic)
   ```

3. **Keep archive organized:**
   - One archive file per quarter or year
   - Name with timestamp: `2026-Q2-archived-learnings.md`
   - Include reason for archival

### Step 8: Update AGENTS.md and USERS.md

During deep consolidation, review AGENTS.md and USERS.md for:

**Additions:**
- Strong patterns that emerged (see CRITICAL-REVIEW.md)
- New invariant rules discovered

**Removals:**
- Information that's no longer true
- Items that haven't been referenced in 100+ chats
- Redundant entries (merge related items)

**Clarifications:**
- Rewrite vague or verbose entries
- Add examples where helpful
- Update outdated information

### Step 9: Verify Consistency

Before finishing:

1. **Check all files are well-formed:**
   - Proper markdown syntax
   - Consistent formatting
   - No broken references

2. **Verify no duplicates remain:**
   - Same learning doesn't appear in multiple places
   - References between files are accurate

3. **Update metadata:**
   ```markdown
   **Last deep consolidation:** 2026-04-18
   **Top register count:** 30/30
   **Categories:** 12
   **Total learnings:** ~180
   ```

4. **Create consolidation summary:**
   Add to bottom of learnings-primary.md:
   ```markdown
   ## Consolidation History
   
   ### 2026-04-18 Deep Consolidation
   - Archived 23 outdated items
   - Merged 15 redundant learnings
   - Reorganized 4 categories (merged bash+shell → command-line)
   - Promoted 2 items to AGENTS.md
   ```

## Scoring Examples

### High-Value Learning (Keep in Top Register)

```markdown
**Branch naming:** Use feature/, fix/, refactor/ prefixes (never generic names)

Score: 9.2
- Value: 10 (used on every project)
- Criticality: 9 (prevents repo mess)
- Complexity: 7 (simple but easy to forget)
- Breadth: 10 (universal)
```

### Medium-Value Learning (Keep in Bottom Register)

```markdown
**Python __slots__:** Reduces memory by 40% but prevents dynamic attributes

Score: 6.5
- Value: 6 (useful for optimization)
- Criticality: 5 (nice-to-have, not essential)
- Complexity: 9 (non-obvious trade-off)
- Breadth: 5 (Python-specific)
```

### Low-Value Learning (Archive)

```markdown
**Fixed webpack config:** Changed publicPath to '/dist/'

Score: 2.3
- Value: 1 (one-off fix)
- Criticality: 1 (not applicable anymore)
- Complexity: 5 (was tricky at the time)
- Breadth: 1 (project-specific, outdated)
```

## Tips

1. **Be ruthless** - this is the time to aggressively prune
2. **Trust the archive** - if you're unsure, archive it (can retrieve later)
3. **Focus on patterns** - individual fixes are less valuable than patterns
4. **Think forward** - optimize for the NEXT 100 chats, not the last 100
5. **Rewrite for clarity** - if a learning is confusing, rewrite it during deep consolidation

## Common Issues

**Issue:** Worried about losing important information
**Solution:** Archive (don't delete) - it's recoverable if needed

**Issue:** Can't decide between two similar learnings
**Solution:** Merge them - combine into one clearer statement

**Issue:** Top register keeps filling up after pruning
**Solution:** Be more aggressive with scoring; some items may not be as critical as they seem

**Issue:** Categories feel arbitrary
**Solution:** Focus on usefulness - would you look here to find this info?

**Issue:** Deep consolidation taking too long
**Solution:** Break into chunks: day 1 = prune, day 2 = reorganize, day 3 = verify

## What Makes This "Deep"

Regular consolidation (every 15 chats):
- Adds new learnings
- Enforces 30-item cap
- Basic deduplication

Deep consolidation (every 100 chats):
- **Cross-file analysis** (looks at ALL learnings together)
- **Aggressive pruning** (archives low-value items)
- **Category reorganization** (merge/split/rename)
- **Merges similar items** across files
- **Optimizes top register** for maximum value
- **Updates AGENTS.md/USERS.md** based on patterns
- **Creates consolidation summary** for history

## Success Criteria

After deep consolidation:
- ✓ Top register is ≤ 30 items, optimally ordered
- ✓ No duplicate learnings across files
- ✓ All categories have clear purpose and reasonable size (5-30 items)
- ✓ Outdated/irrelevant items are archived with explanations
- ✓ AGENTS.md and USERS.md are up-to-date
- ✓ Files are well-formatted and consistent
- ✓ Consolidation summary is documented
- ✓ Total learnings count is reasonable (<300 items across all files)
