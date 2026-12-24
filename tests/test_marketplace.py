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

    def test_design_skill_installers(self) -> None:
        expected = {
            "designing-story-logos": "scripts/logo_sheet.py",
            "animating-brush-logos": "assets/brush-stage.html",
            "directing-first-starts": "SKILL.md",
        }
        for plugin, file in expected.items():
            with self.subTest(plugin=plugin), tempfile.TemporaryDirectory() as temporary:
                self.run_script(
                    "scripts/install.py",
                    "--harness",
                    "both",
                    "--scope",
                    "project",
                    "--project-root",
                    temporary,
                    "--plugin",
                    plugin,
                )
                for harness in (".agents", ".claude"):
                    self.assertTrue((Path(temporary) / harness / "skills" / plugin / file).is_file())

    def test_logo_sheet(self) -> None:
        script = str(ROOT / "plugins/designing-story-logos/skills/designing-story-logos/scripts/logo_sheet.py")
        svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none">{}</svg>'
        line = '<path d="M4 16H28" stroke="currentColor" stroke-width="{}"/>'
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            for name, body in (
                ("good", line.format(3)),
                ("thin", line.format("0.3")),
                ("busy", line.format(3) * 6 + "<text>a</text>"),
                ("round", '<title>A &lt;b&gt;</title><path d="M4 4H28V28Z" fill="#000" stroke="#000" stroke-width=".3"/>'),
                ("round-small", line.format("0.2")),
            ):
                (folder / f"{name}.svg").write_text(svg.format(body), encoding="utf-8")
            (folder / "broken.svg").write_text("not an svg", encoding="utf-8")
            sheet = str(folder / "sheet.html")

            good = self.run_script(script, str(folder / "good.svg"), "--out", sheet)
            self.assertNotIn("good.svg:", good.stdout)
            self.assertEqual(Path(sheet).read_text(encoding="utf-8").count("<img"), 21)
            bad = self.run_script(script, str(folder / "thin.svg"), str(folder / "busy.svg"), "--out", sheet)
            self.assertIn("thinnest line", bad.stdout)
            self.assertIn("7 shapes", bad.stdout)
            self.assertIn("text needs a font", bad.stdout)
            pair = self.run_script(script, str(folder / "round.svg"), "--out", sheet)
            self.assertNotIn("round.svg:", pair.stdout)
            self.assertIn("round-small.svg: the thinnest line", pair.stdout)
            self.assertIn("A &lt;b&gt;", Path(sheet).read_text(encoding="utf-8"))
            self.run_script(script, str(folder / "broken.svg"), "--out", sheet, expected=1)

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
