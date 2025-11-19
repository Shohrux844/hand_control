import pyautogui
import time
import subprocess
from config import ACTION_MAP

# Adjust as needed for your OS/media player
class Controller:
    def __init__(self):
        self.last_trigger_time = 0
        self.cooldown = 0.6  # seconds

    def execute(self, finger_count):
        action = ACTION_MAP.get(finger_count, "NO_ACTION")
        now = time.time()
        if now - self.last_trigger_time < self.cooldown:
            return action
        # Map actions to keyboard shortcuts or pyautogui calls
        if action == "TOGGLE_PLAY_PAUSE":
            pyautogui.press('playpause')  # may work on some systems
        elif action == "VOLUME_UP":
            pyautogui.press('volumeup')
        elif action == "VOLUME_DOWN":
            pyautogui.press('volumedown')
        elif action == "NEXT_TRACK":
            pyautogui.hotkey('ctrl', 'right')  # example
        elif action == "PREV_TRACK":
            pyautogui.hotkey('ctrl', 'left')   # example
        # else NO_ACTION does nothing
        # Ubuntu/Linux uchun terminal ochish
        elif action == "OPEN_TERMINAL":
            subprocess.Popen(["gnome-terminal"])

        self.last_trigger_time = now
        return action
