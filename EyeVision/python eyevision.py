#!/usr/bin/env python3

"""
==================================================================
 EyeVision AI Camera ULTRA
 Developer : MD. Atiqul Islam (Atik)
 Email     : atik.cmttiu1001@gmail.com
==================================================================

LATEST FEATURES
---------------
✅ Real-time Face Detection
✅ Eye Detection
✅ Smile Detection
✅ AI Motion Detection
✅ Face Counter
✅ FPS Monitor
✅ Live Date & Time
✅ AI HUD Dashboard
✅ Snapshot Capture
✅ Video Recording
✅ Auto Screenshot on Motion
✅ Fullscreen Mode
✅ Dark Transparent UI
✅ Zoom In / Zoom Out
✅ Brightness Control
✅ Camera Switching
✅ Beautiful AI Overlay
✅ Keyboard Shortcut Controls
✅ Smart Notifications

Controls
--------
Q = Exit
S = Screenshot
R = Start/Stop Recording
F = Fullscreen
M = Motion Detection ON/OFF
+ = Zoom In
- = Zoom Out
B = Increase Brightness
N = Decrease Brightness
C = Change Camera
==================================================================
"""

import cv2
import os
import time
import argparse
import numpy as np
from datetime import datetime

WINDOW_NAME = "EyeVision AI Camera ULTRA"

# ==========================================================
# Create Folders
# ==========================================================

os.makedirs("snapshots", exist_ok=True)
os.makedirs("recordings", exist_ok=True)
os.makedirs("motion_captures", exist_ok=True)

# ==========================================================
# Camera Function
# ==========================================================


