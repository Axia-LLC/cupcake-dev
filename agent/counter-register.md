---
current_counter: 0
last_updated: 2026-04-18T00:00:00Z
---

# Agent Counter Register

This file tracks the chat counter and defines periodic consolidation tasks.

## Counter Programs

| Modulo | Period | Action | Description |
|--------|--------|--------|-------------|
| 5 | Every 5 chats | glean-chat | Extract learnings, decisions, and key insights from current conversation |
| 15 | Every 15 chats | consolidate-gleanings | Merge all gleaning files into learnings files |
| 50 | Every 50 chats | review-critical | Review all learnings to identify items for USERS.md and AGENTS.md |
| 100 | Every 100 chats | deep-consolidation | Aggressive pruning, reorganization, and optimization of all learning files |

## How It Works

1. **Start of turn:** `agent/scripts/counter-increment.py` runs, increments counter by 1
2. **End of turn:** `agent/scripts/counter-check.py` runs, checks counter % period for each row
3. If remainder is 0, the agent activates the `agent-memory` skill with the corresponding action
4. The skill processes the action according to its instructions

## Integration with Hooks

This system is designed to work with IDE hooks:

**Hook: On Agent Start**
```bash
python agent/scripts/counter-increment.py
```

**Hook: On Agent End**
```bash
python agent/scripts/counter-check.py
```

The counter-check script outputs triggered actions. The hook can then:
1. Parse the output to identify actions
2. Prompt the agent to activate the agent-memory skill
3. Pass the action name to the skill

## Counter State

Current counter: **15**  
Last updated: 2026-04-19T00:04:15Z

## Notes

- Counter persists across chat sessions
- Counter increments on every turn (including this one)
- Actions trigger based on modulo arithmetic (e.g., counter=5 → 5%5=0 → trigger)
- Multiple actions can trigger on the same turn (e.g., counter=30 triggers both 5 and 15)
