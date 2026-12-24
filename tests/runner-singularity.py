import pytest
from packaging.version import Version
from nextstrain.cli.errors import UserError
from nextstrain.cli.runner import singularity


def pytest_require_singularity_raises_when_runtime_missing(monkeypatch):
    monkeypatch.setattr(singularity, "singularity_version", lambda: None)

    with pytest.raises(UserError, match="Singularity"):
        singularity.require_singularity()


def pytest_require_singularity_passes_when_runtime_present(monkeypatch):
    monkeypatch.setattr(singularity, "singularity_version", lambda: Version("3.11.0"))

    # Should not raise.
    singularity.require_singularity()
