# Run `mise install` once, then `just setup`.

skills := "https://github.com/benskin-games/skills/archive/2969183629f95ffa185bed3bb2eb4a5f4cfd3c6b.tar.gz"

default:
    @just --list

# Install the agent skills
setup:
    npx --yes "{{ skills }}"

# Everything CI checks
check: test guard docs

# Roles, tiers and the cost report
test:
    python -m unittest discover -s tests

# No generated file in git
guard:
    node .agents/skills/benskin-no-generated-files/scripts/check-vcs.mjs

# Plain language and the size of AGENTS.md
docs:
    node .agents/skills/aa-context-budget/scripts/context-budget.mjs --strict
    node .agents/skills/aa-plain-language/scripts/prose-check.mjs --strict README.md AGENTS.md docs/*/*.md roles/*.md
