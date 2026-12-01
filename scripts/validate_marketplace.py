#!/usr/bin/env python3
"""Validate .claude-plugin/marketplace.json and its parity with README.md."""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+(?:-[A-Za-z0-9.-]+)?$")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+$")
URL_RE = re.compile(
    r"^https://[A-Za-z0-9.-]+/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:\.git)?$"
)
SHA40_RE = re.compile(r"^[0-9a-f]{40}$")
README_ROW_RE = re.compile(
    r"^\|\s*`([^`]+)`\s*\|[^|]+\|\s*\[[^\]]+\]\((https?://[^)\s]+)\)\s*\|"
)


def _is_nonempty_str(value: Any) -> bool:
    """Return True if value is a non-empty, non-whitespace string."""
    return isinstance(value, str) and bool(value.strip())


def normalize_repo_url(url: str) -> str:
    """Normalize a GitHub repository URL for manifest/README comparison."""
    cleaned = url.strip().rstrip("/")
    if cleaned.endswith(".git"):
        cleaned = cleaned[:-4]
    return cleaned


def parse_readme_plugins(readme_text: str) -> List[Tuple[str, str]]:
    """Extract (plugin_name, source_url) pairs from the README plugin table."""
    in_section = False
    entries: List[Tuple[str, str]] = []
    for raw_line in readme_text.splitlines():
        line = raw_line.strip()
        if line.startswith("## "):
            if in_section:
                break
            if "plugins" in line.lower():
                in_section = True
            continue
        if in_section and line == "---":
            break
        if in_section:
            match = README_ROW_RE.match(line)
            if match:
                entries.append((match.group(1).strip(), match.group(2).strip()))
    return entries


def validate_against_schema(
    manifest: Dict[str, Any], schema: Dict[str, Any]
) -> List[str]:
    """Validate manifest dict against a JSON Schema dict."""
    errors: List[str] = []
    try:
        import jsonschema  # type: ignore

        validator_cls = jsonschema.validators.validator_for(schema)
        validator_cls.check_schema(schema)
        validator = validator_cls(schema)
        for err in sorted(validator.iter_errors(manifest), key=lambda e: list(e.path)):
            path = ".".join(str(part) for part in err.path) or "<root>"
            errors.append("schema error at {}: {}".format(path, err.message))
        return errors
    except ImportError:
        # Fallback structural check when jsonschema is not installed.
        for key in schema.get("required", []):
            if key not in manifest:
                errors.append("schema error at <root>: missing required key '{}'".format(key))
        return errors


def _validate_owner(owner: Any, errors: List[str]) -> None:
    if not isinstance(owner, dict):
        errors.append("owner must be an object")
        return
    if not _is_nonempty_str(owner.get("name")):
        errors.append("owner.name must be a non-empty string")
    email = owner.get("email")
    if email is not None and (not isinstance(email, str) or not EMAIL_RE.match(email)):
        errors.append("owner.email must be a valid email-like address")
    if "email" not in owner:
        errors.append("owner.email is missing")


def _validate_plugins(
    plugins: Any, errors: List[str]
) -> Dict[str, str]:
    manifest_urls: Dict[str, str] = {}
    if not isinstance(plugins, list) or not plugins:
        errors.append("plugins must be a non-empty array")
        return manifest_urls

    seen_names = set()
    for idx, plugin in enumerate(plugins):
        raw_name = plugin.get("name", "?") if isinstance(plugin, dict) else "?"
        prefix = "plugins[{}] ({})".format(idx, raw_name)
        if not isinstance(plugin, dict):
            errors.append("{}: entry must be an object".format(prefix))
            continue

        name = plugin.get("name")
        if not _is_nonempty_str(name) or not SLUG_RE.match(name):
            errors.append("{}: name must match ^[a-z0-9][a-z0-9-]*$".format(prefix))
        elif name in seen_names:
            errors.append("{}: duplicate plugin name '{}'".format(prefix, name))
        else:
            seen_names.add(name)

        if not _is_nonempty_str(plugin.get("description")):
            errors.append("{}: missing or empty description".format(prefix))

        if "category" in plugin and not _is_nonempty_str(plugin["category"]):
            errors.append("{}: category must be a non-empty string".format(prefix))

        if "tags" in plugin:
            tags = plugin["tags"]
            if not isinstance(tags, list) or not all(_is_nonempty_str(t) for t in tags):
                errors.append("{}: tags must be a list of non-empty strings".format(prefix))

        src = plugin.get("source")
        if not isinstance(src, dict):
            errors.append("{}: source must be an object".format(prefix))
            continue

        src_kind = src.get("source")
        if not _is_nonempty_str(src_kind):
            errors.append("{}: source.source missing or empty".format(prefix))
            continue

        if src_kind == "url":
            url = src.get("url")
            if not isinstance(url, str) or not URL_RE.match(url):
                errors.append("{}: source.url must be a valid https:// repository URL".format(prefix))
            elif isinstance(name, str):
                manifest_urls[name] = normalize_repo_url(url)

            sha = src.get("sha")
            if not isinstance(sha, str) or not SHA40_RE.match(sha):
                errors.append("{}: source.sha must be a 40-character lowercase hex SHA".format(prefix))
        elif isinstance(name, str):
            manifest_urls[name] = ""

    return manifest_urls


