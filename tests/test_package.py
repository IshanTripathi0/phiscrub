import tomllib
from pathlib import Path

import phiscrub


def test_version_matches_pyproject():
    pyproject = Path(__file__).parents[1] / "pyproject.toml"
    expected = tomllib.loads(pyproject.read_text())["project"]["version"]
    assert phiscrub.__version__ == expected