def run(camera_index=0):

    # Camera
    camera = cv2.VideoCapture(camera_index)

    if not camera.isOpened():
        print("❌ Camera not found!")
        return

    # Camera Resolution
    camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    # AI Models
    face_detector = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_frontalface_default.xml"
    )

    eye_detector = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_eye.xml"
    )

    smile_detector = cv2.CascadeClassifier(
        cv2.data.haarcascades +
        "haarcascade_smile.xml"
    )

    # Motion Detection
    previous_frame = None
    motion_detection = True

    # Recording
    recording = False
    video_writer = None

    # Fullscreen
    fullscreen = False

    # Zoom & Brightness
    zoom = 1.0
    brightness = 0

    # FPS
    previous_time = time.time()

    # Camera Index
    current_camera = camera_index

    print("\n==========================================")
    print(" EyeVision AI Camera ULTRA Started ")
    print("==========================================")

    while True:

        success, frame = camera.read()

        if not success:
            print("❌ Failed to read camera.")
            break

        # Resize
        frame = cv2.resize(frame, (1280, 720))

        # Brightness
        frame = cv2.convertScaleAbs(
            frame,
            alpha=1,
            beta=brightness
        )

        # Zoom
        if zoom > 1.0:

            h, w = frame.shape[:2]

            new_w = int(w / zoom)
            new_h = int(h / zoom)

            x1 = (w - new_w) // 2
            y1 = (h - new_h) // 2

            frame = frame[
                y1:y1 + new_h,
                x1:x1 + new_w
            ]

            frame = cv2.resize(frame, (1280, 720))

        # Gray
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # ======================================================
        # Face Detection
        # ======================================================

        faces = face_detector.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(60, 60)
        )

        face_count = len(faces)

        for (x, y, w, h) in faces:

            # Face Box
            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                3
            )

            # Face Label
            cv2.putText(
                frame,
                "AI FACE",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            roi_gray = gray[y:y + h, x:x + w]
            roi_color = frame[y:y + h, x:x + w]

            # ==================================================
            # Eye Detection
            # ==================================================

            eyes = eye_detector.detectMultiScale(
                roi_gray,
                scaleFactor=1.1,
                minNeighbors=10
            )

            for (ex, ey, ew, eh) in eyes:

                cv2.rectangle(
                    roi_color,
                    (ex, ey),
                    (ex + ew, ey + eh),
                    (255, 0, 0),
                    2
                )

            # ==================================================
            # Smile Detection
            # ==================================================

            smiles = smile_detector.detectMultiScale(
                roi_gray,
                scaleFactor=1.7,
                minNeighbors=20
            )

            for (sx, sy, sw, sh) in smiles:

                cv2.rectangle(
                    roi_color,
                    (sx, sy),
                    (sx + sw, sy + sh),
                    (0, 255, 255),
                    2
                )

                cv2.putText(
                    frame,
                    "Smile Detected 😊",
                    (x, y + h + 25),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 255),
                    2
                )

        # ======================================================
        # Motion Detection
        # ======================================================

        motion_detected = False

        if motion_detection:

            blur = cv2.GaussianBlur(gray, (21, 21), 0)

            if previous_frame is None:
                previous_frame = blur

            frame_delta = cv2.absdiff(previous_frame, blur)

            threshold = cv2.threshold(
                frame_delta,
                25,
                255,
                cv2.THRESH_BINARY
            )[1]

            threshold = cv2.dilate(
                threshold,
                None,
                iterations=2
            )

            contours, _ = cv2.findContours(
                threshold.copy(),
                cv2.RETR_EXTERNAL,
                cv2.CHAIN_APPROX_SIMPLE
            )

            for contour in contours:

                if cv2.contourArea(contour) < 1500:
                    continue

                motion_detected = True

                (mx, my, mw, mh) = cv2.boundingRect(contour)

                cv2.rectangle(
                    frame,
                    (mx, my),
                    (mx + mw, my + mh),
                    (0, 0, 255),
                    2
                )

                cv2.putText(
                    frame,
                    "MOTION",
                    (mx, my - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 0, 255),
                    2
                )

            previous_frame = blur

        # ======================================================
        # Auto Save Motion
        # ======================================================

        if motion_detected:

            motion_file = datetime.now().strftime(
                "motion_captures/motion_%Y%m%d_%H%M%S.jpg"
            )

            cv2.imwrite(motion_file, frame)

        # ======================================================
        # FPS
        # ======================================================

        current_time = time.time()

        fps = 1 / (current_time - previous_time)

        previous_time = current_time

        # ======================================================
        # Dashboard UI
        # ======================================================

        overlay = frame.copy()

        cv2.rectangle(
            overlay,
            (0, 0),
            (450, 320),
            (20, 20, 20),
            -1
        )

        alpha = 0.6

        frame = cv2.addWeighted(
            overlay,
            alpha,
            frame,
            1 - alpha,
            0
        )

        # ======================================================
        # Title
        # ======================================================

        cv2.putText(
            frame,
            "EyeVision AI Camera ULTRA",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 255),
            3
        )

        # ======================================================
        # Information
        # ======================================================

        current_datetime = datetime.now().strftime(
            "%d-%m-%Y %I:%M:%S %p"
        )

        info = [
            f"FPS: {int(fps)}",
            f"Faces: {face_count}",
            f"Motion Detection: {'ON' if motion_detection else 'OFF'}",
            f"Recording: {'ON' if recording else 'OFF'}",
            f"Zoom: {zoom:.1f}x",
            f"Brightness: {brightness}",
            f"Camera ID: {current_camera}",
            current_datetime
        ]

        y = 80

        for text in info:

            cv2.putText(
                frame,
                text,
                (20, y),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 255),
                2
            )

            y += 35

        # ======================================================
        # Controls
        # ======================================================

        controls = [
            "Q=Exit",
            "S=Screenshot",
            "R=Record",
            "F=Fullscreen",
            "M=Motion",
            "+/-=Zoom",
            "B/N=Brightness",
            "C=Switch Camera"
        ]

        control_text = " | ".join(controls)

        cv2.putText(
            frame,
            control_text,
            (20, 690),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

        # ======================================================
        # Developer Name
        # ======================================================

        cv2.putText(
            frame,
            "Developer: MD. Atiqul Islam (Atik)",
            (850, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

        # ======================================================
        # Recording
        # ======================================================

        if recording and video_writer is not None:
            video_writer.write(frame)

        # ======================================================
        # Show Window
        # ======================================================

        cv2.imshow(WINDOW_NAME, frame)

        # ======================================================
        # Keyboard Input
        # ======================================================

        key = cv2.waitKey(1) & 0xFF

        # Exit
        if key == ord("q") or key == ord("Q"):
            break

        # Screenshot
        elif key == ord("s") or key == ord("S"):

            filename = datetime.now().strftime(
                "snapshots/screenshot_%Y%m%d_%H%M%S.jpg"
            )

            cv2.imwrite(filename, frame)

            print(f"📸 Screenshot Saved: {filename}")

        # Recording
        elif key == ord("r") or key == ord("R"):

            recording = not recording

            if recording:

                video_name = datetime.now().strftime(
                    "recordings/video_%Y%m%d_%H%M%S.avi"
                )

                fourcc = cv2.VideoWriter_fourcc(*"XVID")

                video_writer = cv2.VideoWriter(
                    video_name,
                    fourcc,
                    20.0,
                    (1280, 720)
                )

                print(f"🎥 Recording Started: {video_name}")

            else:

                if video_writer:
                    video_writer.release()

                video_writer = None

                print("⏹️ Recording Stopped")

        # Fullscreen
        elif key == ord("f") or key == ord("F"):

            fullscreen = not fullscreen

            if fullscreen:

                cv2.setWindowProperty(
                    WINDOW_NAME,
                    cv2.WND_PROP_FULLSCREEN,
                    cv2.WINDOW_FULLSCREEN
                )

            else:

                cv2.setWindowProperty(
                    WINDOW_NAME,
                    cv2.WND_PROP_FULLSCREEN,
                    cv2.WINDOW_NORMAL
                )

        # Motion Detection
        elif key == ord("m") or key == ord("M"):

            motion_detection = not motion_detection

        # Zoom In
        elif key == ord("+") or key == ord("="):

            zoom += 0.1

            if zoom > 3.0:
                zoom = 3.0

        # Zoom Out
        elif key == ord("-"):

            zoom -= 0.1

            if zoom < 1.0:
                zoom = 1.0

        # Brightness Increase
        elif key == ord("b") or key == ord("B"):

            brightness += 10

            if brightness > 100:
                brightness = 100

        # Brightness Decrease
        elif key == ord("n") or key == ord("N"):

            brightness -= 10

            if brightness < -100:
                brightness = -100

        # Camera Switch
        elif key == ord("c") or key == ord("C"):

            current_camera += 1

            camera.release()

            camera = cv2.VideoCapture(current_camera)

            if not camera.isOpened():

                current_camera = 0

                camera = cv2.VideoCapture(current_camera)

            print(f"📷 Switched Camera: {current_camera}")

    # ==========================================================
    # Cleanup
    # ==========================================================

    camera.release()

    if video_writer:
        video_writer.release()

    cv2.destroyAllWindows()

    print("\n✅ EyeVision AI Camera ULTRA Closed")


# ==========================================================
# Arguments
# ==========================================================

def parse_args():

    parser = argparse.ArgumentParser(
        description="EyeVision AI Camera ULTRA"
    )

    parser.add_argument(
        "--camera",
        "-c",
        type=int,
        default=0,
        help="Camera Index"
    )

    return parser.parse_args()


# ==========================================================
# Main
# ==========================================================

if __name__ == "__main__":

    args = parse_args()

    run(args.camera)