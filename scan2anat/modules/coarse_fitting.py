"""Stage 1: SMPL-H-based coarse fitting."""

from __future__ import annotations

from pathlib import Path
from typing import Any


def coarse_fitting(scan_path: Path, config: dict[str, Any]) -> Any:
    """Estimate SMPL-H pose and shape and return the coarse source mesh."""
    raise NotImplementedError("Coarse-fitting implementation will be released upon acceptance.")
