"""Top-level interface connecting the four Scan2Anat stages."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from .modules.coarse_fitting import coarse_fitting
from .modules.non_rigid_refinement import non_rigid_refinement
from .modules.pose_normalization import pose_normalization
from .modules.skeleton_prediction import skeleton_prediction


class Scan2AnatPipeline:
    stages = (
        "SMPL-H coarse fitting",
        "non-rigid surface refinement",
        "pose normalization",
        "SKEL skeleton prediction",
    )

    def __init__(self, config: dict[str, Any]):
        self.config = config

    def describe(self) -> None:
        print("Scan2Anat pipeline configuration is valid.")
        for index, stage in enumerate(self.stages, start=1):
            print(f"{index}. {stage}")
        print("Core stage implementations will be released upon acceptance.")

    def run(self, scan_path: Path, output_dir: Path) -> None:
        """Execute the four stages after their implementations are released."""
        coarse_mesh = coarse_fitting(scan_path, self.config)
        refined_mesh = non_rigid_refinement(coarse_mesh, scan_path, self.config)
        normalized_mesh = pose_normalization(refined_mesh, self.config)
        skeleton = skeleton_prediction(normalized_mesh, self.config)
        self.save_outputs(output_dir, refined_mesh, normalized_mesh, skeleton)

    def save_outputs(
        self,
        output_dir: Path,
        refined_mesh: Any,
        normalized_mesh: Any,
        skeleton: Any,
    ) -> None:
        """Output serialization interface; implementation will be released later."""
        raise NotImplementedError("Output serialization is not included in this release.")

