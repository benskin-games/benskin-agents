import sys
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from cost_report import totals


class CostReport(unittest.TestCase):
    def test_adds_the_cost_of_each_agent(self):
        self.assertEqual(totals(["story\t1.50", "story\t0.25"]), ({"story": (2, 1.75)}, 0))

    def test_counts_commits_by_people_apart(self):
        self.assertEqual(totals(["\t"]), ({}, 1))


class Roles(unittest.TestCase):
    def test_every_role_is_listed_with_a_known_tier(self):
        tiers = tomllib.loads((ROOT / "models.toml").read_text())["tiers"]
        table = (ROOT / "docs/reference/roles.md").read_text()
        for role in (ROOT / "roles").glob("*.md"):
            row = next((line for line in table.splitlines() if f"roles/{role.name})" in line), None)
            self.assertIsNotNone(row, f"{role.name} is not listed")
            self.assertIn(row.split("|")[3].strip(), tiers)

    def test_blender_work_stays_on_a_frontier_model(self):
        table = (ROOT / "docs/reference/roles.md").read_text()
        row = next(line for line in table.splitlines() if "roles/mesh.md" in line)
        self.assertIn("frontier", row)


if __name__ == "__main__":
    unittest.main()
