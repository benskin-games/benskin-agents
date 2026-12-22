# Start an agent

To start an agent, you need Claude Code, a clone of this repository, and a clone of the
repository to work on.

1. Pick an issue labelled `agent:ready`, and the role that owns it in [the roles](../reference/roles.md).
2. Create a worktree for it, so agents never share files:

   ```sh
   git worktree add ../work-123 -b agent/123
   ```

3. In the worktree, run `just setup` to install the skills.
4. Start the agent with its role and the model of its tier in `models.toml`:

   ```sh
   claude --model claude-opus-5-6 --append-system-prompt "$(cat ../benskin-agents/roles/gameplay.md)"
   ```

5. Give it the issue number. It opens a pull request when `just check` passes.
6. Ask an agent from the other vendor to review the pull request.

To see what the agents cost, run `python scripts/cost_report.py ../benskin`.
