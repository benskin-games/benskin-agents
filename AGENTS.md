# Agent guide: Benskin agents

`CLAUDE.md` is a symlink to this file. Edit `AGENTS.md` only.

This repository defines the agents that build Benskin: one file per role in `roles/`, and
the model tiers in `models.toml`. Procedures belong in the `skills` repository, not here.

## How we work

This repository follows AA-SSDLC. Run `just setup` to install the skills, then load
`aa-ssdlc` before any change.

Rules of this repository that override the skills:

1. No generated file enters git: no lock file, report or installed skill, even where
   `aa-ssdlc` says to commit it.
2. A role stays under 200 words. An agent reads it on every turn.
3. A new role updates `docs/reference/roles.md` in the same pull request.
4. Work in Blender stays on the frontier tier.

## Checks

`just check` runs what CI runs.
