"""The AI Runs on Data toolset. Installing this package installs every project."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

__version__ = "0.4.0"

PRODUCTS = {
    "dataregent": "Governed, read-only data access for AI agents, over MCP.",
    "flowregent": "The AI workflow engine that learns from every run (Python 3.12+).",
    "teamregent": "The workspace for your Claude Code agents (Python 3.12+).",
    "reportregent": "Automated warehouse reporting with CI/CD built in (Python 3.12+).",
    "testregent": "The testing suite that proves its own tests (Python 3.12+).",
}


def installed() -> dict[str, str | None]:
    """Return each project with its installed version, or None if missing."""
    out: dict[str, str | None] = {}
    for name in PRODUCTS:
        try:
            out[name] = version(name)
        except PackageNotFoundError:
            out[name] = None
    return out
