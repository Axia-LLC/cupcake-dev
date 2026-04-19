#!/bin/bash
# Hook: After Agent Thought (each turn)
# Purpose: Increment counter at start of agent thinking

# Get workspace root (parent of .cursor)
WORKSPACE_ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"

# Increment counter
python3 "$WORKSPACE_ROOT/agent/scripts/counter-increment.py" 2>&1 | logger -t cupcake-counter

exit 0
