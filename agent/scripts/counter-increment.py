#!/usr/bin/env python3
"""
Counter Increment Script

Reads the current counter from agent/counter-register.md, increments it by 1,
and writes it back. This script is triggered by a hook at the start of each chat turn.

Usage:
    python counter-increment.py
"""

import re
import sys
from pathlib import Path
from datetime import datetime, timezone


def find_workspace_root():
    """Find the workspace root by looking for agent/counter-register.md"""
    current = Path.cwd()
    
    # Try current directory first
    if (current / "agent" / "counter-register.md").exists():
        return current
    
    # Try parent directories
    for parent in current.parents:
        if (parent / "agent" / "counter-register.md").exists():
            return parent
    
    # If not found, return current directory and let it fail gracefully
    return current


def increment_counter():
    """Increment the counter in counter-register.md"""
    root = find_workspace_root()
    register_path = root / "agent" / "counter-register.md"
    
    if not register_path.exists():
        print(f"Error: counter-register.md not found at {register_path}", file=sys.stderr)
        sys.exit(1)
    
    # Read the file
    content = register_path.read_text()
    
    # Extract current counter from YAML frontmatter
    match = re.search(r'^current_counter:\s*(\d+)', content, re.MULTILINE)
    if not match:
        print("Error: current_counter not found in YAML frontmatter", file=sys.stderr)
        sys.exit(1)
    
    current_counter = int(match.group(1))
    new_counter = current_counter + 1
    
    # Get current timestamp in ISO format
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    
    # Update counter and timestamp in YAML
    content = re.sub(
        r'^current_counter:\s*\d+',
        f'current_counter: {new_counter}',
        content,
        flags=re.MULTILINE
    )
    content = re.sub(
        r'^last_updated:.*$',
        f'last_updated: {timestamp}',
        content,
        flags=re.MULTILINE
    )
    
    # Also update the "Current counter" line in the body
    content = re.sub(
        r'^Current counter:\s*\*\*\d+\*\*',
        f'Current counter: **{new_counter}**',
        content,
        flags=re.MULTILINE
    )
    content = re.sub(
        r'^Last updated:.*$',
        f'Last updated: {timestamp}',
        content,
        flags=re.MULTILINE
    )
    
    # Write back
    register_path.write_text(content)
    
    print(f"✓ Counter incremented: {current_counter} → {new_counter}")
    return new_counter


if __name__ == "__main__":
    try:
        increment_counter()
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
