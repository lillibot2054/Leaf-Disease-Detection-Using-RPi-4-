import os
import cv2
import json
import time
import threading
import subprocess
import numpy as np

from flask import Flask, Response, jsonify, request, send_from_directory


# ============================================================
# CONFIGURATION
# ============================================================


BASE_DIR = "/home/lillibot/Leaf Disease"

MODEL_PATH = os.path.join(
    BASE_DIR, "models", "plant_disease.tflite"
)

LABELS_PATH = os.path.join(
    BASE_DIR, "models", "labels.txt"
)

CAPTURE_DIR = os.path.join(
    BASE_DIR, "captures"
)

os.makedirs(CAPTURE_DIR, exist_ok=True)


# Camera
CAMERA_DEVICE = "/dev/video0"
CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480
CAMERA_FPS = 20


# GPIO
LED_GPIO = 23
SERVO_GPIO = 18

# ============================================================
# MOTOR GPIO
# ============================================================

M1_IN1_GPIO = 6
M1_IN2_GPIO = 13

M2_IN1_GPIO = 19
M2_IN2_GPIO = 26

# Wi-Fi
HOTSPOT_NAME = "LeafRover"
HOTSPOT_PASSWORD = "embedded"
WIFI_INTERFACE = "wlan0"
PI_IP = "10.42.0.1"


# Flask
HOST = "0.0.0.0"
PORT = 5000


# AI
# AI
MIN_CONFIDENCE = 0.75

# Unknown / unsupported crop detection
UNKNOWN_CROP_TEXT = "Unknown / Unsupported crop"

# Maize leaves are generally long and narrow.
# This helps reject broad leaves such as guava when
# the 38-class model incorrectly predicts maize.
MAIZE_MIN_ASPECT_RATIO = 2.2


# Leaf detection
LEAF_THRESHOLD = 25.0

HSV_LOWER = np.array(
    [25, 35, 30]
)

HSV_UPPER = np.array(
    [95, 255, 255]
)


# ============================================================
# GLOBAL VARIABLES
# ============================================================

app = Flask(__name__)
