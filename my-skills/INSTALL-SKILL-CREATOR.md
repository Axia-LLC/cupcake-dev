# Skill Creator - Installation Note

## About This Skill

The `skill-creator` skill should be copied from Anthropic's official repository:

**Source:** https://github.com/anthropics/skills/tree/main/skills/skill-creator

## Installation

To complete Cupcake installation:

1. Clone or download Anthropic's skills repository
2. Copy the `skill-creator` folder to `my-skills/`:

```bash
# Option 1: Clone the entire repo and copy
git clone https://github.com/anthropics/skills.git temp-skills
cp -r temp-skills/skills/skill-creator my-skills/
rm -rf temp-skills

# Option 2: Use sparse checkout (more efficient)
git clone --filter=blob:none --sparse https://github.com/anthropics/skills.git temp-skills
cd temp-skills
git sparse-checkout set skills/skill-creator
cp -r skills/skill-creator ../my-skills/
cd ..
rm -rf temp-skills
```

## Why Not Included

We don't bundle skill-creator directly because:
- It's maintained by Anthropic (get latest version from source)
- Licensing (respect Anthropic's license terms)
- Size (keep Cupcake distribution lean)

## Verification

After copying, verify the skill is installed:

```bash
ls -la my-skills/skill-creator/
# Should see: SKILL.md, references/, scripts/, etc.
```

## Alternative

If you can't access the repository, you can create a minimal skill-creator yourself following the agentskills.io specification, or skip this skill entirely (it's optional).

Cupcake's core functionality (agent-memory) works independently of skill-creator.
