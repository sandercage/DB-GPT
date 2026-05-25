"""MacOS TTS Voice."""

import subprocess

from dbgpt.util.speech.base import VoiceBase


class MacOSTTS(VoiceBase):
    """MacOS TTS Voice."""

    def _setup(self) -> None:
        pass

    def _speech(self, text: str, voice_index: int = 0) -> bool:
        """Play the given text."""
        if voice_index == 0:
            subprocess.run(["say", text], check=False)
        elif voice_index == 1:
            subprocess.run(["say", "-v", "Ava (Premium)", text], check=False)
        else:
            subprocess.run(["say", "-v", "Samantha", text], check=False)
        return True
