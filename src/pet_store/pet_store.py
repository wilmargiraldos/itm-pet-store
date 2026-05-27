"""Application entry-point scaffold for the pet store app."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Sequence


@dataclass
class PetStoreApp:
    """Container for the future pet store application behavior."""

    argv: Sequence[str] = field(default_factory=tuple)

    def run(self) -> int:
        """Execute the application and return a process exit code."""

        return 0


def main(argv: Sequence[str] | None = None) -> int:
    """Run the application from a console script or direct execution."""

    app = PetStoreApp(argv=tuple(argv or ()))
    return app.run()


if __name__ == "__main__":
    raise SystemExit(main())