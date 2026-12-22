"""The AI Runs on Data toolset. Installing this package installs every product."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version

__version__ = "0.1.0"

PRODUCTS = {
    "dataregent": "Governed, read-only data access for AI agents, over MCP.",
}


def installed() -> dict[str, str | None]:
    """Return each product with its installed version, or None if missing."""
    out: dict[str, str | None] = {}
    for name in PRODUCTS:
        try:
            out[name] = version(name)
        except PackageNotFoundError:
            out[name] = None
    return out
