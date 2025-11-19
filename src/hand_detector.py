import mediapipe as mp
import numpy as np

mp_hands = mp.solutions.hands

class HandDetector:
    def __init__(self, max_num_hands=1, min_detection_conf=0.7, min_tracking_conf=0.6):
        self.hands = mp_hands.Hands(
            max_num_hands=max_num_hands,
            min_detection_confidence=min_detection_conf,
            min_tracking_confidence=min_tracking_conf
        )
        self.mp_draw = mp.solutions.drawing_utils

    def find_hand_landmarks(self, image):
        # image: BGR
        img_rgb = image[:, :, ::-1]
        res = self.hands.process(img_rgb)
        if not res.multi_hand_landmarks:
            return None
        hand_lms = res.multi_hand_landmarks[0]
        h, w, _ = image.shape
        lm_list = []
        for lm in hand_lms.landmark:
            lm_list.append((lm.x * w, lm.y * h))
        return lm_list

    def count_fingers(self, lm_list):
        # Assumes single hand; uses basic geometry for finger up detection.
        # Landmark indices: thumb_tip=4, index_tip=8, middle_tip=12, ring_tip=16, pinky_tip=20
        if lm_list is None:
            return 0

        tips = [4,8,12,16,20]
        fingers = 0

        # Thumb: compare x of tip and ip (3). Works for camera mirrored typical case.
        if lm_list[tips[0]][0] < lm_list[tips[0]-1][0]:
            fingers += 1

        # Other fingers: tip y lower (smaller) than pip (tip-2)
        for id in range(1,5):
            tip = lm_list[tips[id]][1]
            pip = lm_list[tips[id]-2][1]
            if tip < pip - 10:  # margin
                fingers += 1

        return fingers
