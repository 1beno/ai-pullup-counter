import cv2

from src.config import (
    CAMERA_INDEX,
    FRAME_WIDTH,
    FRAME_HEIGHT
)


class Camera:

    def __init__(
        self,
        camera_index=CAMERA_INDEX,
        frame_width=FRAME_WIDTH,
        frame_height=FRAME_HEIGHT,
    ):
        self.cap = None
        self.camera_index = camera_index
        self.frame_width = frame_width
        self.frame_height = frame_height

    def start(self):

        self.cap = cv2.VideoCapture(self.camera_index)

        if not self.cap.isOpened():
            self.release()
            raise RuntimeError(
                f"Cannot access camera {self.camera_index}. "
                "Check the camera connection, permissions, and --camera option."
            )

        self.cap.set(
            cv2.CAP_PROP_FRAME_WIDTH,
            self.frame_width
        )

        self.cap.set(
            cv2.CAP_PROP_FRAME_HEIGHT,
            self.frame_height
        )

        return self

    def read(self):

        if self.cap is None:
            return False, None

        return self.cap.read()

    def release(self):

        if self.cap is not None:
            self.cap.release()
            self.cap = None