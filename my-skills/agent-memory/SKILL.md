---
name: agent-memory
description: Automated learning consolidation system that gleans insights from conversations, consolidates learnings, and maintains workspace knowledge. Use when chat counter triggers consolidation actions (every 5, 15, 50, or 100 chats), or when manually requested by user.
license: MIT
compatibility: Requires access to workspace files and chat history. Designed for Cursor IDE with hooks support.
metadata:
  version: "1.0"
  author: cupcake
---

# Agent Memory Skill

This skill manages the automated learning consolidation system that helps maintain workspace knowledge across chat sessions.

## Overview 📋 (Start Here)

Agent Memory runs on a counter-based schedule:
- **Every 5 chats:** Glean current conversation for learnings
- **Every 15 chats:** Consolidate gleanings into learnings
- **Every 50 chats:** Review learnings for critical info to promote
- **Every 100 chats:** Deep consolidation and pruning

## Core Principles 📋 (Always Apply)

1. **Economy First:** Prioritize brevity, eliminate redundancy
2. **Useful Over Complete:** Keep only actionable, critical information
3. **Zero-Context Ready:** Any stateless agent should be able to use the learnings
4. **Atomic Structure:** Each learning is self-contained and clear
5. **Never Delete:** Archive irrelevant items, don't delete

## When This Skill Is Activated 📚 (Read As Needed)

This skill is typically triggered by:
1. **Automatic:** Hook fires at end of chat turn, counter-check script determines if action needed
2. **Manual:** User explicitly requests gleaning or consolidation
3. **On-demand:** Agent recognizes important learning that should be captured immediately

## Actions 📚 (Detailed Guides)

### 1. Glean Chat (Every 5 chats)

Extract key information from recent conversation:

**What to capture:**
- **Decisions:** Architectural, technical, or process choices made
- **Findings:** Bugs discovered, optimizations found, insights gained
- **Resolutions:** Blockers removed, problems solved
- **Learnings:** Patterns, techniques, principles discovered
- **Procedures:** Workflows, processes, step-by-step "how-to"s established or refined

**Where to write:**
- If discussion is project-specific → `my-projects/{project}/gleanings.md`
- If discussion is workspace/tool-related → `gleanings.md` (at root)
- If discussion is skill/dev-related → `my-skills/gleanings.md` or `my-dev/gleanings.md`
- One gleaning session may create multiple files in different locations

**Format:**
```markdown
## [Type] - YYYY-MM-DD HH:MM
**Context:** [Project/concern/category]
- **Decided:** [Brief decision]
- **Found:** [Brief finding]
- **Resolved:** [Brief resolution]
- **Learned:** [Brief learning]
```

**Guidelines:**
- Be concise - balance economy with thoroughness
- Use gleaning type (Decision/Finding/Resolution/Learning) but stay flexible
- Don't force-fit into ill-fitting categories
- Include enough context for future agents to understand

See [references/GLEANING.md](references/GLEANING.md) for detailed examples. 🔬 (On-Demand)

### 2. Consolidate Gleanings (Every 15 chats)

Merge all gleaning files into learnings files:

**Process:**
1. Read all `gleanings.md` files in workspace
2. For each gleaning, determine if it belongs in:
   - Project `learnings.md` (project-specific)
   - `my-learnings/learnings-primary.md` (workspace-level)
   - Category file in `my-learnings/learning-categories/` (archived overflow)
3. Merge similar items, eliminate redundancy
4. Enforce 30-item cap on `learnings-primary.md` top register
5. Delete all `gleanings.md` files after consolidation

**30-Item Cap Enforcement:**
When `learnings-primary.md` top register exceeds 30 items:
1. Score each item on:
   - **Value to project** (HIGH weight) - how useful?
   - **Criticality/Usefulness** (HIGH weight) - essential or nice-to-have?
   - **Complexity** (MEDIUM weight) - hard to rediscover?
   - **Breadth of applicability** (MEDIUM weight) - one project or many?
2. Move lowest-scoring items to bottom register
3. Consider merging similar items to stay under 30

See [references/CONSOLIDATION.md](references/CONSOLIDATION.md) for detailed process. 🔬 (On-Demand)

### 3. Review Critical Info (Every 50 chats)

Identify learnings worthy of promotion to `USERS.md` or `AGENTS.md`:

**Promotion Criteria:**
Ask for each learning:
- **For AGENTS.md:** "Do ALL zero-context, stateless agents need to know this about how they should work?"
- **For USERS.md:** "Is this useful info about the user that agents should know?"

Focus on **cold-start effectiveness** - what helps new agents be productive immediately?

**What qualifies:**
- Cross-project patterns
- Essential user preferences
- Invariant rules or constraints
- Critical workflow information
- NOT project-specific details
- NOT temporary information

See [references/CRITICAL-REVIEW.md](references/CRITICAL-REVIEW.md) for examples. 🔬 (On-Demand)

### 4. Deep Consolidation (Every 100 chats)

Aggressive pruning and reorganization:

1. Review all learning files across workspace
2. Merge similar items across categories
3. Archive outdated or irrelevant learnings (move to `z_archive/`)
4. Reorganize categories if needed (merge small categories)
5. Ensure top register in `learnings-primary.md` is optimally ordered
6. Update `AGENTS.md` and `USERS.md` with critical changes

See [references/DEEP-CONSOLIDATION.md](references/DEEP-CONSOLIDATION.md) for detailed process. 🔬 (On-Demand)

## File Structure 📚 (Reference)

```
my-projects/{project}/
  learnings.md          # Project-specific learnings (flat file)
  gleanings.md          # Temporary gleanings (deleted after consolidation)

my-learnings/
  learnings-primary.md  # Top 30 + bottom register (workspace-level)
  learning-categories/
    learnings-{category}.md  # Categorized overflow (kebab-case)

gleanings.md            # Temporary workspace gleanings (deleted after consolidation)
AGENTS.md               # Critical info for all agents
USERS.md                # Critical info about user
```

## Category Management

When creating categories in `my-learnings/learning-categories/`:

- Use **kebab-case** naming: `learnings-git-workflows.md`, `learnings-python-patterns.md`
- **Merge into existing categories** when it makes sense
- Use **common sense** - no rigid rules
- Keep it **lightweight and repeatable**
- Prefer broader categories over narrow ones

## Important Notes

- **Gleanings are temporary** - they only exist between pruning cycles
- **Never count references** - too much overhead, use scoring criteria instead
- **No automatic expiry** - manually archive if irrelevant
- **Economy is paramount** - when in doubt, be more concise
- **Preserve checkboxes** - never modify completed checkboxes in learnings

## Troubleshooting

- **Too many categories?** → Merge related categories during deep consolidation
- **Top register exceeds 30?** → Score and demote lowest-value items
- **Gleanings not being captured?** → Check counter-register.md for correct counter value
- **Learnings seem stale?** → Run deep consolidation to prune and reorganize

---

*For implementation details, see the references/ directory.*
