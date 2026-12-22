from __future__ import annotations

from airunsondata import PRODUCTS, __version__, installed


def main() -> None:
    print(f"AI Runs on Data toolset {__version__}  https://airunsondata.com\n")
    versions = installed()
    for name, about in PRODUCTS.items():
        print(f"  {name:<12} {versions[name] or 'not installed':<14} {about}")


if __name__ == "__main__":
    main()
