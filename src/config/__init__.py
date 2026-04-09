# Package initializer: supports "from src.config import ...".
from .data_paths import (
    ANNOTATIONS_DIR,
    AUDIO_DIR,
    DATA_DIR,
    DEAM_LABELS_PATH,
    EMOTION_PREDICTIONS_PATH,
    FEATURES_CSV_DIR,
    MODELING_DATASET_PATH,
    MODELS_DIR,
    PIPELINE_CHECKPOINT_DIR,
    PIPELINE_RUN_PATH,
    PROCESSED_DIR,
    PROJECT_ROOT,
    SONG_FEATURES_PATH,
    get_latest_models_dir,
)

__all__ = [
    "ANNOTATIONS_DIR",
    "AUDIO_DIR",
    "DATA_DIR",
    "DEAM_LABELS_PATH",
    "EMOTION_PREDICTIONS_PATH",
    "FEATURES_CSV_DIR",
    "MODELING_DATASET_PATH",
    "MODELS_DIR",
    "PIPELINE_CHECKPOINT_DIR",
    "PIPELINE_RUN_PATH",
    "PROCESSED_DIR",
    "PROJECT_ROOT",
    "SONG_FEATURES_PATH",
    "get_latest_models_dir",
]
