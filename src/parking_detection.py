import cv2
import numpy as np
import pickle
import os

# Project paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

VIDEO_PATH = os.path.join(BASE_DIR, "videos", "input", "parking.mp4")
POSITION_PATH = os.path.join(BASE_DIR, "data", "CarParkPos")
OUTPUT_PATH = os.path.join(BASE_DIR, "videos", "output", "Smart_Parking_Output.mp4")

# Parking space dimensions
RECT_W, RECT_H = 107, 48
THRESHOLD = 900


def load_positions():
    with open(POSITION_PATH, "rb") as f:
        return pickle.load(f)


def preprocess(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (3, 3), 1)

    threshold = cv2.adaptiveThreshold(
        blur, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        25, 16
    )

    median = cv2.medianBlur(threshold, 5)
    kernel = np.ones((3, 3), np.uint8)

    return cv2.dilate(median, kernel, iterations=1)


def check_spaces(processed, frame, positions):
    free_spaces = 0

    for x, y in positions:
        crop = processed[y:y + RECT_H, x:x + RECT_W]
        count = cv2.countNonZero(crop)

        if count < THRESHOLD:
            color = (0, 255, 0)
            thickness = 5
            free_spaces += 1
        else:
            color = (0, 0, 255)
            thickness = 2

        cv2.rectangle(
            frame,
            (x, y),
            (x + RECT_W, y + RECT_H),
            color,
            thickness
        )

    cv2.rectangle(frame, (45, 30), (300, 75), (100, 0, 100), -1)

    cv2.putText(
        frame,
        f"Free: {free_spaces}/{len(positions)}",
        (50, 60),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )

    return frame, free_spaces


def main():
    positions = load_positions()

    cap = cv2.VideoCapture(VIDEO_PATH)

    if not cap.isOpened():
        raise FileNotFoundError(f"Cannot open video: {VIDEO_PATH}")

    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    if fps <= 0:
        raise ValueError("Invalid video frame rate.")

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(OUTPUT_PATH, fourcc, fps, (width, height))

    if not out.isOpened():
        cap.release()
        raise RuntimeError("Could not create output video.")

    try:
        processed_frames = 0

        while True:
            ret, frame = cap.read()

            if not ret:
                break

            processed = preprocess(frame)
            result, free_spaces = check_spaces(
                processed, frame, positions
            )

            out.write(result)
            processed_frames += 1

        print("Parking detection completed!")
        print(f"Total parking spaces: {len(positions)}")
        print(f"Frames processed: {processed_frames}/{total_frames}")
        print(f"Output saved: {OUTPUT_PATH}")

    finally:
        cap.release()
        out.release()


if __name__ == "__main__":
    main()
