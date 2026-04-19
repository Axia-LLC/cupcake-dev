#!/usr/bin/env python3
"""
Counter Check Script

Reads the current counter from agent/counter-register.md and checks if any
periodic actions should be triggered based on modulo operations defined in
the counter register table.

This script is triggered by a hook at the end of each chat turn.

Usage:
    python counter-check.py
"""

import re
import sys
from pathlib import Path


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
    
    return current


def parse_counter_register(content):
    """Parse the counter register table to extract modulo programs"""
    programs = []
    
    # Find the table section (starts after "| Modulo | Period | Action")
    in_table = False
    for line in content.split('\n'):
        # Skip until we find the table header
        if '| Modulo |' in line or '| Period |' in line:
            in_table = True
            continue
        
        # Skip separator line
        if in_table and '|---' in line:
            continue
        
        # Parse table rows
        if in_table and line.startswith('|'):
            parts = [p.strip() for p in line.split('|')[1:-1]]  # Remove empty first/last
            if len(parts) >= 3:
                try:
                    modulo = int(parts[0])
                    period = parts[1]
                    action = parts[2]
                    description = parts[3] if len(parts) > 3 else ""
                    programs.append({
                        'modulo': modulo,
                        'period': period,
                        'action': action,
                        'description': description
                    })
                except (ValueError, IndexError):
                    # Skip malformed rows
                    continue
        elif in_table and not line.strip():
            # Empty line marks end of table
            break
    
    return programs


def check_counter():
    """Check if any actions should be triggered based on current counter"""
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
    
    # Parse the counter programs
    programs = parse_counter_register(content)
    
    if not programs:
        print("Warning: No counter programs found in table", file=sys.stderr)
        return
    
    # Check each program
    triggered_actions = []
    for program in programs:
        modulo = program['modulo']
        if current_counter % modulo == 0:
            triggered_actions.append(program)
    
    # Output results
    if triggered_actions:
        print(f"⏰ Counter: {current_counter} - Actions triggered:")
        for action in triggered_actions:
            print(f"  • [{action['action']}] {action['description']}")
            print(f"    Period: {action['period']}")
        
        # Return the actions as a comma-separated list (for hook to process)
        action_names = [a['action'] for a in triggered_actions]
        print(f"\nACTIONS: {','.join(action_names)}")
    else:
        print(f"✓ Counter: {current_counter} - No actions triggered")


if __name__ == "__main__":
    try:
        check_counter()
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
