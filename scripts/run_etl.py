#!/usr/bin/env python3
"""
Run data load + ETL end-to-end: enrich → DEAM labels → join → validate.

Order:
  1. song_features.csv — DEAM feature CSVs + audio (tempo, key)
  2. deam_labels.csv — DEAM annotations (arousal, valence)
  3. modeling_dataset.csv — inner join of features and labels
  4. Validation (schema and coverage checks)

Run from project root: python3 scripts/run_etl.py
Requires data under data/deam_csvs/, data/audio/ per src/config/data_paths.py.
"""

import sys

import _bootstrap  # noqa: E402, F401 (side effect: sys.path)

from src.pipeline.build_modeling_dataset import run_build_modeling_dataset
from src.pipeline.deam_labels_loader import run_deam_labels_pipeline
from src.pipeline.enrich_song_features import run_enrich_pipeline
from src.pipeline.validate_song_features import main as validate_main


def main() -> int:
    print(
        "=== 1. Enrich: DEAM + audio → song_features.csv ===",
        flush=True,
        file=sys.stderr,
    )
    df = run_enrich_pipeline()
    print(f"  Wrote {len(df)} rows.\n", flush=True, file=sys.stderr)

    print(
        "=== 2. DEAM labels → deam_labels.csv ===",
        flush=True,
        file=sys.stderr,
    )
    run_deam_labels_pipeline()
    print("  Done.\n", flush=True, file=sys.stderr)

    print(
        "=== 3. Join → modeling_dataset.csv ===",
        flush=True,
        file=sys.stderr,
    )
    run_build_modeling_dataset()
    print("  Done.\n", flush=True, file=sys.stderr)

    print("=== 4. Validate ===", flush=True, file=sys.stderr)
    return validate_main()


if __name__ == "__main__":
    sys.exit(main())
