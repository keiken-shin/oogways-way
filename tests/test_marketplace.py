from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


class MarketplaceTests(unittest.TestCase):
    def run_script(self, *args: str, expected: int = 0) -> subprocess.CompletedProcess[str]:
        completed = subprocess.run(
            [PYTHON, *args],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(completed.returncode, expected, completed.stdout + completed.stderr)
        return completed

    def test_dual_marketplace_validator(self) -> None:
        completed = self.run_script("scripts/validate_marketplace.py")
        self.assertIn("catalogs are aligned", completed.stdout)

    def test_project_installer_for_both_harnesses(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            self.run_script(
                "scripts/install.py",
                "--harness",
                "both",
                "--scope",
                "project",
                "--project-root",
                str(project),
            )
            for parent in (project / ".agents" / "skills", project / ".claude" / "skills"):
                skill = parent / "build-market-ready-docs"
                self.assertTrue((skill / "SKILL.md").is_file())
                self.assertTrue((skill / "scripts" / "audit_docs.py").is_file())

    def test_installer_dry_run_does_not_write(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            self.run_script(
                "scripts/install.py",
                "--harness",
                "both",
                "--scope",
                "project",
                "--project-root",
                str(project),
                "--dry-run",
            )
            self.assertFalse((project / ".agents").exists())
            self.assertFalse((project / ".claude").exists())

    def test_researching_with_sources_installer(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            self.run_script(
                "scripts/install.py",
                "--harness",
                "both",
                "--scope",
                "project",
                "--project-root",
                str(project),
                "--plugin",
                "researching-with-sources",
            )
            for parent in (project / ".agents" / "skills", project / ".claude" / "skills"):
                skill = parent / "researching-with-sources"
                self.assertTrue((skill / "SKILL.md").is_file())
                self.assertTrue((skill / "agents" / "openai.yaml").is_file())

    def test_installer_preflights_all_destinations(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            self.run_script(
                "scripts/install.py",
                "--harness",
                "codex",
                "--scope",
                "project",
                "--project-root",
                str(project),
            )
            self.run_script(
                "scripts/install.py",
                "--harness",
                "both",
                "--scope",
                "project",
                "--project-root",
                str(project),
                expected=2,
            )
            self.assertFalse((project / ".claude").exists())

    def test_skill_helpers(self) -> None:
        skill_scripts = ROOT / "plugins" / "build-market-ready-docs" / "skills" / "build-market-ready-docs" / "scripts"
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            docs = project / "docs"
            docs.mkdir()
            (docs / "index.md").write_text("# Home\n\n[Missing](missing.md)\n", encoding="utf-8")
            audit = self.run_script(
                str(skill_scripts / "audit_docs.py"),
                "--root",
                str(project),
                "--docs",
                "docs",
                "--json",
                "--fail-on-broken",
                expected=1,
            )
            report = json.loads(audit.stdout)
            self.assertEqual(report["summary"]["broken_local_references"], 1)

            brief = project / "brief.md"
            self.run_script(
                str(skill_scripts / "init_research_brief.py"),
                "--project",
                "Example Product",
                "--mode",
                "greenfield",
                "--output",
                str(brief),
            )
            self.assertIn("Example Product", brief.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
