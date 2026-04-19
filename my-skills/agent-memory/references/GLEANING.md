# Gleaning Reference

Detailed guide for extracting learnings from conversations.

## When to Glean

- Every 5 chat turns (triggered by counter-check script)
- When user explicitly requests it
- When you recognize a significant learning that should be captured

## What Makes a Good Gleaning

A good gleaning is:
- **Concise:** 1-2 sentences maximum per item
- **Contextual:** Includes enough context to be understood later
- **Actionable:** Focuses on what was learned, not what was discussed
- **Specific:** Concrete decisions/findings, not vague observations

A bad gleaning is:
- Verbose: Multiple paragraphs explaining background
- Context-free: "We fixed the bug" (which bug? how?)
- Conversational: "The user asked about X and we talked about Y"
- Generic: "We learned something interesting about JavaScript"

## Gleaning Types

### Decision
A choice that was made about architecture, implementation, or process.

**Good examples:**
```markdown
- **Decided:** Use SQLite over Postgres for local development (simpler setup, sufficient for current scale)
- **Decided:** Implement webhook retry with exponential backoff (max 5 attempts, cap at 60s)
```

**Bad examples:**
```markdown
- **Decided:** We should use a database (too vague - which database? why?)
- **Decided:** After discussing various options and considering the trade-offs, we ultimately came to the conclusion that... (too verbose)
```

### Finding
Something discovered during the conversation - a bug, optimization, or insight.

**Good examples:**
```markdown
- **Found:** Regex in email validator causes 10s timeout on malformed input (catastrophic backtracking)
- **Found:** Cursor can use MCP tools via CallMcpTool for external integrations
```

**Bad examples:**
```markdown
- **Found:** There's a problem with the code (what problem? where?)
- **Found:** Some interesting things about how the system works (vague, not actionable)
```

### Resolution
A blocker or problem that was solved.

**Good examples:**
```markdown
- **Resolved:** Git merge conflicts in package.json by accepting theirs + manual dep check
- **Resolved:** API rate limit errors by implementing token bucket (100 req/min)
```

**Bad examples:**
```markdown
- **Resolved:** Fixed the issue (which issue?)
- **Resolved:** We figured out the problem and made it work (how?)
```

### Learning
A pattern, technique, or principle discovered.

**Good examples:**
```markdown
- **Learned:** Python's `__slots__` reduces memory by 40% but prevents dynamic attributes
- **Learned:** User prefers branches named `feature/`, `fix/`, `refactor/` (not generic names)
```

**Bad examples:**
```markdown
- **Learned:** How to use Python better (vague)
- **Learned:** There are trade-offs in software design (too generic)
```

### Procedure
A workflow, process, or step-by-step "how-to" that was established or refined.

**Good examples:**
```markdown
- **Procedure:** Deploy to staging: (1) run test suite, (2) docker build -t app:latest, (3) push to registry, (4) kubectl apply -f staging.yaml, (5) verify health endpoint
- **Procedure:** Debug memory leaks: enable profiler → capture heap snapshot → compare snapshots → identify retained objects → trace allocation path → fix
- **Procedure:** Code review checklist: tests pass → linter clean → no hardcoded secrets → changelog updated → docs reflect changes
```

**Bad examples:**
```markdown
- **Procedure:** Do the deployment (not specific - no steps)
- **Procedure:** We have a deployment process (describes existence, not the actual process)
- **Procedure:** Deploy using Docker and kubectl (too vague, missing steps)
```

**When to use Procedure vs Learning:**
- **Procedure:** "Here's HOW to do X" (step-by-step workflow)
- **Learning:** "We discovered that X works well" (pattern or insight)

Example:
```markdown
- **Procedure:** Database migration: backup → run migration script → verify schema → test rollback
- **Learned:** Always test rollback procedure before production migrations (insight about the procedure)
```

## Determining Gleaning Location

One gleaning session can create multiple files in different locations. Use this logic:

### Project-specific gleanings
If the conversation is about a specific project in `my-projects/`:
```
my-projects/20260418-cupcake-design/gleanings.md
```

**Indicators:**
- Discussion references project files
- Context is scoped to project deliverables
- Learning applies only to this project

### Workspace-level gleanings
If the conversation is about workspace tools, setup, or cross-cutting concerns:
```
gleanings.md (at workspace root)
```

**Indicators:**
- Discussion about git workflows
- Cursor IDE configuration
- General development practices
- Cross-project patterns

### Skills or development gleanings
If the conversation is about skill development or dev environment:
```
my-skills/gleanings.md
my-dev/gleanings.md
```

**Indicators:**
- Creating or modifying skills
- Development environment setup
- Tool configuration

## Format Template

```markdown
## [Type] - YYYY-MM-DD HH:MM
**Context:** [Brief description of what was being discussed]
- **Decided:** [If applicable]
- **Found:** [If applicable]
- **Resolved:** [If applicable]
- **Learned:** [If applicable]
```

**Only include applicable fields.** If there was no decision, don't include "Decided: N/A".

## Examples

### Good Gleaning (Concise)

```markdown
## Decision - 2026-04-18 14:23
**Context:** Cupcake folder structure design
- **Decided:** Use FAKEROOT/ as literal package folder (not conceptual)
- **Decided:** Template lives in my-projects/template/ with example files
- **Learned:** Template files should contain instructions (compact templating approach)
```

### Good Gleaning (Mixed Types)

```markdown
## Finding - 2026-04-18 15:45
**Context:** Agent-memory consolidation logic
- **Found:** Scoring on frequency-of-reference is too complex (breadth covers it)
- **Decided:** Score learnings on: value (HIGH), criticality (HIGH), complexity (MED), breadth (MED)
- **Resolved:** 30-item cap enforcement mechanism (score and demote lowest)
```

### Bad Gleaning (Too Verbose)

```markdown
## Decision - 2026-04-18 14:23
**Context:** We were discussing the folder structure for Cupcake and trying to figure out where everything should go
- **Decided:** After considering various options, we decided that it would be best to use a folder called FAKEROOT that would serve as the package folder. This is a literal folder, not just a conceptual one. We also talked about where the template should live, and we decided it should be in my-projects/template/. The template files will contain instructions because this is a more compact way to do templating than creating separate skill files. We also discussed how new projects should be created...
```

### Bad Gleaning (Vague)

```markdown
## Learning - 2026-04-18 15:45
**Context:** Memory stuff
- **Learned:** Some things about how to manage learnings
- **Decided:** It should work a certain way
```

## Tips

1. **Write gleanings immediately after the learning occurs** - don't wait until end of session
2. **One gleaning per logical topic** - don't combine unrelated items
3. **Use the taxonomy flexibly** - if something doesn't fit, use your judgment
4. **Err on the side of concision** - you can always expand during consolidation if needed
5. **Include technical specifics** - version numbers, file paths, exact commands when relevant

## What NOT to Glean

- Conversational pleasantries or acknowledgments
- Repeated information already in learnings
- Transient debugging steps (unless they reveal a pattern)
- Questions that were asked but not answered
- Plans that weren't executed
- Obvious or trivial observations

## Consolidation Note

Remember: gleanings are **temporary**. They will be deleted after the next consolidation cycle (every 15 chats). Focus on capturing the essence, knowing you'll have a chance to refine during consolidation.
