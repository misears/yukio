import os
import subprocess
import tempfile
import threading
from pathlib import Path

import winsound


APPDATA = Path(os.environ["APPDATA"]) / "Yukio"
PIPER_EXE = APPDATA / "tts" / "piper" / "piper.exe"
VOICE_DIR = APPDATA / "tts" / "voices"


class PiperVoiceEngine:
    def __init__(self, voice_name="en_US-amy-medium.onnx", rate=1.0):
        self.voice = VOICE_DIR / voice_name
        self.rate = rate

    def speak(self, text: str):
        def run():
            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
                wav_path = f.name

            cmd = [
                str(PIPER_EXE),
                "-m",
                str(self.voice),
                "--length-scale",
                str(self.rate),
                "--output_file",
                wav_path,
            ]

            subprocess.run(
                cmd,
                input=text,
                text=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )

            winsound.PlaySound(wav_path, winsound.SND_FILENAME)
            os.remove(wav_path)

        threading.Thread(target=run, daemon=True).start()
