from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Model configuration
MODEL_PATH = (
    BASE_DIR
    / "assets"
    / "models"
    / "pose_landmarker_lite.task"
)

# Camera configuration
CAMERA_INDEX = 0
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720

# Pose detection configuration
MIN_POSE_DETECTION_CONFIDENCE = 0.5
MIN_POSE_PRESENCE_CONFIDENCE = 0.5
MIN_TRACKING_CONFIDENCE = 0.5

# Display configuration
WINDOW_NAME = "AI Pull-Up Counter"