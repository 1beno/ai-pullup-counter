import math
from typing import Optional, Sequence


class PullUpCounter:
    LEFT_LANDMARKS = (11, 13, 15)
    RIGHT_LANDMARKS = (12, 14, 16)

    def __init__(
        self,
        top_angle: float = 90.0,
        bottom_angle: float = 150.0,
        min_visibility: float = 0.5,
    ):
        if not 0 < top_angle < bottom_angle < 180:
            raise ValueError("Angle thresholds must satisfy 0 < top < bottom < 180.")

        self.top_angle = top_angle
        self.bottom_angle = bottom_angle
        self.min_visibility = min_visibility
        self.count = 0
        self.reached_bottom = False
        self.reached_top = False
        self.phase = "TURUNKAN SAMPAI LENGAN LURUS"

    def reset(self) -> None:
        self.count = 0
        self.reached_bottom = False
        self.reached_top = False
        self.phase = "TURUNKAN SAMPAI LENGAN LURUS"

    def update(self, landmarks: Sequence[object]) -> Optional[float]:
        angles = [
            self._elbow_angle(landmarks, indices)
            for indices in (self.LEFT_LANDMARKS, self.RIGHT_LANDMARKS)
        ]
        valid_angles = [angle for angle in angles if angle is not None]

        if not valid_angles:
            return None

        angle = sum(valid_angles) / len(valid_angles)

        if angle >= self.bottom_angle:
            if self.reached_top:
                self.count += 1
                self.reached_top = False
                self.phase = "REPETISI SELESAI - TARIK LAGI"
            else:
                self.phase = "SIAP - TARIK KE ATAS"
            self.reached_bottom = True
        elif angle <= self.top_angle and self.reached_bottom:
            self.reached_top = True
            self.phase = "TURUNKAN PERLAHAN"

        return angle

    def _elbow_angle(
        self,
        landmarks: Sequence[object],
        indices: tuple[int, int, int],
    ) -> Optional[float]:
        if len(landmarks) <= max(indices):
            return None

        shoulder, elbow, wrist = (landmarks[index] for index in indices)
        points = (shoulder, elbow, wrist)

        if any(
            min(
                getattr(point, "visibility", 1.0),
                getattr(point, "presence", 1.0),
            )
            < self.min_visibility
            for point in points
        ):
            return None

        first = (shoulder.x - elbow.x, shoulder.y - elbow.y)
        second = (wrist.x - elbow.x, wrist.y - elbow.y)
        first_length = math.hypot(*first)
        second_length = math.hypot(*second)

        if first_length == 0 or second_length == 0:
            return None

        cosine = (
            first[0] * second[0] + first[1] * second[1]
        ) / (first_length * second_length)
        return math.degrees(math.acos(max(-1.0, min(1.0, cosine))))
