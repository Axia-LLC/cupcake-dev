#!/bin/bash
# Hook: After Agent Response
# Purpose: Check if consolidation actions should trigger

# Get workspace root (parent of .cursor)
WORKSPACE_ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"

# Check counter and output triggered actions
OUTPUT=$(python3 "$WORKSPACE_ROOT/agent/scripts/counter-check.py" 2>&1)
EXIT_CODE=$?

# Log the output
echo "$OUTPUT" | logger -t cupcake-counter

# If actions were triggered, notify via echo
if echo "$OUTPUT" | grep -q "ACTIONS:"; then
    ACTIONS=$(echo "$OUTPUT" | grep "ACTIONS:" | cut -d: -f2 | tr -d ' ')
    echo ""
    echo "🧁 Cupcake Memory Actions Triggered:"
    echo "$OUTPUT" | grep "•"
    echo ""
    echo "💡 To execute: Activate agent-memory skill with action(s): $ACTIONS"
    echo ""
fi

exit 0
