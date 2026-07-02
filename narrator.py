from plan import Plan
from piper_voice import PiperVoiceEngine


PIPER_PROFILES = {
    "neutral": 1.00,
    "warm": 0.95,
    "focused": 1.10,
    "serious": 1.15,
    "recovery": 1.08,
    "playful": 0.92,
}


def truncate_sentences(text: str, max_sentences: int) -> str:
    sentences = text.split(".")
    cut = ".".join(sentences[:max_sentences])
    if cut.strip() and not cut.strip().endswith("."):
        return cut.strip() + "."
    return cut.strip()


class Narrator:
    def __init__(self, ui_callback):
        self.ui_callback = ui_callback
        self.voice_engine = PiperVoiceEngine()

    def deliver(self, plan: Plan):
        self.ui_callback(plan.text)

        if not plan.speak:
            return

        rate = PIPER_PROFILES.get(plan.emotion, 1.0)
        self.voice_engine.rate = rate

        spoken = truncate_sentences(plan.text, 2)
        self.voice_engine.speak(spoken)
