import psutil
import pyautogui
import os
import screen_brightness_control as sbc
from ctypes import POINTER, cast
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
import pythoncom

class SystemModel:

    def open_app(self, path):
        os.startfile(path)

    def close_app(self, name):
        for p in psutil.process_iter(['name']):
            if p.info['name'] and name in p.info['name'].lower():
                p.kill()

    def type_text(self, text):
        pyautogui.write(text, interval=0.05)

    def shutdown(self):
        os.system("shutdown /s /t 5")

    def set_brightness(self, level):
        try: 
            sbc.set_brightness(level)
            return True
        except Exception:
            return False
        
    def set_volume(self, level):
        try:
            pythoncom.CoInitialize()

            # ✅ WORKS ON ALL pycaw VERSIONS
            devices = AudioUtilities.GetSpeakers()
            interface = devices._device.Activate(
                IAudioEndpointVolume._iid_,
                CLSCTX_ALL,
                None
            )

            volume = cast(interface, POINTER(IAudioEndpointVolume))

            volume.SetMasterVolumeLevelScalar(level / 100.0, None)

            return True

        except Exception as e:
            print("Volume Error:", e)
            return False

