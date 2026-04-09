# music_inference_time_phased

Time-phased music inference work. This repo starts from the **data load and ETL** layer built in `music_intelligence_pipeline` (DEAM CSVs, audio-derived tempo/key, DEAM labels, and the joined modeling table).

## Layout

- `data/deam_csvs/features/` — per-song DEAM feature CSVs (`;`-separated)
- `data/deam_csvs/annotations/` — DEAM arousal/valence annotations (see `deam_labels_loader.py` for supported layouts)
- `data/audio/` — audio files (e.g. `.mp3`); `song_id` = filename stem, aligned with DEAM CSV stems
- `data/processed/` — outputs: `song_features.csv`, `deam_labels.csv`, `modeling_dataset.csv` (git-ignored)

Paths are centralized in `src/config/data_paths.py`.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## ETL

Run the full load + enrich + labels + join + validation sequence:

```bash
python3 scripts/run_etl.py
```

Individual steps (from repo root):

```bash
python3 scripts/run_enrich_pipeline.py
python3 scripts/run_phase2_labels_and_join.py
python3 scripts/validate_song_features.py
```

Phase-1-only feature aggregation (minimal or rich DEAM schema) is available via `src.pipeline.deam_feature_loader.run_feature_pipeline`; the enrich script uses the rich 10-feature path plus audio.

## Source

Pipeline modules were imported from `music_intelligence_pipeline` under `/Volumes/Dockcase/music_int_pipeline/music_intelligence_pipeline`.
