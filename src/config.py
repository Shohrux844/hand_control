# Kamera va sozlamalar
CAMERA_INDEX = 0
FRAME_WIDTH = 1500
FRAME_HEIGHT = 1000

# Hand detector
MAX_NUM_HANDS = 1
MIN_DETECTION_CONFIDENCE = 0.7
MIN_TRACKING_CONFIDENCE = 0.6

# Action mapping: finger_count -> action name
ACTION_MAP = {
    0: "NO_ACTION",
    1: "TOGGLE_PLAY_PAUSE",
    2: "VOLUME_UP",
    3: "VOLUME_DOWN",
    4: "NEXT_TRACK",
    5: "OPEN_TERMINAL"   # avval PREV_TRACK edi, endi terminal ochadi
}

# Debounce (same gesture must persist frames to trigger)
DEBOUNCE_FRAMES = 8
