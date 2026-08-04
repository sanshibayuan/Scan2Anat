"""Stage 2: topology-preserving non-rigid refinement."""

from __future__ import annotations

from pathlib import Path
from typing import Any


def non_rigid_refinement(coarse_mesh: Any, raw_scan_path: Path, config: dict[str, Any]) -> Any:
    """Deform the coarse SMPL-H source mesh toward the raw-scan target."""
    raise NotImplementedError("Non-rigid-refinement implementation will be released upon acceptance.")
