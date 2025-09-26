from pathlib import Path

import torch
from loguru import logger
from pydantic_settings import BaseSettings
from super_gradients.common.object_names import Models

# Get the absolute path to the project root
PROJECT_ROOT_DIR = Path(__file__).resolve().parent.parent
logger.info(f"Project root directory: {PROJECT_ROOT_DIR}")


class Settings(BaseSettings):
    DATA_DIR: Path = PROJECT_ROOT_DIR / "data"
    OUTPUT_DIR: Path = PROJECT_ROOT_DIR / "notebooks" / "outputs"

    # --- Device using to train and predict ---
    DEVICE: str = "cuda" if torch.cuda.is_available() else "cpu"

    # --- Yolo settings ---
    YOLO_MODEL_NAME: str = Models.YOLO_NAS_S
    YOLO_PRETRAINED_WEIGHTS_FROM: str = "coco"
    CONFIDENCE_THRESHOLD: float = 0.8

    # --- Dataset settings ---
    TRAINING_DATA_DIR: Path = DATA_DIR / "vehicle_dataset"

    # --- Training hyperparameters ---
    BATCH_SIZE: int = 4
    NUM_WORKERS: int = 8
