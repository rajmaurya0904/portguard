"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import portguard


def test_version_is_set() -> None:
    assert portguard.__version__
