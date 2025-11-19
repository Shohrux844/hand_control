import sounddevice as sd
import queue
import json
from vosk import Model, KaldiRecognizer

UZBEK_COMMANDS = {
    "bir": "1",
    "ikki": "2",
    "uch": "3",
    "to'rt": "4",
    "besh": "5",
    "olti": "6",
    "yetti": "7",
    "sakkiz": "8",
    "to'qqiz": "9",
    "nol": "0",

    "a": "A", "be": "B", "se": "C", "de": "D", "e": "E", "ef": "F", "ge": "G",
    "ha": "H", "i": "I", "jay": "J", "ka": "K", "el": "L", "em": "M", "en": "N",
    "o": "O", "pe": "P", "ku": "Q", "er": "R", "es": "S", "te": "T", "u": "U",
    "ve": "V", "dablu": "W", "iks": "X", "igrek": "Y", "zet": "Z",

    "bo'sh joy": "SPACE",
    "bo'sh": "SPACE",
    "kiritish": "ENTER",
    "tasdiqlash": "ENTER",
    "chiqish": "ESC",
    "bekor qilish": "ESC",
    "barobar" : "=",
    "ko'paytruv" : "*",
    "o'chir": "backspace",
    "o'ngga": "right",
    "chapga": "left",
    "yuqoriga": "up",
    "pastga": "down",
    "ochish": "ctrl+o",
    "saqlash": "ctrl+s",
    "yopish": "ctrl+w",
    "nusxa olish": "ctrl+c",
    "qo'yish": "ctrl+v",
    "kesish": "ctrl+x",
    "belgila": "ctrl+a",
    "qidirish": "ctrl+f",
    "yangilash": "f5",
    "terminal": "ctrl+alt+t",

}

# O'zbek modeli papkasiga yo'l
model = Model("vosk-model-small-uz-0.22")
recognizer = KaldiRecognizer(model, 16000)

q = queue.Queue()


def callback(indata, frames, time, status):
    if status:
        print(status, flush=True)
    q.put(bytes(indata))


def listen_command():
    with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype="int16",
                           channels=1, callback=callback):
        print("🎙 Gapiring (o‘zbekcha)...")
        while True:
            data = q.get()
            if recognizer.AcceptWaveform(data):
                result = json.loads(recognizer.Result())
                text = result.get("text", "")
                if text:
                    print("Siz dedingiz:", text)
                    return text.lower()


if __name__ == "__main__":
    while True:
        cmd = listen_command()
        if "chiqish" in cmd:
            break
