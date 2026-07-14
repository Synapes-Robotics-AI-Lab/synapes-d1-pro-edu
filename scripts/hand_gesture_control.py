"""Hand-gesture control demo (computer vision application).

Streams the robot's camera over RTSP, detects hand keypoints with a YOLO
pose model, classifies the gesture with a small MLP, and maps each gesture
to a robot command.

Gestures -> actions:
    Open Palm   -> turn in place
    Close Palm  -> stop
    Thumbs Up   -> shake hand
    Thumbs Down -> jump

Press 'q' to quit (the robot lies down and goes passive).
"""

import os
import platform
import sys
import threading
import time

import cv2
import numpy as np
import torch
import torch.nn as nn
from ultralytics import YOLO

from config import load_config

# --- Paths -----------------------------------------------------------------
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SCRIPT_DIR)
MODELS_DIR = os.path.join(ROOT_DIR, "models")
YOLO_MODEL_PATH = os.path.join(MODELS_DIR, "best_batch.pt")
GESTURE_MODEL_PATH = os.path.join(MODELS_DIR, "best_batch_keypoint.pt")

# --- Gestures --------------------------------------------------------------
GESTURE_NAMES = [
    "Open Palm",    # 0
    "Close Palm",   # 1
    "Carabao",      # 2 (unused)
    "Thumbs Up",    # 3
    "Thumbs Down",  # 4
]

# Hand skeleton connections (21 keypoints), used only for drawing.
HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),          # Thumb
    (0, 5), (5, 6), (6, 7), (7, 8),          # Index
    (5, 9), (9, 10), (10, 11), (11, 12),     # Middle
    (9, 13), (13, 14), (14, 15), (15, 16),   # Ring
    (13, 17), (17, 18), (18, 19), (19, 20),  # Pinky
    (0, 17),                                 # Palm base to pinky base
]


class ThreadedCamera:
    """Reads an RTSP stream in a background thread so we always get the
    newest frame instead of a laggy, buffered one."""

    def __init__(self, src):
        self.capture = cv2.VideoCapture(src)
        self.capture.set(cv2.CAP_PROP_BUFFERSIZE, 1)
        self.frame = None
        thread = threading.Thread(target=self._update, daemon=True)
        thread.start()

    def _update(self):
        while True:
            if self.capture.isOpened():
                _, self.frame = self.capture.read()
            time.sleep(0.005)

    def get_frame(self):
        return self.frame


class KeypointClassifier(nn.Module):
    """Tiny MLP that classifies 21 normalized hand keypoints into a gesture."""

    def __init__(self, num_classes=5):
        super().__init__()
        self.network = nn.Sequential(
            nn.Linear(42, 20),
            nn.Dropout(0.2),
            nn.ReLU(),
            nn.Linear(20, 10),
            nn.Dropout(0.4),
            nn.ReLU(),
            nn.Linear(10, num_classes),
        )

    def forward(self, x):
        return self.network(x)


def extract_hand_features(keypoints):
    """Normalize hand keypoints to be invariant to position, scale, and
    left/right handedness, so the classifier sees a consistent input."""
    # Handedness via cross product of (wrist->index) and (wrist->pinky).
    wrist = keypoints[0]
    v_index = keypoints[5] - wrist
    v_pinky = keypoints[17] - wrist
    cross = v_index[0] * v_pinky[1] - v_index[1] * v_pinky[0]
    is_right_hand = cross > 0

    # Translate so the wrist is at the origin.
    translated = keypoints - wrist

    # Scale by palm length (wrist -> middle-finger base).
    scale = np.linalg.norm(translated[9])
    if scale < 1e-6:
        scale = 1.0
    normalized = translated / scale

    # Mirror left hands so they look like right hands.
    if not is_right_hand:
        normalized[:, 0] *= -1

    return normalized, is_right_hand


def classify_gesture(model, normalized_keypoints):
    """Return the predicted gesture class index for one hand."""
    flat = normalized_keypoints.flatten()
    input_tensor = torch.tensor(flat, dtype=torch.float32).unsqueeze(0)
    with torch.no_grad():
        outputs = model(input_tensor)
        _, predicted_idx = torch.max(outputs, 1)
    return predicted_idx.item()


