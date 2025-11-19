import threading
import cv2
import pyautogui

from src.camera import open_camera
from src.hand_detector import HandDetector
from src.controller import Controller
from src.draw import draw_text, draw_landmarks
from config import DEBOUNCE_FRAMES
from src.virtual_keyboard import VirtualKeyboard
from src.voice_control import listen_command, UZBEK_COMMANDS


def voice_loop(vk: VirtualKeyboard):
    while True:
        cmd = listen_command()
        if not cmd:
            continue

        # Agar virtual klaviaturadagi tugma bo'lsa
        if cmd.upper() in sum(vk.keys, []):
            vk.press_key(cmd.upper())

        # O'zbekcha buyruqlarni tekshirish
        elif cmd.lower() in UZBEK_COMMANDS:
            mapped = UZBEK_COMMANDS[cmd.lower()]
            if "+" in mapped:
                pyautogui.hotkey(*mapped.split("+"))
            else:
                vk.press_key(mapped)

        # Oddiy matn yozish
        else:
            print(f"✍️ Matn yozildi: {cmd}")
            pyautogui.typewrite(cmd + " ")

        # Dasturdan chiqish
        if cmd.lower() in ["chiqish", "exit"]:
            print("🔴 Ovozli buyruq orqali chiqildi")
            break


def main():
    cap = open_camera()
    detector = HandDetector()
    controller = Controller()
    vk = VirtualKeyboard()

    last_count = None
    stable_frames = 0

    # Ovozli boshqaruvni alohida oqimda ishga tushiramiz
    threading.Thread(target=voice_loop, args=(vk,), daemon=True).start()

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        lm_list = detector.find_hand_landmarks(frame)
        fingers = detector.count_fingers(lm_list) if lm_list else 0

        # Gesture barqarorlashishi
        if fingers == last_count:
            stable_frames += 1
        else:
            stable_frames = 0
            last_count = fingers

        if stable_frames >= DEBOUNCE_FRAMES:
            action = controller.execute(fingers)
            draw_text(frame, f"Action: {action}", (30, 60))
            stable_frames = 0  # qayta ishlashni oldini olish

        # Info chizish
        draw_text(frame, f"Fingers: {fingers}", (30, 30))
        if lm_list:
            draw_landmarks(frame, lm_list)

        cv2.imshow("HandControl", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == 27:  # ESC tugmasi
            print("🔴 ESC tugmasi bosildi, chiqilmoqda...")
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
