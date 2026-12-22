"""Prints what agents cost in a repository, from the trailers of its commits.

Usage: python scripts/cost_report.py <repository> [<git revision range>]
"""

import subprocess
import sys
from collections import defaultdict

FORMAT = "%(trailers:key=Agent,valueonly,separator=%x2C)%x09%(trailers:key=Cost-USD,valueonly,separator=%x2C)"


def totals(lines: list[str]) -> tuple[dict[str, tuple[int, float]], int]:
    """Returns commits and cost per agent, and the number of commits without trailers."""
    agents: dict[str, tuple[int, float]] = defaultdict(lambda: (0, 0.0))
    by_people = 0
    for line in lines:
        agent, _, cost = line.partition("\t")
        if not agent:
            by_people += 1
            continue
        commits, spent = agents[agent]
        agents[agent] = (commits + 1, spent + float(cost or 0))
    return dict(agents), by_people


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__, file=sys.stderr)
        return 2
    command = ["git", "-C", sys.argv[1], "log", "--no-merges", f"--format={FORMAT}", *sys.argv[2:3]]
    log = subprocess.run(command, check=True, capture_output=True, text=True).stdout
    agents, by_people = totals(log.splitlines())
    print("| Agent | Commits | Cost (USD) |\n|---|---:|---:|")
    for agent, (commits, cost) in sorted(agents.items()):
        print(f"| {agent} | {commits} | {cost:.2f} |")
    print(f"| people | {by_people} | |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
