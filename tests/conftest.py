import pytest


def pytest_addoption(parser):
    """Add custom options to pytest."""

    parser.addoption(
        "--live",
        action="store_true",
        default=False,
        help="Run tests that require a real MongoDB instance",
    )


def pytest_runtest_setup(item):
    """Skip live tests unless explicitly enabled."""

    if "live" in item.keywords and not item.config.getoption("--live"):
        pytest.skip("Skipping live MongoDB test (use --live to run)")
