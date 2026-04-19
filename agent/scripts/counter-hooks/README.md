# Cursor Hooks for Agent Counter

This folder contains hook scripts that integrate the counter system with Cursor IDE's agent lifecycle.

## Hooks Configured

### `on-agent-turn.sh`
**Trigger:** `afterAgentThought` (each agent turn)  
**Action:** Increments counter by 1

### `on-agent-end.sh`
**Trigger:** `afterAgentResponse` (after agent completes response)  
**Action:** Checks counter for triggered consolidation actions

## Setup

Hooks are configured in `.cursor/hooks.json` at workspace root:

```json
{
  "hooks": {
    "afterAgentThought": {
      "command": "agent/scripts/counter-hooks/on-agent-turn.sh"
    },
    "afterAgentResponse": {
      "command": "agent/scripts/counter-hooks/on-agent-end.sh"
    }
  }
}
```

## How It Works

1. **Agent starts thinking** → `afterAgentThought` fires → `on-agent-turn.sh` increments counter
2. **Agent completes response** → `afterAgentResponse` fires → `on-agent-end.sh` checks counter
3. **If actions triggered** (5, 15, 50, 100) → User sees notification → Manually activate agent-memory skill

## Manual Testing

You can test the hooks manually:

```bash
# Test increment
./agent/scripts/counter-hooks/on-agent-turn.sh

# Test check
./agent/scripts/counter-hooks/on-agent-end.sh
```

## Troubleshooting

### Hooks not running
1. Check `.cursor/hooks.json` exists at workspace root
2. Verify scripts are executable: `ls -la agent/scripts/counter-hooks/`
3. Check logs: `log show --predicate 'eventMessage contains "cupcake-counter"' --last 5m`

### Counter not incrementing
1. Test script directly: `python3 agent/scripts/counter-increment.py`
2. Check counter file: `cat agent/counter-register.md | head -5`
3. Verify Python 3 is available: `which python3`

## Cursor Docs

For more on Cursor hooks: https://cursor.com/docs/agent/hooks
