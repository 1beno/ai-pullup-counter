import cv2

# MediaPipe landmark connections
CONNECTIONS = [
    (11, 12),

    (11, 13),
    (13, 15),

    (12, 14),
    (14, 16),

    (11, 23),
    (12, 24),

    (23, 24),

    (23, 25),
    (25, 27),

    (24, 26),
    (26, 28),

    (27, 29),
    (29, 31),

    (28, 30),
    (30, 32)
]


def draw_pose(frame, landmarks):

    height, width, _ = frame.shape

    points = []

    for landmark in landmarks:

        x = int(landmark.x * width)
        y = int(landmark.y * height)

        points.append((x, y))

    # Draw connections
    for start, end in CONNECTIONS:

        if start >= len(points) or end >= len(points):
            continue

        p1 = landmarks[start]
        p2 = landmarks[end]

        if p1.visibility < 0.5 or p2.visibility < 0.5:
            continue

        cv2.line(
            frame,
            points[start],
            points[end],
            (0, 255, 0),
            2
        )

    # Draw landmarks
    for index, point in enumerate(points):

        landmark = landmarks[index]

        if landmark.visibility < 0.5:
            continue

        cv2.circle(
            frame,
            point,
            5,
            (0, 0, 255),
            -1
        )

    return frame


def draw_info(frame, fps, pose_detected, count=0, phase="", angle=None):

    cv2.putText(
        frame,
        f"REPETISI: {count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.0,
        (0, 255, 255),
        3
    )

    status = "POSE TERDETEKSI" if pose_detected else "POSE TIDAK TERDETEKSI"
    color = (0, 220, 0) if pose_detected else (0, 0, 255)

    cv2.putText(
        frame,
        status,
        (20, 78),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.65,
        color,
        2,
    )

    cv2.putText(
        frame,
        phase if pose_detected else "Posisikan seluruh tubuh di dalam kamera",
        (20, 112),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.58,
        (255, 255, 255),
        2,
    )

    angle_text = f"SUDUT SIKU: {angle:.0f} deg" if angle is not None else "SUDUT SIKU: --"
    cv2.putText(
        frame,
        f"{angle_text}   FPS: {fps:.1f}",
        (20, 145),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (220, 220, 220),
        1,
    )

    cv2.putText(
        frame,
        "Q: keluar   R: reset",
        (20, frame.shape[0] - 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.55,
        (255, 255, 255),
        1,
    )

    return frame