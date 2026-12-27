import math
import unittest
from types import SimpleNamespace

from src.repetition_counter import PullUpCounter


def make_landmarks(angle_degrees, visibility=1.0):
    landmarks = [
        SimpleNamespace(x=0.0, y=0.0, visibility=visibility, presence=visibility)
        for _ in range(33)
    ]

    radians = math.radians(angle_degrees)
    for shoulder_index, elbow_index, wrist_index in (
        (11, 13, 15),
        (12, 14, 16),
    ):
        landmarks[shoulder_index] = SimpleNamespace(
            x=0.0, y=0.0, visibility=visibility, presence=visibility
        )
        landmarks[elbow_index] = SimpleNamespace(
            x=1.0, y=0.0, visibility=visibility, presence=visibility
        )
        landmarks[wrist_index] = SimpleNamespace(
            x=1.0 - math.cos(radians),
            y=math.sin(radians),
            visibility=visibility,
            presence=visibility,
        )
    return landmarks


class PullUpCounterTests(unittest.TestCase):
    def test_counts_only_after_full_bottom_top_bottom_cycle(self):
        counter = PullUpCounter()

        counter.update(make_landmarks(170))
        counter.update(make_landmarks(70))
        self.assertEqual(counter.count, 0)

        counter.update(make_landmarks(110))
        self.assertEqual(counter.count, 0)

        counter.update(make_landmarks(170))
        self.assertEqual(counter.count, 1)

    def test_requires_starting_at_bottom(self):
        counter = PullUpCounter()

        counter.update(make_landmarks(70))
        counter.update(make_landmarks(170))
        self.assertEqual(counter.count, 0)

        counter.update(make_landmarks(70))
        counter.update(make_landmarks(170))
        self.assertEqual(counter.count, 1)

    def test_ignores_landmarks_below_visibility_threshold(self):
        counter = PullUpCounter()
        self.assertIsNone(counter.update(make_landmarks(170, visibility=0.2)))
        self.assertEqual(counter.count, 0)

    def test_reset_clears_count_and_motion_state(self):
        counter = PullUpCounter()
        counter.update(make_landmarks(170))
        counter.update(make_landmarks(70))
        counter.reset()

        counter.update(make_landmarks(170))
        self.assertEqual(counter.count, 0)

    def test_rejects_invalid_angle_thresholds(self):
        with self.assertRaises(ValueError):
            PullUpCounter(top_angle=150, bottom_angle=90)


if __name__ == "__main__":
    unittest.main()
