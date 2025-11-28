import subprocess
import pyautogui
import pygetwindow as gw
import pyttsx3
import speech_recognition as sr

from model.gemini_model import GeminiModel
from config.apps import APP_PATHS

class CommandController:
    def __init__(self):
        self.ai = GeminiModel()
        self.engine = pyttsx3.init()
        self.recognizer = sr.Recognizer()
        self.mic = sr.Microphone()

    def speak(self, text):
        self.engine.say(text)
        self.engine.runAndWait()

    def listen(self):
        print("🎤 Listening...")
        with self.mic as source:
            audio = self.recognizer.listen(source)
        try:
            return self.recognizer.recognize_google(audio)
        except:
            return ""

    def run(self):
        print("JARVIS: Master, I'm on your service")

        while True:
            user_text = self.listen()
            if not user_text:
                continue

            print(f"Parvez : {user_text}")

            if user_text.lower() in ["exit", "quit", "stop"]:
                self.speak("Alright, shutting down.")
                break

            system_state = {"volume": 50, "brightness": 70}
            ai = self.ai.process_command(user_text, system_state)

            # ✅ Speak ONLY reply
            self.speak(ai["reply"])
            print("JARVIS:", ai["reply"])

            # ✅ Execute action
            self.execute_action(ai["action"], ai["value"])

    def execute_action(self, action, value):
        try:
            if action == "open_app":
                app_key = str(value).lower()
                path = APP_PATHS.get(app_key)

                if not path:
                    raise FileNotFoundError(f"No app mapped for {value}")

                subprocess.Popen(path, shell=True)

            elif action == "close_app":
                for w in gw.getWindowsWithTitle(str(value)):
                    w.close()

            elif action == "scroll":
                pyautogui.scroll(int(value))

            elif action == "type_text":
                pyautogui.write(str(value), interval=0.05)

            elif action == "volume":
                print(f"[Volume] Set to {value}%")

            elif action == "brightness":
                print(f"[Brightness] Set to {value}%")

        except Exception as e:
            print("Action Error:", e)
