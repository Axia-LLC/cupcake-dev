# Cupcake Quick Start Guide

Get up and running with Cupcake in 5 minutes.

---

## Step 1: Install (2 min)

```bash
# Navigate to your new workspace
cd /path/to/your/workspace

# Copy Cupcake files
cp -r /path/to/cupcake/FAKEROOT/* .

# Verify structure
ls -la
# Should see: AGENTS.md, USERS.md, LEARNINGS.md, agent/, my-*/
```

---

## Step 2: Configure (1 min)

Edit `USERS.md`:

```markdown
**Name:** Your Name
**Role:** Developer
```

That's it! Everything else is optional.

---

## Step 3: Create First Project (2 min)

```bash
# Get today's date
DATE=$(date +%Y%m%d)

# Copy template
cp -r my-projects/template/YYYYMMDD-\[topic-name\] my-projects/${DATE}-my-first-project

# Start working
cd my-projects/${DATE}-my-first-project
# Edit readme.md, use scratchpad.md for tasks
```

---

## Step 4: Start Using Agent Memory

### Option A: Automatic (with hooks)

Set up IDE hooks (Cursor example):

```bash
mkdir -p .cursor/hooks

# Create on-agent-start hook
cat > .cursor/hooks/on-agent-start.sh << 'EOF'
#!/bin/bash
python agent/scripts/counter-increment.py
EOF

# Create on-agent-end hook
cat > .cursor/hooks/on-agent-end.sh << 'EOF'
#!/bin/bash
python agent/scripts/counter-check.py
EOF

# Make executable
chmod +x .cursor/hooks/*.sh
```

### Option B: Manual (no hooks)

Check counter periodically:

```bash
python agent/scripts/counter-check.py
```

When actions trigger, tell your AI agent:
> "Activate the agent-memory skill with action: [action-name]"

---

## What Happens Next

### First 5 Chats
- Counter increments with each turn
- At chat 5: Agent gleans conversation, creates `gleanings.md`

### First 15 Chats
- At chat 15: Agent consolidates gleanings into learnings
- Your `my-learnings/learnings-primary.md` starts filling up

### First 50 Chats
- At chat 50: Agent reviews learnings for critical patterns
- Important patterns get promoted to `AGENTS.md` / `USERS.md`

### First 100 Chats
- At chat 100: Deep consolidation
- Aggressive pruning, reorganization, optimization

---

## Daily Workflow

### Starting Work

1. Check scratchpad for unchecked tasks:
   ```bash
   cat my-projects/20260418-my-project/scratchpad.md
   ```

2. Resolve any unchecked items first (checkbox rule)

3. Start working on new tasks

### During Work

1. Add tasks to scratchpad with checkboxes
2. Check them off as you complete them
3. Record important learnings in `learnings.md`

### Agent Does Automatically

- Increments counter each turn
- Gleans insights every 5 chats
- Consolidates every 15 chats
- Reviews patterns every 50 chats
- Deep cleans every 100 chats

---

## Key Files to Know

| File | Purpose | When to Use |
|------|---------|-------------|
| `scratchpad.md` | Temporary working notes | During active work |
| `learnings.md` | Permanent project insights | When you learn something important |
| `AGENTS.md` | Critical info for AI agents | Rarely (auto-updated) |
| `USERS.md` | Info about you | Setup, then rarely |
| `learnings-primary.md` | Top learnings (max 30) | Check for quick context |

---

## Core Rules

1. **Archive, don't delete**
   ```bash
   # Good
   mv old-file.md z_archive/
   
   # Bad
   rm old-file.md
   ```

2. **Respect checkboxes**
   - ✅ = done (reference only)
   - ☐ = must resolve before moving on

3. **Practice economy**
   - Be brief
   - Cut redundancy
   - Focus on signal

---

## Troubleshooting

### "Counter not working"
```bash
# Check if scripts are executable
ls -l agent/scripts/*.py

# Make them executable if needed
chmod +x agent/scripts/*.py

# Test manually
python agent/scripts/counter-increment.py
python agent/scripts/counter-check.py
```

### "Too many learnings"
```bash
# Run deep consolidation manually
# Tell your AI agent:
# "Activate agent-memory skill with action: deep-consolidation"
```

### "Can't find template"
```bash
# Template is here:
ls my-projects/template/YYYYMMDD-\[topic-name\]/
```

---

## Next Steps

1. **Read the rules:** `cat agent/rules/*.md`
2. **Explore agent-memory:** `cat my-skills/agent-memory/SKILL.md`
3. **Create a real project:** Use the template
4. **Let the system learn:** Work normally, let consolidation happen

---

## Getting Help

- **Full docs:** See `README.md`
- **Agent memory details:** See `my-skills/agent-memory/references/*.md`
- **Rules:** See `agent/rules/*.md`

---

Happy building! 🧁
