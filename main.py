import argparse
import cv2
import time

from src.camera import Camera
from src.pose_detector import PoseDetector
from src.repetition_counter import PullUpCounter
from src.visualizer import draw_info, draw_pose
from src.config import WINDOW_NAME


def parse_args():
    parser = argparse.ArgumentParser(
        description="Hitung repetisi pull-up menggunakan OpenCV dan MediaPipe."
    )
    parser.add_argument(
        "--camera",
        type=int,
        default=0,
        help="Indeks kamera yang digunakan (default: 0).",
    )
    parser.add_argument(
        "--width",
        type=int,
        default=1280,
        help="Lebar frame kamera (default: 1280).",
    )
    parser.add_argument(
        "--height",
        type=int,
        default=720,
        help="Tinggi frame kamera (default: 720).",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    camera = Camera(args.camera, args.width, args.height)
    detector = None
    counter = PullUpCounter()

    try:
        detector = PoseDetector()
        camera.start()
        print("AI Pull-Up Counter berjalan. Tekan Q untuk keluar, R untuk reset.")

        start_time = time.perf_counter()
        previous_time = start_time
        fps = 0.0

        while True:
            success, frame = camera.read()

            if not success:
                raise RuntimeError("Gagal membaca frame dari kamera.")

            frame = cv2.flip(frame, 1)
            timestamp_ms = int((time.perf_counter() - start_time) * 1000)
            result = detector.detect(frame, timestamp_ms)
            pose_detected = bool(result.pose_landmarks)
            elbow_angle = None

            if pose_detected:
                landmarks = result.pose_landmarks[0]
                elbow_angle = counter.update(landmarks)
                frame = draw_pose(frame, landmarks)

            current_time = time.perf_counter()
            frame_duration = current_time - previous_time
            if frame_duration > 0:
                fps = 1.0 / frame_duration
            previous_time = current_time

            frame = draw_info(
                frame,
                fps,
                pose_detected,
                counter.count,
                counter.phase,
                elbow_angle,
            )
            cv2.imshow(WINDOW_NAME, frame)
            key = cv2.waitKey(1) & 0xFF
            if key == ord("q"):
                break
            if key == ord("r"):
                counter.reset()

    finally:
        camera.release()
        if detector is not None:
            detector.close()
        cv2.destroyAllWindows()
        print(f"Aplikasi ditutup. Total repetisi: {counter.count}")


if __name__ == "__main__":
    main()