import cv2

def draw_text(frame, text, pos=(30,40), scale=1.0, color=(0,255,0), thickness=2):
    cv2.putText(frame, text, pos, cv2.FONT_HERSHEY_SIMPLEX, scale, color, thickness, cv2.LINE_AA)

def draw_landmarks(frame, lm_list):
    # lm_list: list of (x,y) tuples in pixel coords
    for x,y in lm_list:
        cv2.circle(frame, (int(x), int(y)), 4, (255,0,0), -1)
