# Scan2Anat

Official repository for **Scan2Anat: Anatomically Guided Surface-to-Skeleton Reconstruction of 3D Human Body Scans**.

Scan2Anat contains four main stages:

1. SMPL-H-based coarse fitting
2. Non-rigid surface refinement
3. Pose normalization
4. SKEL-based skeleton prediction

This pre-acceptance repository provides the environment requirements, example configuration, pipeline entry point, and interfaces for the four stages. The core implementations will be released upon acceptance of the manuscript.

## Structure

```text
Scan2Anat-main/
├── README.md
├── requirements.txt
├── config.json
├── run.py
└── scan2anat/
    ├── pipeline.py
    └── modules/
        ├── coarse_fitting.py
        ├── non_rigid_refinement.py
        ├── pose_normalization.py
        └── skeleton_prediction.py
```

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

SMPL-H and SKEL assets must be obtained separately under their respective licenses. Set their local paths in `config.json`.

## Check the pipeline interface

```bash
python run.py --config config.json --dry-run
```

The dry run validates the configuration and lists the four processing stages without executing the unreleased algorithms.

After the core implementation is released, the intended command will be:

```bash
python run.py --config config.json --input path/to/scan.ply --output outputs/subject01
```