def apply_gesture_action(app, gesture_class):
    """Map a gesture class to a robot command."""
    if gesture_class == 0:      # Open Palm
        app.move(0, 0, 0.5)     # turn in place
    elif gesture_class == 1:    # Close Palm
        app.move(0, 0, 0)       # stop
    elif gesture_class == 3:    # Thumbs Up
        app.shakeHand()
    elif gesture_class == 4:    # Thumbs Down
        app.jump()


def draw_hand(frame, hand_kpts, gesture_name):
    """Draw the gesture label, skeleton bones, and joints for one hand."""
    wrist_x, wrist_y = int(hand_kpts[0][0]), int(hand_kpts[0][1])
    if (wrist_x, wrist_y) != (0, 0):
        cv2.putText(frame, gesture_name, (wrist_x - 20, wrist_y - 20),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.0, (255, 255, 0), 2, cv2.LINE_AA)

    for start_idx, end_idx in HAND_CONNECTIONS:
        x1, y1 = int(hand_kpts[start_idx][0]), int(hand_kpts[start_idx][1])
        x2, y2 = int(hand_kpts[end_idx][0]), int(hand_kpts[end_idx][1])
        if (x1, y1) != (0, 0) and (x2, y2) != (0, 0):
            cv2.line(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

    for idx, (x, y) in enumerate(hand_kpts):
        px, py = int(x), int(y)
        if (px, py) != (0, 0):
            cv2.circle(frame, (px, py), 4, (0, 0, 255), -1)
            cv2.putText(frame, str(idx), (px + 5, py - 5),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)


def main():
    # --- Load models -------------------------------------------------------
    os.environ["ULTRALYTICS_OFFLINE"] = "True"
    detector = YOLO(YOLO_MODEL_PATH)

    gesture_model = KeypointClassifier(num_classes=5)
    gesture_model.load_state_dict(torch.load(GESTURE_MODEL_PATH, map_location="cpu"))
    gesture_model.eval()  # disable dropout for stable predictions

    # --- Connect to the robot ---------------------------------------------
    cfg = load_config()
    robot_ip = cfg["robot"]["ip"]
    robot_port = cfg["robot"]["port"]
    local_ip = cfg["local"]["ip"]

    arch = platform.machine().replace("amd64", "x86_64").replace("arm64", "aarch64")
    lib_path = os.path.abspath(
        f"{SCRIPT_DIR}/../third_party/agibot_D1_Edu-Ultra/lib/zsl-1/{arch}")
    sys.path.insert(0, lib_path)
    import mc_sdk_zsl_1_py

    app = mc_sdk_zsl_1_py.HighLevel()
    app.initRobot(local_ip, robot_port, robot_ip)
    assert app.checkConnect(), "Robot connection failed"
    print("Robot connected")
    app.standUp()
    time.sleep(2)

    # --- Open the camera stream -------------------------------------------
    rtsp_url = f"rtsp://{robot_ip}:8554/test?tcp"
    print(f"Connecting to {rtsp_url} ...")
    stream = ThreadedCamera(rtsp_url)
    time.sleep(2.0)  # let the stream warm up

    if stream.get_frame() is None:
        print("Error: no frame received. Check the stream URL and connection.")
        return

    print("Live! Press 'q' to quit.")

    # --- Main loop ---------------------------------------------------------
    while True:
        frame = stream.get_frame()
        if frame is not None:
            results = detector(frame, stream=True, half=True, verbose=False)

            annotated = frame.copy()
            for r in results:
                annotated = r.plot(labels=True, boxes=True)

                if r.keypoints is None or len(r.keypoints.xy) == 0:
                    continue

                for hand_kpts in r.keypoints.xy.cpu().numpy():
                    if np.all(hand_kpts == 0):
                        continue

                    normalized, is_right = extract_hand_features(hand_kpts)
                    gesture_class = classify_gesture(gesture_model, normalized)

                    # Disable the "Carabao" class.
                    gesture_name = (GESTURE_NAMES[gesture_class]
                                    if gesture_class != 2 else "None")

                    hand_label = "Right" if is_right else "Left"
                    print(f"{hand_label} hand: {gesture_name}")

                    apply_gesture_action(app, gesture_class)
                    draw_hand(annotated, hand_kpts, gesture_name)

            cv2.imshow("Real-Time Robot View", annotated)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            app.lieDown()
            time.sleep(2)
            app.passive()
            break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