def _validate_readme_parity(
    readme_path: Path, manifest_urls: Dict[str, str], errors: List[str]
) -> None:
    if not readme_path.is_file():
        errors.append("README file not found: {}".format(readme_path))
        return

    readme_text = readme_path.read_text(encoding="utf-8")
    rows = parse_readme_plugins(readme_text)
    if not rows:
        errors.append("{}: could not parse any plugin rows from README table".format(readme_path))
        return

    readme_urls: Dict[str, str] = {}
    for name, url in rows:
        if name in readme_urls:
            errors.append("{}: duplicate plugin '{}' in README table".format(readme_path, name))
        readme_urls[name] = normalize_repo_url(url)

    missing_in_readme = sorted(set(manifest_urls) - set(readme_urls))
    extra_in_readme = sorted(set(readme_urls) - set(manifest_urls))
    for name in missing_in_readme:
        errors.append("plugin '{}' present in marketplace.json but missing from README.md".format(name))
    for name in extra_in_readme:
        errors.append("plugin '{}' present in README.md but missing from marketplace.json".format(name))

    for name in sorted(set(manifest_urls) & set(readme_urls)):
        m_url = manifest_urls[name]
        r_url = readme_urls[name]
        if m_url and m_url != r_url:
            errors.append(
                "plugin '{}' URL mismatch: manifest has '{}' vs README '{}'".format(
                    name, m_url, r_url
                )
            )


def validate_marketplace(
    manifest_path: Path,
    readme_path: Optional[Path] = None,
    check_remote_schema: bool = False,
    schema_override: Optional[Dict[str, Any]] = None,
) -> List[str]:
    """Validate marketplace.json, optional JSON schema, and optional README parity."""
    errors: List[str] = []
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return ["failed to load {}: {}".format(manifest_path, exc)]

    if not isinstance(manifest, dict):
        return ["manifest root must be a JSON object"]

    for key in ("$schema", "name", "description", "version", "owner", "plugins"):
        if key not in manifest:
            errors.append("missing required key: {}".format(key))

    schema_url = manifest.get("$schema")
    if not isinstance(schema_url, str) or not schema_url.startswith("https://"):
        errors.append("$schema must be an https:// URL")

    if not _is_nonempty_str(manifest.get("name")) or not SLUG_RE.match(
        str(manifest.get("name", ""))
    ):
        errors.append("name must match ^[a-z0-9][a-z0-9-]*$")

    if not _is_nonempty_str(manifest.get("description")):
        errors.append("description must be a non-empty string")

    version = manifest.get("version")
    if not isinstance(version, str) or not SEMVER_RE.match(version):
        errors.append("version must be a valid semantic version string")

    _validate_owner(manifest.get("owner"), errors)
    manifest_urls = _validate_plugins(manifest.get("plugins"), errors)

    if readme_path is not None:
        _validate_readme_parity(readme_path, manifest_urls, errors)

    if schema_override is not None:
        errors.extend(validate_against_schema(manifest, schema_override))
    elif check_remote_schema and isinstance(schema_url, str) and schema_url.startswith("https://"):
        try:
            with urllib.request.urlopen(schema_url, timeout=15) as resp:
                remote_schema = json.loads(resp.read().decode("utf-8"))
            errors.extend(validate_against_schema(manifest, remote_schema))
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            errors.append("failed to fetch/parse remote schema {}: {}".format(schema_url, exc))

    return errors


def main(argv: Optional[List[str]] = None) -> int:
    """CLI entrypoint for validating the marketplace manifest."""
    parser = argparse.ArgumentParser(description="Validate Wolfgang Rush marketplace manifest.")
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path(".claude-plugin/marketplace.json"),
        help="Path to marketplace.json",
    )
    parser.add_argument(
        "--readme",
        type=Path,
        default=Path("README.md"),
        help="Path to README.md for parity check",
    )
    parser.add_argument(
        "--skip-readme",
        action="store_true",
        help="Skip README-to-manifest parity check",
    )
    parser.add_argument(
        "--check-remote-schema",
        action="store_true",
        help="Fetch and validate against the declared $schema URL",
    )
    args = parser.parse_args(argv)

    readme_path = None if args.skip_readme else args.readme
    errors = validate_marketplace(
        manifest_path=args.manifest,
        readme_path=readme_path,
        check_remote_schema=args.check_remote_schema,
    )
    if errors:
        for err in errors:
            print("ERROR: {}".format(err), file=sys.stderr)
        return 1

    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    print("marketplace.json valid: {} plugins".format(len(manifest["plugins"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
