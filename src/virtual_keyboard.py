import cv2
import pyautogui
import time


class VirtualKeyboard:
    def __init__(self):
        self.keys = [
            ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"],
            ["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"],
            ["A", "S", "D", "F", "G", "H", "J", "K", "L"],
            ["Z", "X", "C", "V", "B", "N", "M"],
            ["SPACE", "ENTER", "ESC"]
        ]
        self.key_size = 100
        self.margin = 20
        self.pressed_key = None
        self.last_press_time = 0
        self.cooldown = 0.5

    def press_key(self, key):
        """Tugmani bosish (kamera yoki ovoz orqali)"""
        key = key.upper()
        if key == "SPACE":
            pyautogui.press("space")
        elif key == "ENTER":
            pyautogui.press("enter")
        elif key == "ESC":
            pyautogui.press("esc")
        else:
            pyautogui.press(key.lower())
        print(f"Pressed: {key}")

    def draw(self, frame):
        x0, y0 = 100, 200
        for row_idx, row in enumerate(self.keys):
            for col_idx, key in enumerate(row):
                x = x0 + col_idx * (self.key_size + self.margin)
                y = y0 + row_idx * (self.key_size + self.margin)
                color = (200, 200, 200)
                if self.pressed_key == key:
                    color = (0, 255, 0)
                cv2.rectangle(frame, (x, y), (x + self.key_size, y + self.key_size), color, -1)
                cv2.putText(frame, key, (x + 15, y + 70), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 0), 3)
        return frame
