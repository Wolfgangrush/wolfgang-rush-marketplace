"""Tests for marketplace validation and CI workflow hygiene."""

from __future__ import annotations

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import validate_marketplace  # noqa: E402


class ValidateMarketplaceTests(unittest.TestCase):
    """Verify manifest, schema, README parity, and workflow checks."""

    def setUp(self) -> None:
        self.manifest_path = REPO_ROOT / ".claude-plugin" / "marketplace.json"
        self.readme_path = REPO_ROOT / "README.md"
        self.base_manifest = json.loads(self.manifest_path.read_text(encoding="utf-8"))
        self.base_readme = self.readme_path.read_text(encoding="utf-8")

    def _run_with_temp_files(self, manifest_obj, readme_text=None, schema_override=None):
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp = Path(tmpdir)
            m_path = tmp / "marketplace.json"
            m_path.write_text(json.dumps(manifest_obj), encoding="utf-8")
            r_path = tmp / "README.md"
            r_path.write_text(
                self.base_readme if readme_text is None else readme_text,
                encoding="utf-8",
            )
            return validate_marketplace.validate_marketplace(
                manifest_path=m_path,
                readme_path=r_path,
                schema_override=schema_override,
            )

    def test_repo_manifest_and_readme_are_valid(self) -> None:
        errors = validate_marketplace.validate_marketplace(
            manifest_path=self.manifest_path,
            readme_path=self.readme_path,
        )
        self.assertEqual(errors, [])

    def test_rejects_missing_owner_fields(self) -> None:
        bad = copy.deepcopy(self.base_manifest)
        bad["owner"] = {"name": ""}
        errors = self._run_with_temp_files(bad)
        self.assertTrue(any("owner.name" in e for e in errors))
        self.assertTrue(any("owner.email" in e for e in errors))

    def test_rejects_duplicate_plugin_names(self) -> None:
        bad = copy.deepcopy(self.base_manifest)
        bad["plugins"][1]["name"] = bad["plugins"][0]["name"]
        errors = self._run_with_temp_files(bad)
        self.assertTrue(any("duplicate plugin name" in e for e in errors))

    def test_rejects_invalid_sha_and_url(self) -> None:
        bad = copy.deepcopy(self.base_manifest)
        bad["plugins"][0]["source"]["sha"] = "not-a-40-char-sha"
        bad["plugins"][0]["source"]["url"] = "http://insecure.example/repo"
        errors = self._run_with_temp_files(bad)
        self.assertTrue(any("source.sha" in e for e in errors))
        self.assertTrue(any("source.url" in e for e in errors))

    def test_rejects_readme_manifest_mismatch(self) -> None:
        bad_readme = self.base_readme.replace(
            "https://github.com/Wolfgangrush/supreme-court-drafting-litigation",
            "https://github.com/Wolfgangrush/wrong-repo-name",
        )
        errors = self._run_with_temp_files(self.base_manifest, readme_text=bad_readme)
        self.assertTrue(any("URL mismatch" in e for e in errors))

    def test_schema_validation_catches_missing_required_key(self) -> None:
        bad = copy.deepcopy(self.base_manifest)
        del bad["$schema"]
        schema = {
            "type": "object",
            "required": ["$schema", "name", "version", "owner", "plugins"],
        }
        errors = self._run_with_temp_files(bad, schema_override=schema)
        self.assertTrue(any("$schema" in e for e in errors))

    def test_workflow_avoids_inline_python_and_runs_validator(self) -> None:
        workflow_path = REPO_ROOT / ".github" / "workflows" / "validate.yml"
        workflow_text = workflow_path.read_text(encoding="utf-8")
        self.assertNotIn("python3 -c", workflow_text)
        self.assertIn("scripts/validate_marketplace.py", workflow_text)
        self.assertIn("unittest discover", workflow_text)


if __name__ == "__main__":
    unittest.main()
