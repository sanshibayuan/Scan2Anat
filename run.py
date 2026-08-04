"""Minimal command-line entry point for Scan2Anat."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from scan2anat.pipeline import Scan2AnatPipeline


def main() -> None:
    parser = argparse.ArgumentParser(description="Scan2Anat pipeline")
    parser.add_argument("--config", default="config.json")
    parser.add_argument("--input", help="input body scan (.ply or .obj)")
    parser.add_argument("--output", default="outputs")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    config_path = Path(args.config)
    with config_path.open("r", encoding="utf-8") as handle:
        config = json.load(handle)

    pipeline = Scan2AnatPipeline(config)
    if args.dry_run:
        pipeline.describe()
        return

    if not args.input:
        parser.error("--input is required unless --dry-run is used")
    pipeline.run(Path(args.input), Path(args.output))


if __name__ == "__main__":
    main()

