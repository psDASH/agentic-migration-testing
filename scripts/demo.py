"""Command-line demo for the migration-testing harness."""

from __future__ import annotations

import json

from .core import as_dict, run


def main() -> None:
    print(json.dumps(as_dict(run()), indent=2))


if __name__ == "__main__":
    main()
