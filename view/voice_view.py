import pyttsx3

class VoiceView:
    def __init__(self):
        self.engine = pyttsx3.init()

    def speak(self, text):
        print(f"JARVIS: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
