
import sys
import cv2
import time
import threading

from pathlib import Path
from flask import Flask, Response, jsonify, render_template

PROJECT_DIR = Path(__file__).resolve().parent.parent

# Import the existing parking detection functions
sys.path.insert(0, str(PROJECT_DIR / "src"))

from parking_detection import load_positions, preprocess, check_spaces

VIDEO_PATH = PROJECT_DIR / "videos" / "input" / "parking.mp4"

app = Flask(__name__)

positions = load_positions()
total_spaces = len(positions)

latest_stats = {
    "total": total_spaces,
    "free": 0,
    "occupied": 0,
    "occupancy": 0
}

stats_lock = threading.Lock()


def generate_frames():
    cap = cv2.VideoCapture(str(VIDEO_PATH))

    if not cap.isOpened():
        raise RuntimeError(f"Cannot open video: {VIDEO_PATH}")

    fps = cap.get(cv2.CAP_PROP_FPS)
    delay = 1 / fps if fps > 0 else 0.04

    try:
        while True:
            success, frame = cap.read()

            # Restart the video when it reaches the end
            if not success:
                cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                continue

            processed = preprocess(frame)
            result, free_spaces = check_spaces(
                processed, frame, positions
            )

            occupied_spaces = total_spaces - free_spaces
            occupancy = round(
                (occupied_spaces / total_spaces) * 100, 1
            ) if total_spaces else 0

            with stats_lock:
                latest_stats.update({
                    "total": total_spaces,
                    "free": free_spaces,
                    "occupied": occupied_spaces,
                    "occupancy": occupancy
                })

            success, buffer = cv2.imencode(".jpg", result)

            if not success:
                continue

            frame_bytes = buffer.tobytes()

            yield (
                b"--frame\r\n"
                b"Content-Type: image/jpeg\r\n\r\n"
                + frame_bytes
                + b"\r\n"
            )

            time.sleep(delay)

    finally:
        cap.release()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/video_feed")
def video_feed():
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )


@app.route("/api/stats")
def get_stats():
    with stats_lock:
        return jsonify(latest_stats.copy())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False, threaded=True)
