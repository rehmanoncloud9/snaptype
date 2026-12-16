"""Release hygiene: every place that states the version must agree."""
import re
from pathlib import Path

from snapcore import VERSION

ROOT = Path(__file__).resolve().parent.parent


def test_pyproject_version_matches():
    text = (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    assert re.search(rf'^version = "{re.escape(VERSION)}"$', text, re.M)


def test_installer_version_matches():
    text = (ROOT / "installer" / "snaptype.iss").read_text(encoding="utf-8")
    assert f'#define AppVersion "{VERSION}"' in text


def test_changelog_has_current_version():
    text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    assert f"## v{VERSION}" in text
